"""Synchro agenda (Google Agenda, agenda local, CalDAV…) pour Souvenirs et Célébrations.

Option par événement : un agenda cible (``sync_calendar``) qui accepte la création
d'événements, et un nombre de jours d'avance (``sync_days_before``, 0 = dès maintenant).
La prochaine occurrence est ajoutée comme événement « journée entière » via
``calendar.create_event``. Les occurrences déjà ajoutées sont mémorisées dans
``.storage/date_countdown.calendar_sync`` pour ne jamais créer de doublon.
"""

from __future__ import annotations

import asyncio
import logging
from datetime import date, datetime, timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import CALLBACK_TYPE, HomeAssistant, callback
from homeassistant.helpers.event import async_track_time_change
from homeassistant.helpers.start import async_at_started
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util

from homeassistant.components.calendar import CalendarEntityFeature
from homeassistant.helpers.entity_component import DATA_INSTANCES

from .calendar import DateCountdownCalendar
from .const import (
    CALENDAR_SYNC_STORAGE_KEY,
    CALENDAR_SYNC_STORAGE_VERSION,
    CONF_SYNC_CALENDAR,
    CONF_SYNC_DAYS_BEFORE,
    DOMAIN,
    EVENT_TYPES,
)
from .date_utils import anniversary_in_year
from .i18n import GENDER_UNSPECIFIED
from .notifications import event_key

_LOGGER = logging.getLogger(__name__)

DATA_SYNCERS = "_calendar_syncers"
DATA_SYNC_STORE = "_calendar_sync_store"

KIND_EVENT = "event"
KIND_DEATH = "death"
STORE_RETENTION_DAYS = 400

# Description de l'événement créé, selon la langue de Home Assistant (repli anglais)
SYNC_DESCRIPTIONS = {
    "en": "Added by Souvenirs et Célébrations",
    "fr": "Ajouté par Souvenirs et Célébrations",
    "de": "Hinzugefügt von Souvenirs et Célébrations",
    "es": "Añadido por Souvenirs et Célébrations",
    "it": "Aggiunto da Souvenirs et Célébrations",
    "pt": "Adicionado por Souvenirs et Célébrations",
    "pt-BR": "Adicionado por Souvenirs et Célébrations",
    "nl": "Toegevoegd door Souvenirs et Célébrations",
    "pl": "Dodane przez Souvenirs et Célébrations",
    "ru": "Добавлено интеграцией Souvenirs et Célébrations",
    "sv": "Tillagd av Souvenirs et Célébrations",
    "nb": "Lagt til av Souvenirs et Célébrations",
    "da": "Tilføjet af Souvenirs et Célébrations",
    "fi": "Lisännyt Souvenirs et Célébrations",
    "cs": "Přidáno integrací Souvenirs et Célébrations",
    "sk": "Pridané integráciou Souvenirs et Célébrations",
    "hu": "Hozzáadta: Souvenirs et Célébrations",
    "tr": "Souvenirs et Célébrations tarafından eklendi",
    "el": "Προστέθηκε από το Souvenirs et Célébrations",
    "ro": "Adăugat de Souvenirs et Célébrations",
    "uk": "Додано інтеграцією Souvenirs et Célébrations",
    "ca": "Afegit per Souvenirs et Célébrations",
}


def sync_description(language: str | None) -> str:
    lang = language or "en"
    if lang in SYNC_DESCRIPTIONS:
        return SYNC_DESCRIPTIONS[lang]
    return SYNC_DESCRIPTIONS.get(lang.split("-")[0], SYNC_DESCRIPTIONS["en"])


def get_sync_options(event: dict[str, Any]) -> tuple[str | None, int]:
    """(agenda cible ou None, jours d'avance) d'un événement."""
    target = event.get(CONF_SYNC_CALENDAR)
    target = str(target).strip() if target else None
    if target and not target.startswith("calendar."):
        _LOGGER.warning("Agenda cible invalide « %s » pour %s, synchro ignorée", target, event.get("name"))
        target = None
    try:
        days = int(float(event.get(CONF_SYNC_DAYS_BEFORE, 0) or 0))
    except (TypeError, ValueError):
        days = 0
    return target or None, max(0, days)


def _calendar_for(event: dict[str, Any], language: str) -> DateCountdownCalendar:
    """Calendrier (non enregistré) de l'événement : mêmes résumés que l'entité calendrier."""
    return DateCountdownCalendar(
        name=event["name"],
        first_name=event.get("first_name", ""),
        event_type=event["type"],
        event_date=event.get("date") or event.get("start_date"),
        death_date=event.get("death_date"),
        is_penible=event.get("is_penible", False),
        career_type=event.get("career_type", "normale"),
        entry_id="",
        gender=event.get("gender", GENDER_UNSPECIFIED),
        language=language,
    )


def next_occurrences(event: dict[str, Any], today: date, language: str = "fr") -> list[tuple[str, date, str]]:
    """Prochaines occurrences à synchroniser : [(type, date, résumé)].

    - types annuels : la prochaine occurrence (aujourd'hui compris) ;
    - mémorial avec date de décès : aussi le prochain anniversaire du décès ;
    - retraite : la date de retraite, seulement si elle n'est pas passée.
    """
    if event.get("type") not in EVENT_TYPES or not event.get("name"):
        return []
    if not (event.get("date") or event.get("start_date")):
        return []
    cal = _calendar_for(event, language)
    if cal._event_date is None:
        return []
    out: list[tuple[str, date, str]] = []

    if event["type"] == "retirement":
        years_to_retirement = 60 - 17 if cal._career_type == "longue" else 64 - 19
        retirement = anniversary_in_year(
            cal._event_date.month, cal._event_date.day, cal._event_date.year + years_to_retirement
        )
        if retirement >= today:
            years_worked = retirement.year - cal._event_date.year
            medal = cal._calculate_work_medal(years_worked)
            summary = cal._t.fmt(
                "cal_retirement", name=cal._attr_name, years=cal._t.years(years_worked), medal=cal._medal(medal)
            )
            out.append((KIND_EVENT, retirement, summary))
        return out

    nxt = anniversary_in_year(cal._event_date.month, cal._event_date.day, today.year)
    if nxt < today:
        nxt = anniversary_in_year(cal._event_date.month, cal._event_date.day, today.year + 1)
    out.append((KIND_EVENT, nxt, cal._generate_event_summary(nxt.year - cal._event_date.year)))

    death_next = cal._next_death_anniversary(today)
    if death_next is not None:
        out.append((KIND_DEATH, death_next, cal._death_summary(death_next.year - cal._death_date.year)))
    return out


class CalendarSyncStore:
    """Occurrences déjà ajoutées : clé entrée|événement|agenda|type|date."""

    def __init__(self, hass: HomeAssistant) -> None:
        self._store: Store = Store(hass, CALENDAR_SYNC_STORAGE_VERSION, CALENDAR_SYNC_STORAGE_KEY)
        self._pushed: dict[str, str] = {}
        self._loaded = False
        self._lock = asyncio.Lock()

    @staticmethod
    def make_key(entry_id: str, event_id: str, target: str, kind: str, day: date) -> str:
        return f"{entry_id}|{event_id}|{target}|{kind}|{day.isoformat()}"

    async def async_load(self) -> None:
        async with self._lock:
            if self._loaded:
                return
            data = await self._store.async_load() or {}
            self._pushed = dict(data.get("pushed", {}))
            self._loaded = True

    def was_pushed(self, key: str) -> bool:
        return key in self._pushed

    async def async_mark_pushed(self, key: str) -> None:
        self._pushed[key] = dt_util.now().isoformat()
        self._prune()
        await self._store.async_save({"pushed": self._pushed})

    def _prune(self) -> None:
        limit = dt_util.now().date() - timedelta(days=STORE_RETENTION_DAYS)
        for key in list(self._pushed):
            try:
                day = date.fromisoformat(key.rsplit("|", 1)[-1])
            except ValueError:
                continue
            if day < limit:
                self._pushed.pop(key, None)


async def async_get_sync_store(hass: HomeAssistant) -> CalendarSyncStore:
    domain_data = hass.data.setdefault(DOMAIN, {})
    store = domain_data.get(DATA_SYNC_STORE)
    if store is None:
        store = CalendarSyncStore(hass)
        domain_data[DATA_SYNC_STORE] = store
    await store.async_load()
    return store


def has_sync_target(entry: ConfigEntry) -> bool:
    return any(
        isinstance(event, dict) and get_sync_options(event)[0]
        for event in entry.options.get("events", []) or []
    )


class CalendarSyncManager:
    """Ajoute les prochaines occurrences d'une entrée dans les agendas cibles."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry, store: CalendarSyncStore) -> None:
        self.hass = hass
        self.entry = entry
        self.store = store
        self._unsubs: list[CALLBACK_TYPE] = []
        self._lock = asyncio.Lock()

    async def async_start(self) -> None:
        if not has_sync_target(self.entry):
            return
        # Vérification quotidienne peu après minuit, et au (re)démarrage / rechargement
        self._unsubs.append(
            async_track_time_change(self.hass, self._async_daily, hour=0, minute=5, second=0)
        )
        self._unsubs.append(async_at_started(self.hass, self._async_started))

    @callback
    def async_stop(self) -> None:
        while self._unsubs:
            self._unsubs.pop()()

    async def _async_daily(self, _now: datetime) -> None:
        await self.async_sync()

    async def _async_started(self, _hass: HomeAssistant) -> None:
        await self.async_sync()

    def _target_problem(self, target: str) -> str | None:
        if not self.hass.services.has_service("calendar", "create_event"):
            return "le service calendar.create_event n'est pas disponible"
        # Le service d'entité ignore silencieusement une entité absente : on vérifie
        # nous-mêmes que l'agenda est bien chargé, disponible et capable de créer.
        component = self.hass.data.get(DATA_INSTANCES, {}).get("calendar")
        entity = component.get_entity(target) if component is not None else None
        if entity is None:
            return "agenda introuvable ou non chargé"
        if not entity.available:
            return "agenda indisponible"
        if not (entity.supported_features or 0) & CalendarEntityFeature.CREATE_EVENT:
            return "cet agenda n'accepte pas la création d'événements"
        return None

    async def async_sync(self, today: date | None = None) -> int:
        """Ajoute les occurrences dues non encore ajoutées. Retourne le nombre ajouté."""
        async with self._lock:
            today = today or dt_util.now().date()
            language = self.hass.config.language
            pushed = 0
            for event in self.entry.options.get("events", []) or []:
                if not isinstance(event, dict):
                    continue
                target, days_before = get_sync_options(event)
                if not target:
                    continue
                try:
                    occurrences = next_occurrences(event, today, language)
                except Exception as err:  # noqa: BLE001 - jamais bloquant
                    _LOGGER.warning("Synchro agenda : calcul impossible pour %s : %s", event.get("name"), err)
                    continue
                try:
                    event_id = event_key(event)
                except Exception:  # noqa: BLE001
                    event_id = str(event.get("name", ""))
                for kind, day, summary in occurrences:
                    if days_before > 0 and (day - today).days > days_before:
                        continue
                    key = CalendarSyncStore.make_key(self.entry.entry_id, event_id, target, kind, day)
                    if self.store.was_pushed(key):
                        continue
                    problem = self._target_problem(target)
                    if problem:
                        _LOGGER.warning(
                            "Synchro agenda de « %s » vers %s impossible : %s (nouvel essai plus tard)",
                            event.get("name"), target, problem,
                        )
                        continue
                    try:
                        await self.hass.services.async_call(
                            "calendar",
                            "create_event",
                            {
                                "summary": summary,
                                "description": sync_description(language),
                                "start_date": day.isoformat(),
                                "end_date": (day + timedelta(days=1)).isoformat(),
                            },
                            target={"entity_id": target},
                            blocking=True,
                        )
                    except Exception as err:  # noqa: BLE001 - jamais bloquant
                        _LOGGER.warning(
                            "Synchro agenda de « %s » vers %s échouée : %s (nouvel essai plus tard)",
                            event.get("name"), target, err,
                        )
                        continue
                    await self.store.async_mark_pushed(key)
                    pushed += 1
                    _LOGGER.debug("Synchro agenda : « %s » ajouté le %s dans %s", summary, day, target)
            return pushed

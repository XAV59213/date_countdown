"""Config flow for Date Countdown integration.

This module handles the configuration flow for the Date Countdown integration,
allowing users to edit events through the Home Assistant UI.
The 'Saint du jour' and 'Jour férié' sensors are enabled by default and not configurable.
"""

import logging
from typing import Any, Dict, Optional
import re
import voluptuous as vol
from datetime import date
from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers.selector import (
    BooleanSelector,
    EntitySelector,
    EntitySelectorConfig,
    EntityFilterSelectorConfig,
    NumberSelector,
    NumberSelectorConfig,
    NumberSelectorMode,
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TimeSelector,
)

from .const import (
    CONF_SYNC_CALENDAR,
    CONF_SYNC_DAYS_BEFORE,
    DEFAULT_SYNC_DAYS_BEFORE,
    MAX_SYNC_DAYS_BEFORE,
    CONF_NOTIFICATIONS,
    CONF_NOTIFY_DEATH,
    CONF_NOTIFY_ENABLED,
    CONF_NOTIFY_ENTITIES,
    CONF_NOTIFY_PERSISTENT,
    CONF_NOTIFY_REMINDER_DAYS,
    CONF_NOTIFY_TARGETS,
    CONF_NOTIFY_TIME,
    DATE_FORMAT,
    DOMAIN,
    EVENT_TYPES,
    MAX_NOTIFY_REMINDER_DAYS,
)
from .i18n import GENDERS, GENDER_UNSPECIFIED, empty_entry_title, event_type_label, normalize_gender
from .notifications import available_notify_targets, get_notification_options, normalize_time

# Types d'événements concernant une personne : genre proposé (accords des textes)
GENDERED_TYPES = ("birthday", "memorial", "retirement", "promotion")
CAREER_TYPES = ["normale", "longue"]


def _select(options: list[str], key: str, mode: SelectSelectorMode = SelectSelectorMode.DROPDOWN) -> SelectSelector:
    """Sélecteur traduit (translations/*.json : selector.<key>.options)."""
    return SelectSelector(SelectSelectorConfig(options=options, translation_key=key, mode=mode))


def _type_schema(default: str | None = None) -> vol.Schema:
    key = vol.Required("type", default=default) if default else vol.Required("type")
    return vol.Schema({key: _select(list(EVENT_TYPES), "event_type")})


def _gender_field(schema: dict, event_type: str, default: str = GENDER_UNSPECIFIED) -> None:
    if event_type in GENDERED_TYPES:
        schema[vol.Optional("gender", default=normalize_gender(default))] = _select(GENDERS, "gender")


def _sync_fields(schema: dict, event: dict | None = None) -> None:
    """Champs optionnels de synchro agenda (agenda cible + jours d'avance)."""
    event = event or {}
    target = event.get(CONF_SYNC_CALENDAR)
    key = (
        vol.Optional(CONF_SYNC_CALENDAR, description={"suggested_value": target})
        if target
        else vol.Optional(CONF_SYNC_CALENDAR)
    )
    schema[key] = EntitySelector(
        EntitySelectorConfig(
            domain="calendar",
            filter=EntityFilterSelectorConfig(
                domain="calendar",
                supported_features=["calendar.CalendarEntityFeature.CREATE_EVENT"],
            ),
        )
    )
    try:
        days = int(float(event.get(CONF_SYNC_DAYS_BEFORE, DEFAULT_SYNC_DAYS_BEFORE) or 0))
    except (TypeError, ValueError):
        days = DEFAULT_SYNC_DAYS_BEFORE
    schema[vol.Optional(CONF_SYNC_DAYS_BEFORE, default=max(0, days))] = NumberSelector(
        NumberSelectorConfig(min=0, max=MAX_SYNC_DAYS_BEFORE, step=1, mode=NumberSelectorMode.BOX)
    )


def _apply_sync(event_data: dict, user_input: dict) -> None:
    """Reporte les champs de synchro agenda saisis (absents = synchro désactivée)."""
    target = user_input.get(CONF_SYNC_CALENDAR)
    if isinstance(target, list):
        target = target[0] if target else None
    if target:
        event_data[CONF_SYNC_CALENDAR] = str(target)
        try:
            days = int(float(user_input.get(CONF_SYNC_DAYS_BEFORE, 0) or 0))
        except (TypeError, ValueError):
            days = 0
        days = max(0, min(days, MAX_SYNC_DAYS_BEFORE))
        if days:
            event_data[CONF_SYNC_DAYS_BEFORE] = days

OPTIONS_ACTIONS = ["edit", "notifications"]


def _action_schema(default: str = "edit") -> vol.Schema:
    """Menu des Options : modifier un événement ou régler les notifications."""
    return vol.Schema({
        vol.Required("action", default=default): SelectSelector(
            SelectSelectorConfig(
                options=OPTIONS_ACTIONS,
                translation_key="action",
                mode=SelectSelectorMode.LIST,
            )
        )
    })

_LOGGER = logging.getLogger(__name__)

def _generate_entry_title(events: list, language: str = "fr") -> str:
    """Generate a title for the config entry based on the list of events."""
    if not events:
        return empty_entry_title(language)
    event_names = []
    for event in events[:2]:
        prefix = f"{event.get('first_name', '')} {event['name']}".strip()
        event_type_name = event_type_label(event["type"], language)
        event_names.append(f"{prefix} - {event_type_name}")
    title = ", ".join(event_names)
    if len(events) > 2:
        title += "..."
    return title

class DateCountdownConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Date Countdown."""

    VERSION = 1
    MINOR_VERSION = 2  # 1.2 : champ « gender » sur chaque événement

    def __init__(self):
        """Initialize the config flow."""
        self._event_type = None

    async def async_step_user(self, user_input: Optional[Dict[str, Any]] = None) -> FlowResult:
        """Handle the initial step to select event type."""
        _LOGGER.debug("Starting async_step_user with user_input: %s", user_input)
        if user_input is not None:
            self._event_type = user_input["type"]
            _LOGGER.info("Selected event type: %s", self._event_type)
            return await self.async_step_event_details()

        _LOGGER.info("Showing form for step 'user' to select event type")
        return self.async_show_form(
            step_id="user",
            data_schema=_type_schema(),
            description_placeholders={"date_format": DATE_FORMAT}
        )

    async def async_step_event_details(self, user_input: Optional[Dict[str, Any]] = None) -> FlowResult:
        """Handle the step to collect event details."""
        _LOGGER.debug("async_step_event_details called with user_input: %s", user_input)
        errors = {}

        if user_input is not None:
            _LOGGER.debug("Processing event details: %s", user_input)
            # Validation des dates
            if self._event_type == "retirement":
                if not re.match(r"^\d{2}/\d{2}/\d{4}$", user_input["start_date"]):
                    errors["start_date"] = "invalid_date_format"
                    _LOGGER.error("Invalid start date format: %s", user_input["start_date"])
                if not errors:
                    try:
                        day, month, year = map(int, user_input["start_date"].split('/'))
                        date(year, month, day)
                    except (ValueError, TypeError) as e:
                        errors["start_date"] = "invalid_date_format"
                        _LOGGER.error("Date validation failed for start_date %s: %s", user_input["start_date"], e)
            else:
                if not re.match(r"^\d{2}/\d{2}/\d{4}$", user_input["date"]):
                    errors["date"] = "invalid_date_format"
                    _LOGGER.error("Invalid date format: %s", user_input["date"])
                elif self._event_type == "memorial" and user_input.get("death_date"):
                    if not re.match(r"^\d{2}/\d{2}/\d{4}$", user_input["death_date"]):
                        errors["death_date"] = "invalid_memorial_date"
                        _LOGGER.error("Invalid death date format: %s", user_input["death_date"])
                    else:
                        try:
                            day, month, year = map(int, user_input["death_date"].split('/'))
                            date(year, month, day)
                        except (ValueError, TypeError) as e:
                            errors["death_date"] = "invalid_memorial_date"
                            _LOGGER.error("Date validation failed for death_date %s: %s", user_input["death_date"], e)
                if not errors:
                    try:
                        day, month, year = map(int, user_input["date"].split('/'))
                        date(year, month, day)
                    except (ValueError, TypeError) as e:
                        errors["date"] = "invalid_date_format"
                        _LOGGER.error("Date validation failed for date %s: %s", user_input["date"], e)

            if not errors:
                _LOGGER.info("Creating entry with initial event: %s", user_input)
                initial_events = [
                    {
                        "name": user_input["name"],
                        "first_name": user_input.get("first_name", ""),
                        "type": self._event_type
                    }
                ]
                if self._event_type in GENDERED_TYPES:
                    initial_events[0]["gender"] = normalize_gender(user_input.get("gender"))
                if self._event_type == "retirement":
                    initial_events[0]["start_date"] = user_input["start_date"]
                    initial_events[0]["is_penible"] = user_input.get("is_penible", False)
                    initial_events[0]["career_type"] = user_input.get("career_type", "normale")
                elif self._event_type == "memorial" and user_input.get("death_date"):
                    initial_events[0]["death_date"] = user_input["death_date"]
                    initial_events[0]["date"] = user_input["date"]
                else:
                    initial_events[0]["date"] = user_input["date"]
                _apply_sync(initial_events[0], user_input)
                _LOGGER.debug("Prepared initial_events: %s", initial_events)
                try:
                    result = self.async_create_entry(
                        title=_generate_entry_title(initial_events, self.hass.config.language),
                        data={},
                        options={"events": initial_events}
                    )
                    _LOGGER.info("Entry created successfully, title: %s", _generate_entry_title(initial_events, self.hass.config.language))
                    return result
                except Exception as e:
                    _LOGGER.error("Failed to create entry: %s", e)
                    errors["base"] = "creation_failed"

        # Schéma pour la retraite
        if self._event_type == "retirement":
            schema = {
                vol.Required("name"): str,
                vol.Optional("first_name"): str,
                vol.Required("start_date"): str,
                vol.Optional("is_penible"): bool,
                vol.Required("career_type", default="normale"): _select(CAREER_TYPES, "career_type")
            }
        else:
            schema = {
                vol.Required("name"): str,
                vol.Optional("first_name"): str,
                vol.Required("date"): str,
            }
            if self._event_type == "memorial":
                schema[vol.Optional("death_date")] = str

        _gender_field(schema, self._event_type)
        _sync_fields(schema)
        _LOGGER.info("Showing form for step 'event_details' with event_type: %s", self._event_type)
        return self.async_show_form(
            step_id="event_details",
            data_schema=vol.Schema(schema),
            errors=errors,
            description_placeholders={"date_format": DATE_FORMAT}
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: config_entries.ConfigEntry) -> config_entries.OptionsFlow:
        """Get the options flow for this handler."""
        _LOGGER.debug("Initializing options flow for config_entry: %s", config_entry.entry_id)
        return DateCountdownOptionsFlow(config_entry)

class DateCountdownOptionsFlow(config_entries.OptionsFlow):
    """Handle options flow for Date Countdown, limited to editing events."""

    def __init__(self, config_entry: config_entries.ConfigEntry):
        """Initialize options flow."""
        _LOGGER.debug("Initializing DateCountdownOptionsFlow with config_entry: %s", config_entry.entry_id)
        self._entry_id = config_entry.entry_id
        self.events = None
        self._event_type = None
        self._event_index = 0

    async def async_step_init(self, user_input: Optional[Dict[str, Any]] = None) -> FlowResult:
        """Manage the options, limited to editing."""
        _LOGGER.debug("async_step_init called with user_input: %s", user_input)
        if self.events is None:
            config_entry = self.hass.config_entries.async_get_entry(self._entry_id)
            if not config_entry:
                _LOGGER.error("Config entry %s not found", self._entry_id)
                return self.async_show_form(
                    step_id="init",
                    data_schema=_action_schema(),
                    errors={"base": "config_entry_not_found"}
                )
            # Copie : ne pas modifier les options de l'entrée en place
            self.events = [dict(event) for event in config_entry.options.get("events", [])]
            _LOGGER.debug("Initialized events: %s", self.events)

        if user_input is not None and user_input.get("action") == "notifications":
            return await self.async_step_notifications()

        if not self.events:
            _LOGGER.warning("No events available for editing")
            return self.async_show_form(
                step_id="init",
                data_schema=_action_schema(),
                errors={"base": "no_events"}
            )

        if user_input is not None:
            action = user_input.get("action")
            _LOGGER.debug("Action selected: %s", action)
            if action != "edit":
                _LOGGER.warning("Invalid action received: %s", action)
                return self.async_show_form(
                    step_id="init",
                    data_schema=_action_schema(),
                    errors={"action": "invalid_action"}
                )
            _LOGGER.info("Selected action: edit")
            # Afficher le formulaire de sélection SANS soumission implicite
            # (passer {} faisait apparaître l'erreur « event_required » d'office)
            return await self.async_step_select_event()

        _LOGGER.info("Showing form for step 'init' with action: edit")
        return self.async_show_form(
            step_id="init",
            data_schema=_action_schema()
        )

    async def async_step_notifications(self, user_input: Optional[Dict[str, Any]] = None) -> FlowResult:
        """Régler les notifications natives (jour J, rappel J-N, notification persistante)."""
        config_entry = self.hass.config_entries.async_get_entry(self._entry_id)
        current = get_notification_options(config_entry)
        errors: Dict[str, str] = {}

        if user_input is not None:
            enabled = bool(user_input.get(CONF_NOTIFY_ENABLED, False))
            targets = [str(t).strip() for t in user_input.get(CONF_NOTIFY_TARGETS, []) if str(t).strip()]
            entities = [str(e) for e in user_input.get(CONF_NOTIFY_ENTITIES, []) or [] if e]
            persistent = bool(user_input.get(CONF_NOTIFY_PERSISTENT, False))
            for target in targets:
                if not target.startswith("notify.") or target == "notify.":
                    errors[CONF_NOTIFY_TARGETS] = "invalid_notify_target"
            if enabled and not targets and not entities and not persistent:
                errors["base"] = "no_notify_target"
            if not errors:
                notifications = {
                    CONF_NOTIFY_ENABLED: enabled,
                    CONF_NOTIFY_TARGETS: targets,
                    CONF_NOTIFY_TIME: normalize_time(user_input.get(CONF_NOTIFY_TIME)),
                    CONF_NOTIFY_REMINDER_DAYS: int(user_input.get(CONF_NOTIFY_REMINDER_DAYS, 0) or 0),
                    CONF_NOTIFY_PERSISTENT: persistent,
                    CONF_NOTIFY_ENTITIES: entities,
                    CONF_NOTIFY_DEATH: bool(user_input.get(CONF_NOTIFY_DEATH, False)),
                }
                _LOGGER.info("Notifications mises à jour pour %s : %s", self._entry_id, notifications)
                return self.async_create_entry(
                    title="",
                    data={**config_entry.options, CONF_NOTIFICATIONS: notifications},
                )
            current = {**current, **user_input}

        target_options = sorted(set(available_notify_targets(self.hass)) | set(current[CONF_NOTIFY_TARGETS]))
        schema = vol.Schema({
            vol.Required(CONF_NOTIFY_ENABLED, default=current[CONF_NOTIFY_ENABLED]): BooleanSelector(),
            vol.Optional(CONF_NOTIFY_TARGETS, default=current[CONF_NOTIFY_TARGETS]): SelectSelector(
                SelectSelectorConfig(
                    options=target_options,
                    multiple=True,
                    custom_value=True,
                    mode=SelectSelectorMode.DROPDOWN,
                )
            ),
            vol.Optional(CONF_NOTIFY_ENTITIES, default=current[CONF_NOTIFY_ENTITIES]): EntitySelector(
                EntitySelectorConfig(domain="notify", multiple=True)
            ),
            vol.Required(CONF_NOTIFY_TIME, default=current[CONF_NOTIFY_TIME]): TimeSelector(),
            vol.Required(CONF_NOTIFY_REMINDER_DAYS, default=current[CONF_NOTIFY_REMINDER_DAYS]): NumberSelector(
                NumberSelectorConfig(
                    min=0,
                    max=MAX_NOTIFY_REMINDER_DAYS,
                    step=1,
                    mode=NumberSelectorMode.BOX,
                )
            ),
            vol.Required(CONF_NOTIFY_DEATH, default=current[CONF_NOTIFY_DEATH]): BooleanSelector(),
            vol.Required(CONF_NOTIFY_PERSISTENT, default=current[CONF_NOTIFY_PERSISTENT]): BooleanSelector(),
        })
        return self.async_show_form(step_id="notifications", data_schema=schema, errors=errors)

    async def async_step_select_event(self, user_input: Optional[Dict[str, Any]] = None) -> FlowResult:
        """Handle selecting an event to edit."""
        _LOGGER.debug("async_step_select_event called with user_input: %s", user_input)
        if not self.events:
            _LOGGER.warning("No events available for selection")
            return self.async_show_form(
                step_id="init",
                data_schema=_action_schema(),
                errors={"base": "no_events"}
            )

        event_options = {}
        for i, event in enumerate(self.events):
            if "name" in event and "type" in event:
                label = f"{event.get('first_name', '')} {event['name']}".strip()
                event_options[str(i)] = f"{label} ({event_type_label(event['type'], self.hass.config.language)})"
            else:
                _LOGGER.warning("Invalid event at index %s: %s", i, event)
                continue

        if not event_options:
            _LOGGER.error("No valid events found for selection")
            return self.async_show_form(
                step_id="init",
                data_schema=_action_schema(),
                errors={"base": "no_events"}
            )

        if user_input is not None:
            selected = user_input.get("event")
            selected = None if selected is None else str(selected).strip()
            if selected not in event_options:
                _LOGGER.warning("No valid event selected in user_input: %s", user_input)
                return self.async_show_form(
                    step_id="select_event",
                    data_schema=self._select_event_schema(event_options),
                    errors={"event": "event_required"}
                )

            event_index = int(selected)
            _LOGGER.info("Selected event index: %s for editing", event_index)
            self._event_type = self.events[event_index]["type"]
            self._event_index = event_index
            return await self.async_step_edit_event_type()

        _LOGGER.info("Showing form for step 'select_event' with %d options", len(event_options))
        return self.async_show_form(
            step_id="select_event",
            data_schema=self._select_event_schema(event_options)
        )

    @staticmethod
    def _select_event_schema(event_options: Dict[str, str]) -> vol.Schema:
        """Liste des événements, le premier pré-sélectionné (valeur envoyée même sans clic)."""
        return vol.Schema({
            vol.Required("event", default=next(iter(event_options))): SelectSelector(
                SelectSelectorConfig(
                    options=[SelectOptionDict(value=key, label=label) for key, label in event_options.items()],
                    mode=SelectSelectorMode.LIST,
                )
            ),
        })

    async def async_step_edit_event_type(self, user_input: Optional[Dict[str, Any]] = None) -> FlowResult:
        """Handle selecting the event type for editing an event."""
        _LOGGER.debug("async_step_edit_event_type called with user_input: %s", user_input)
        event_index = self._event_index
        if user_input is not None and "type" in user_input:
            self._event_type = user_input["type"]
            _LOGGER.info("Selected event type for edit: %s", self._event_type)
            # Affiche le formulaire de détails (pas de soumission implicite)
            return await self.async_step_edit_event()

        event = self.events[event_index]
        return self.async_show_form(
            step_id="edit_event_type",
            data_schema=_type_schema(event["type"]),
            description_placeholders={"date_format": DATE_FORMAT}
        )

    async def async_step_edit_event(self, user_input: Optional[Dict[str, Any]] = None) -> FlowResult:
        """Handle editing an event."""
        _LOGGER.debug("async_step_edit_event called with user_input: %s", user_input)
        errors = {}
        event_index = self._event_index
        event = self.events[event_index]
        _LOGGER.debug("Editing event at index %s: %s", event_index, event)

        if user_input is not None:
            _LOGGER.debug("Processing edit event: %s", user_input)
            if self._event_type == "retirement":
                if not re.match(r"^\d{2}/\d{2}/\d{4}$", user_input["start_date"]):
                    errors["start_date"] = "invalid_date_format"
                    _LOGGER.error("Invalid start date format for edit: %s", user_input["start_date"])
                if not errors:
                    try:
                        day, month, year = map(int, user_input["start_date"].split('/'))
                        date(year, month, day)
                    except (ValueError, TypeError) as e:
                        errors["start_date"] = "invalid_date_format"
                        _LOGGER.error("Date validation failed for edit start_date %s: %s", user_input["start_date"], e)
            else:
                if not re.match(r"^\d{2}/\d{2}/\d{4}$", user_input["date"]):
                    errors["date"] = "invalid_date_format"
                    _LOGGER.error("Invalid date format for edit: %s", user_input["date"])
                elif self._event_type == "memorial" and user_input.get("death_date"):
                    if not re.match(r"^\d{2}/\d{2}/\d{4}$", user_input["death_date"]):
                        errors["death_date"] = "invalid_memorial_date"
                        _LOGGER.error("Invalid death date format for edit: %s", user_input["death_date"])
                    else:
                        try:
                            day, month, year = map(int, user_input["death_date"].split('/'))
                            date(year, month, day)
                        except (ValueError, TypeError) as e:
                            errors["death_date"] = "invalid_memorial_date"
                            _LOGGER.error("Date validation failed for edit death_date %s: %s", user_input["death_date"], e)
                if not errors:
                    try:
                        day, month, year = map(int, user_input["date"].split('/'))
                        date(year, month, day)
                    except (ValueError, TypeError) as e:
                        errors["date"] = "invalid_date_format"
                        _LOGGER.error("Date validation failed for edit date %s: %s", user_input["date"], e)

            if not errors:
                _LOGGER.info("Updating event at index %s: %s", event_index, user_input)
                event_data = {
                    "name": user_input["name"],
                    "first_name": user_input.get("first_name", ""),
                    "type": self._event_type
                }
                if self._event_type in GENDERED_TYPES:
                    event_data["gender"] = normalize_gender(user_input.get("gender", event.get("gender")))
                if self._event_type == "retirement":
                    event_data["start_date"] = user_input["start_date"]
                    event_data["is_penible"] = user_input.get("is_penible", False)
                    event_data["career_type"] = user_input.get("career_type", "normale")
                elif self._event_type == "memorial" and user_input.get("death_date"):
                    event_data["death_date"] = user_input["death_date"]
                    event_data["date"] = user_input["date"]
                else:
                    event_data["date"] = user_input["date"]
                _apply_sync(event_data, user_input)
                self.events[event_index] = event_data
                _LOGGER.info("Updated events list: %s", self.events)
                try:
                    config_entry = self.hass.config_entries.async_get_entry(self._entry_id)
                    self.hass.config_entries.async_update_entry(
                        config_entry,
                        title=_generate_entry_title(self.events, self.hass.config.language)
                    )
                    _LOGGER.info("Saving edited event for config entry %s", self._entry_id)
                    # Conserve les autres options (notifications) ; le listener recharge l'entrée
                    return self.async_create_entry(
                        title="",
                        data={**config_entry.options, "events": self.events}
                    )
                except Exception as e:
                    _LOGGER.error("Failed to update entry after editing event: %s", e)
                    errors["base"] = "update_failed"

        if self._event_type == "retirement":
            schema = {
                vol.Required("name", default=event.get("name", "")): str,
                vol.Optional("first_name", default=event.get("first_name", "")): str,
                vol.Required("start_date", default=event.get("start_date", "")): str,
                vol.Optional("is_penible", default=event.get("is_penible", False)): bool,
                vol.Required("career_type", default=event.get("career_type", "normale")): _select(CAREER_TYPES, "career_type")
            }
        else:
            schema = {
                vol.Required("name", default=event.get("name", "")): str,
                vol.Optional("first_name", default=event.get("first_name", "")): str,
                vol.Required("date", default=event.get("date", "")): str,
            }
            if self._event_type == "memorial":
                schema[vol.Optional("death_date", default=event.get("death_date", ""))] = str

        _gender_field(schema, self._event_type, event.get("gender", GENDER_UNSPECIFIED))
        _sync_fields(schema, event)
        _LOGGER.info("Showing form for step 'edit_event' with event_type: %s", self._event_type)
        return self.async_show_form(
            step_id="edit_event",
            data_schema=vol.Schema(schema),
            errors=errors,
            description_placeholders={"date_format": DATE_FORMAT}
        )

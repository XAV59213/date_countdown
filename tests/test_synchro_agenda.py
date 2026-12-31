"""Tests de la synchro agenda (Google Agenda, agenda local, CalDAV…)."""
from datetime import date, datetime, timedelta

import pytest
from freezegun.api import FrozenDateTimeFactory
from pytest_homeassistant_custom_component.common import MockConfigEntry, MockEntityPlatform, async_fire_time_changed

from homeassistant.components.calendar import CalendarEntity, CalendarEntityFeature
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.util import dt as dt_util

from custom_components.date_countdown.calendar_sync import (
    CalendarSyncManager,
    async_get_sync_store,
    next_occurrences,
    sync_description,
)
from custom_components.date_countdown.const import DOMAIN

BIRTHDAY = {"name": "Dupont", "first_name": "Océane", "type": "birthday", "date": "15/06/2001"}
MEMORIAL = {"name": "Martin", "first_name": "Jeanne", "type": "memorial", "date": "02/05/1930", "death_date": "10/11/2010"}
TARGET = "calendar.google_famille"


class FakeGoogleCalendar(CalendarEntity):
    """Agenda factice qui accepte calendar.create_event (comme Google Agenda)."""

    _attr_supported_features = CalendarEntityFeature.CREATE_EVENT
    _attr_should_poll = False

    def __init__(self, entity_id=TARGET, fail=False, features=CalendarEntityFeature.CREATE_EVENT):
        self.entity_id = entity_id
        self._attr_name = "Famille"
        self._attr_supported_features = features
        self.fail = fail
        self.created: list[dict] = []

    @property
    def event(self):
        return None

    async def async_get_events(self, hass, start_date, end_date):
        return []

    async def async_create_event(self, **kwargs):
        if self.fail:
            raise RuntimeError("Google indisponible")
        self.created.append(kwargs)


def _local(year, month, day, hour=10, minute=0):
    return dt_util.as_utc(datetime(year, month, day, hour, minute, tzinfo=dt_util.get_default_time_zone()))


def _entry(events):
    return MockConfigEntry(domain=DOMAIN, title="Test", data={}, options={"events": [dict(e) for e in events]})


async def _add_target(hass, entity):
    platform = MockEntityPlatform(hass, domain="calendar", platform_name="google")
    await platform.async_add_entities([entity])
    await hass.async_block_till_done()
    return entity


async def _setup(hass, entry):
    hass.config.language = "fr"
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    return entry


async def _manager(hass, entry) -> CalendarSyncManager:
    return CalendarSyncManager(hass, entry, await async_get_sync_store(hass))


def _schema_field(result, name):
    for key in result["data_schema"].schema:
        if str(key) == name:
            return key
    raise AssertionError(f"champ {name} absent")


# --- Occurrences (pur) -------------------------------------------------------

def test_next_occurrences_yearly_and_memorial():
    occ = next_occurrences(BIRTHDAY, date(2026, 6, 20), "fr")
    assert [(k, d) for k, d, _ in occ] == [("event", date(2027, 6, 15))]
    assert "Océane Dupont - Anniversaire" in occ[0][2] and "26 ans" in occ[0][2]
    # Le jour J lui-même est encore la prochaine occurrence
    assert next_occurrences(BIRTHDAY, date(2026, 6, 15), "fr")[0][1] == date(2026, 6, 15)
    kinds = {k: d for k, d, _ in next_occurrences(MEMORIAL, date(2026, 1, 1), "fr")}
    assert kinds == {"event": date(2026, 5, 2), "death": date(2026, 11, 10)}


def test_retirement_past_not_synced():
    future = {"name": "X", "type": "retirement", "start_date": "01/09/1995", "career_type": "normale"}
    assert next_occurrences(future, date(2026, 1, 1))[0][1] == date(2040, 9, 1)
    assert next_occurrences(future, date(2041, 1, 1)) == []


def test_description_languages():
    assert sync_description("fr") == "Ajouté par Souvenirs et Célébrations"
    assert sync_description("de") == "Hinzugefügt von Souvenirs et Célébrations"
    assert sync_description("en-GB") == "Added by Souvenirs et Célébrations"
    assert sync_description("xx") == "Added by Souvenirs et Célébrations"


# --- Synchro ------------------------------------------------------------------

async def test_no_target_no_call(hass: HomeAssistant, freezer: FrozenDateTimeFactory):
    freezer.move_to(_local(2026, 6, 1))
    target = await _add_target(hass, FakeGoogleCalendar())
    await _setup(hass, _entry([BIRTHDAY]))
    assert target.created == []


async def test_push_all_day_once_then_next_year(hass: HomeAssistant, freezer: FrozenDateTimeFactory):
    freezer.move_to(_local(2026, 6, 1))
    target = await _add_target(hass, FakeGoogleCalendar())
    entry = await _setup(hass, _entry([{**BIRTHDAY, "sync_calendar": TARGET}]))
    # Ajouté au démarrage, en journée entière
    assert len(target.created) == 1
    created = target.created[0]
    assert created["dtstart"] == date(2026, 6, 15)
    assert created["dtend"] == date(2026, 6, 16)
    assert "Océane Dupont - Anniversaire" in created["summary"] and "25 ans" in created["summary"]
    assert created["description"] == "Ajouté par Souvenirs et Célébrations"

    manager = await _manager(hass, entry)
    assert await manager.async_sync() == 0  # pas de doublon
    await hass.config_entries.async_reload(entry.entry_id)
    await hass.async_block_till_done()
    assert len(target.created) == 1  # rechargement : toujours pas de doublon

    # Vérification quotidienne après le jour J : prochaine occurrence (2027)
    freezer.move_to(_local(2026, 6, 16, 0, 5))
    async_fire_time_changed(hass, _local(2026, 6, 16, 0, 5))
    await hass.async_block_till_done()
    assert len(target.created) == 2
    assert target.created[1]["dtstart"] == date(2027, 6, 15)
    assert "26 ans" in target.created[1]["summary"]


async def test_days_before(hass: HomeAssistant, freezer: FrozenDateTimeFactory):
    freezer.move_to(_local(2026, 6, 1))
    target = await _add_target(hass, FakeGoogleCalendar())
    entry = await _setup(hass, _entry([{**BIRTHDAY, "sync_calendar": TARGET, "sync_days_before": 7}]))
    assert target.created == []  # 14 jours avant : trop tôt
    manager = await _manager(hass, entry)
    assert await manager.async_sync(today=date(2026, 6, 8)) == 1
    assert target.created[0]["dtstart"] == date(2026, 6, 15)


async def test_memorial_pushes_death_anniversary(hass: HomeAssistant, freezer: FrozenDateTimeFactory):
    freezer.move_to(_local(2026, 1, 1))
    target = await _add_target(hass, FakeGoogleCalendar())
    await _setup(hass, _entry([{**MEMORIAL, "sync_calendar": TARGET}]))
    assert sorted(c["dtstart"] for c in target.created) == [date(2026, 5, 2), date(2026, 11, 10)]
    assert any("Anniversaire du décès" in c["summary"] for c in target.created)


async def test_missing_target_warns_then_retries(hass: HomeAssistant, freezer: FrozenDateTimeFactory, caplog):
    freezer.move_to(_local(2026, 6, 1))
    entry = await _setup(hass, _entry([{**BIRTHDAY, "sync_calendar": TARGET}]))
    assert "agenda introuvable" in caplog.text
    target = await _add_target(hass, FakeGoogleCalendar())
    assert await (await _manager(hass, entry)).async_sync() == 1
    assert len(target.created) == 1


async def test_unavailable_target_warns(hass: HomeAssistant, freezer: FrozenDateTimeFactory, caplog):
    freezer.move_to(_local(2026, 6, 1))
    target = await _add_target(hass, FakeGoogleCalendar())
    target._attr_available = False
    target.async_write_ha_state()
    entry = await _setup(hass, _entry([{**BIRTHDAY, "sync_calendar": TARGET}]))
    assert target.created == []
    assert "agenda indisponible" in caplog.text
    target._attr_available = True
    target.async_write_ha_state()
    assert await (await _manager(hass, entry)).async_sync() == 1


async def test_target_without_create_event(hass: HomeAssistant, freezer: FrozenDateTimeFactory, caplog):
    freezer.move_to(_local(2026, 6, 1))
    target = await _add_target(hass, FakeGoogleCalendar(features=0))
    await _setup(hass, _entry([{**BIRTHDAY, "sync_calendar": TARGET}]))
    assert target.created == []
    assert "n'accepte pas la création" in caplog.text


async def test_service_failure_warns_and_retries(hass: HomeAssistant, freezer: FrozenDateTimeFactory, caplog):
    freezer.move_to(_local(2026, 6, 1))
    target = await _add_target(hass, FakeGoogleCalendar(fail=True))
    entry = await _setup(hass, _entry([{**BIRTHDAY, "sync_calendar": TARGET}]))
    assert "échouée" in caplog.text
    target.fail = False
    assert await (await _manager(hass, entry)).async_sync() == 1
    assert len(target.created) == 1


async def test_missing_service_warns(hass: HomeAssistant, freezer: FrozenDateTimeFactory, caplog):
    freezer.move_to(_local(2026, 6, 1))
    target = await _add_target(hass, FakeGoogleCalendar())
    entry = await _setup(hass, _entry([{**BIRTHDAY, "sync_calendar": TARGET}]))
    assert len(target.created) == 1
    hass.services.async_remove("calendar", "create_event")
    assert await (await _manager(hass, entry)).async_sync(today=date(2027, 1, 1)) == 0
    assert "calendar.create_event" in caplog.text


# --- Flux ----------------------------------------------------------------------

async def test_options_flow_sets_and_clears_sync(hass: HomeAssistant, freezer: FrozenDateTimeFactory):
    freezer.move_to(_local(2026, 6, 1))
    target = await _add_target(hass, FakeGoogleCalendar())
    entry = await _setup(hass, _entry([BIRTHDAY]))
    result = await hass.config_entries.options.async_init(entry.entry_id)
    result = await hass.config_entries.options.async_configure(result["flow_id"], {"action": "edit"})
    result = await hass.config_entries.options.async_configure(result["flow_id"], {"event": "0"})
    result = await hass.config_entries.options.async_configure(result["flow_id"], {"type": "birthday"})
    assert result["step_id"] == "edit_event"
    fields = [str(k) for k in result["data_schema"].schema]
    assert "sync_calendar" in fields and "sync_days_before" in fields
    result = await hass.config_entries.options.async_configure(
        result["flow_id"],
        {"name": "Dupont", "first_name": "Océane", "date": "15/06/2001",
         "sync_calendar": TARGET, "sync_days_before": 30},
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    assert entry.options["events"][0]["sync_calendar"] == TARGET
    assert entry.options["events"][0]["sync_days_before"] == 30
    assert len(target.created) == 1

    # Le champ est pré-rempli, puis vidé : la synchro est désactivée
    result = await hass.config_entries.options.async_init(entry.entry_id)
    result = await hass.config_entries.options.async_configure(result["flow_id"], {"action": "edit"})
    result = await hass.config_entries.options.async_configure(result["flow_id"], {"event": "0"})
    result = await hass.config_entries.options.async_configure(result["flow_id"], {"type": "birthday"})
    assert _schema_field(result, "sync_calendar").description == {"suggested_value": TARGET}
    result = await hass.config_entries.options.async_configure(
        result["flow_id"], {"name": "Dupont", "first_name": "Océane", "date": "15/06/2001"}
    )
    await hass.async_block_till_done()
    assert "sync_calendar" not in entry.options["events"][0]
    assert "sync_days_before" not in entry.options["events"][0]


async def test_config_flow_with_sync(hass: HomeAssistant, freezer: FrozenDateTimeFactory):
    freezer.move_to(_local(2026, 6, 1))
    target = await _add_target(hass, FakeGoogleCalendar())
    hass.config.language = "fr"
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": "user"})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"type": "birthday"})
    assert "sync_calendar" in [str(k) for k in result["data_schema"].schema]
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {"name": "Dupont", "first_name": "Océane", "date": "15/06/2001", "sync_calendar": TARGET},
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    assert result["options"]["events"][0]["sync_calendar"] == TARGET
    assert "sync_days_before" not in result["options"]["events"][0]
    assert len(target.created) == 1

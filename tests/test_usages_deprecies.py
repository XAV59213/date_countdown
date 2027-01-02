"""Vérifie les API actuelles de Home Assistant et le comportement des entités."""
from datetime import date, datetime
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock

from pytest_homeassistant_custom_component.common import MockConfigEntry

from homeassistant.components.http import StaticPathConfig

from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.util import dt as dt_util

from custom_components.date_countdown.binary_sensor import DateCountdownTodaySensor
from custom_components.date_countdown.calendar_sync import _calendar_for
from custom_components.date_countdown.config_flow import DateCountdownOptionsFlow
from custom_components.date_countdown.const import DOMAIN, URL_BASE
from custom_components.date_countdown.entity import event_device_info, event_unique_id
from custom_components.date_countdown.frontend import JSModuleRegistration
from custom_components.date_countdown.sensor import DateCountdownSensor, new_calculator

BIRTHDAY = {"name": "Descamps", "first_name": "Anais", "type": "birthday", "date": "15/06/2001"}


def test_main_sensor_native_attributes() -> None:
    sensor = new_calculator(BIRTHDAY, "fr")
    assert sensor.native_value is None
    assert sensor.extra_state_attributes["event_type"] == "birthday"

    sensor.update_for_date(date(2026, 6, 14))
    assert "state" not in DateCountdownSensor.__dict__
    assert "extra_state_attributes" not in DateCountdownSensor.__dict__
    assert sensor.native_value == 1
    assert sensor.native_unit_of_measurement == "days"
    assert sensor.extra_state_attributes["years"] == 25

    sensor.update_for_date(date(2026, 6, 15))
    assert sensor.native_value == 0


def test_invalid_date_refreshes_sensor() -> None:
    sensor = new_calculator(dict(BIRTHDAY), "fr")
    sensor.update_for_date(date(2026, 6, 14))
    sensor._event_date = "invalid"
    sensor.update_for_date(date(2026, 6, 14))
    assert sensor.native_value is None
    assert sensor.extra_state_attributes == sensor._build_extra_state_attributes()


def test_binary_sensor_attributes() -> None:
    binary = DateCountdownTodaySensor(
        BIRTHDAY, event_device_info("entry", BIRTHDAY, {}, "fr"), "today", "fr"
    )
    assert "is_on" not in DateCountdownTodaySensor.__dict__
    assert "extra_state_attributes" not in DateCountdownTodaySensor.__dict__

    binary.refresh(date(2026, 6, 14))
    assert binary.is_on is False
    assert binary.extra_state_attributes == {"occasion": None}

    binary.refresh(date(2026, 6, 15))
    assert binary.is_on is True
    assert binary.extra_state_attributes == {"occasion": "birthday"}


async def test_dynamic_attributes_follow_language(hass: HomeAssistant) -> None:
    await hass.config.async_set_time_zone("Europe/Paris")
    hass.config.language = "fr"
    entry = MockConfigEntry(domain=DOMAIN, title="Test", data={}, options={"events": [BIRTHDAY]}, minor_version=2)
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    entity_id = er.async_get(hass).async_get_entity_id("sensor", DOMAIN, event_unique_id(BIRTHDAY))
    component = hass.data["sensor"]
    sensor = component.get_entity(entity_id)
    sensor.notifications_enabled = True
    sensor.update_for_date(date(2026, 6, 14))
    sensor.async_write_ha_state()
    french = hass.states.get(entity_id).attributes["age_category"]
    hass.config.language = "en"
    sensor.async_write_ha_state()
    state = hass.states.get(entity_id)
    assert state.attributes["notifications_enabled"] is True
    assert state.attributes["unit_of_measurement"] == "days"
    assert state.attributes["age_category"] != french
    assert state.attributes["age_category"] == sensor._build_extra_state_attributes()["age_category"]


async def test_calendar_uses_default_time_zone(hass: HomeAssistant) -> None:
    await hass.config.async_set_time_zone("America/New_York")
    calendar = _calendar_for(BIRTHDAY, "fr")
    tz = dt_util.get_default_time_zone()
    assert calendar.event.start.tzinfo == tz
    events = await calendar.async_get_events(
        hass,
        datetime(2026, 6, 1, tzinfo=tz),
        datetime(2026, 6, 30, tzinfo=tz),
    )
    assert len(events) == 1
    assert events[0].start.tzinfo == tz
    assert events[0].start.date() == date(2026, 6, 15)


def test_event_selector_options() -> None:
    schema = DateCountdownOptionsFlow._select_event_schema({"0": "Anais", "1": "Paul"})
    key = next(iter(schema.schema))
    selector = schema.schema[key]
    assert selector.config["options"] == [
        {"value": "0", "label": "Anais"},
        {"value": "1", "label": "Paul"},
    ]


async def test_static_path_is_string(hass: HomeAssistant) -> None:
    hass.http = MagicMock()
    hass.http.async_register_static_paths = AsyncMock()
    try:
        registration = JSModuleRegistration(hass)
        await registration._async_register_path()
        config = hass.http.async_register_static_paths.call_args.args[0][0]
    finally:
        hass.http = None
    assert isinstance(config, StaticPathConfig)
    assert config.url_path == URL_BASE
    assert isinstance(config.path, str)
    assert Path(config.path).name == "frontend"

"""S005: config flow, options flow, reload and unload."""
import json
from pathlib import Path

import pytest
from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResultType, InvalidData

from custom_components.inverter_controller.config_flow import get_full_schema
from custom_components.inverter_controller.const import (
    DEFAULT_ALPHA,
    DEFAULT_BOOST_THRESHOLD,
    DEFAULT_EMPTY_THRESHOLD,
    DEFAULT_EXPORT_THRESHOLD,
    DEFAULT_IMPORT_THRESHOLD,
    DEFAULT_MAX_POWER,
    DEFAULT_MIN_POWER,
    DEFAULT_SOLAR_MARGIN,
    DEFAULT_STARTUP_LIMITER,
    DEFAULT_STEP_SIZE,
    DOMAIN,
)

from .conftest import GRID, LIMIT, SOC, SOLAR, coordinator, feed, start

REQUIRED = {"grid_sensor": GRID, "soc_sensor": SOC, "solar_sensor": SOLAR, "inverter_limit_entity": LIMIT}


async def test_the_setup_form_asks_for_the_four_entities_and_the_tuning(hass):
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"
    keys = {str(k) for k in result["data_schema"].schema}
    assert keys == set(REQUIRED) | {
        "min_power", "max_power", "step_size", "import_threshold", "export_threshold",
        "solar_margin", "solar_ema_alpha", "boost_threshold", "empty_threshold", "startup_limiter",
    }


async def test_submitting_the_form_creates_an_entry_with_the_defaults(hass):
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], REQUIRED)
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "Inverter Controller"
    assert result["data"] == {
        **REQUIRED,
        "min_power": DEFAULT_MIN_POWER,
        "max_power": DEFAULT_MAX_POWER,
        "step_size": DEFAULT_STEP_SIZE,
        "import_threshold": DEFAULT_IMPORT_THRESHOLD,
        "export_threshold": DEFAULT_EXPORT_THRESHOLD,
        "solar_margin": DEFAULT_SOLAR_MARGIN,
        "solar_ema_alpha": DEFAULT_ALPHA,
        "boost_threshold": DEFAULT_BOOST_THRESHOLD,
        "empty_threshold": DEFAULT_EMPTY_THRESHOLD,
        "startup_limiter": DEFAULT_STARTUP_LIMITER,
    }


async def test_the_form_refuses_a_missing_entity(hass):
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    with pytest.raises(InvalidData):
        await hass.config_entries.flow.async_configure(result["flow_id"], {"grid_sensor": GRID})


async def test_the_options_form_starts_from_the_saved_values(hass):
    entry = await start(hass, min_power=120)
    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "init"
    defaults = {str(k): k.default() for k in result["data_schema"].schema if k.default is not None}
    assert defaults["min_power"] == 120
    assert defaults["grid_sensor"] == GRID


async def test_saved_options_take_over_and_restart_the_controller(hass, set_value_calls):
    entry = await start(hass)
    first = coordinator(hass, entry)
    result = await hass.config_entries.options.async_init(entry.entry_id)
    result = await hass.config_entries.options.async_configure(result["flow_id"], {**REQUIRED, "step_size": 10})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    assert entry.options["step_size"] == 10
    assert coordinator(hass, entry) is not first
    await feed(hass, grid=100, soc=50, solar=500, limit=200)
    assert [c.data["value"] for c in set_value_calls] == [210]


async def test_options_win_over_the_entry_data(hass):
    entry = await start(hass, options={"max_power": 300}, max_power=800)
    assert coordinator(hass, entry).get_cfg("max_power") == 300
    assert coordinator(hass, entry).get_cfg("missing", "fallback") == "fallback"


async def test_the_schema_offers_its_defaults(hass):
    schema = get_full_schema()
    assert schema(REQUIRED)["step_size"] == DEFAULT_STEP_SIZE


async def test_unloading_stops_the_controller(hass, set_value_calls):
    entry = await start(hass)
    assert await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()
    await feed(hass, grid=100, soc=50, solar=500, limit=200)
    assert set_value_calls == []


async def test_the_english_texts_cover_every_form_field(hass):
    texts = json.loads(Path("custom_components/inverter_controller/translations/en.json").read_text())
    fields = {str(k) for k in get_full_schema().schema}
    assert set(texts["config"]["step"]["user"]["data"]) == fields
    assert set(texts["options"]["step"]["init"]["data"]) == fields

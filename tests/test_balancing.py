"""S001: the controller steps the inverter limit toward the house load."""
from custom_components.inverter_controller.const import DOMAIN

from .conftest import GRID, LIMIT, SOC, SOLAR, coordinator, feed, start


async def test_import_above_the_threshold_raises_the_limit_by_one_step(hass, set_value_calls):
    entry = await start(hass)
    await feed(hass, grid=100, soc=50, solar=500, limit=200)
    assert [c.data for c in set_value_calls] == [{"entity_id": LIMIT, "value": 250}]
    data = coordinator(hass, entry).data
    assert data["target_power"] == 250
    assert data["logic_state"] == "Importing (Increase)"


async def test_export_below_the_threshold_lowers_the_limit_by_one_step(hass, set_value_calls):
    entry = await start(hass)
    await feed(hass, grid=-50, soc=50, solar=500, limit=300)
    assert [c.data["value"] for c in set_value_calls] == [250]
    assert coordinator(hass, entry).data["logic_state"] == "Exporting (Decrease)"


async def test_readings_inside_the_deadband_leave_the_limit_alone(hass, set_value_calls):
    entry = await start(hass)
    await feed(hass, grid=5, soc=50, solar=500, limit=300)
    await feed(hass, grid=-15, soc=50, solar=500, limit=300)
    assert set_value_calls == []
    data = coordinator(hass, entry).data
    assert data["target_power"] == 300
    assert data["logic_state"] == "Balanced"


async def test_thresholds_and_step_come_from_the_configuration(hass, set_value_calls):
    await start(hass, import_threshold=50, step_size=20)
    await feed(hass, grid=40, soc=50, solar=500, limit=300)
    assert set_value_calls == []
    await feed(hass, grid=60, soc=50, solar=500, limit=300)
    assert [c.data["value"] for c in set_value_calls] == [320]


async def test_the_target_never_leaves_the_minimum_and_maximum(hass, set_value_calls):
    entry = await start(hass)
    await feed(hass, grid=100, soc=50, solar=500, limit=800)
    assert coordinator(hass, entry).data["target_power"] == 800
    await feed(hass, grid=-100, soc=50, solar=500, limit=100)
    assert coordinator(hass, entry).data["target_power"] == 100
    assert set_value_calls == []


async def test_the_limit_is_written_only_when_the_target_differs(hass, set_value_calls):
    await start(hass)
    await feed(hass, grid=100, soc=50, solar=500, limit=200)
    await feed(hass, grid=101, soc=50, solar=500, limit=200)
    assert len(set_value_calls) == 2
    await feed(hass, grid=0, soc=50, solar=500, limit=250)
    assert len(set_value_calls) == 2


async def test_the_inverter_limit_entity_may_be_any_number_domain(hass):
    from pytest_homeassistant_custom_component.common import async_mock_service

    await start(hass, inverter_limit_entity="number.inverter_limit")
    calls = async_mock_service(hass, "number", "set_value")
    hass.states.async_set("number.inverter_limit", "200")
    for entity, value in ((GRID, "100"), (SOC, "50"), (SOLAR, "500")):
        hass.states.async_set(entity, value)
    await hass.async_block_till_done()
    assert [c.data for c in calls] == [{"entity_id": "number.inverter_limit", "value": 250}]


async def test_a_disabled_controller_calculates_but_does_not_write(hass, set_value_calls):
    entry = await start(hass)
    coordinator(hass, entry).enabled = False
    await feed(hass, grid=100, soc=50, solar=500, limit=200)
    assert set_value_calls == []
    assert coordinator(hass, entry).data["target_power"] == 250


async def test_an_unreadable_sensor_skips_the_run(hass, set_value_calls):
    entry = await start(hass)
    await feed(hass, grid="unavailable", soc=50, solar=500, limit=200)
    hass.states.async_set(SOC, "unknown")
    hass.states.async_set(GRID, "100")
    await hass.async_block_till_done()
    assert set_value_calls == []
    assert coordinator(hass, entry).data["logic_state"] == "Initializing"


async def test_a_missing_sensor_skips_the_run(hass, set_value_calls):
    entry = await start(hass)
    hass.states.async_set(GRID, "100")
    hass.states.async_set(SOC, "50")
    await hass.async_block_till_done()
    assert set_value_calls == []
    assert coordinator(hass, entry).data["logic_state"] == "Initializing"


async def test_the_controller_waits_for_the_first_reading(hass, set_value_calls):
    entry = await start(hass)
    assert coordinator(hass, entry).data["logic_state"] == "Initializing"
    assert coordinator(hass, entry).data["target_power"] == 100
    assert set_value_calls == []
    assert DOMAIN in hass.data


async def test_the_statistics_follow_the_reading(hass):
    entry = await start(hass)
    await feed(hass, grid=-30, soc=50, solar=400, limit=200)
    data = coordinator(hass, entry).data
    assert data["house_load"] == 170.0
    assert data["solar_yield"] == 50.0
    assert data["solar_ema"] == 400.0


async def test_the_solar_yield_is_zero_without_sun(hass):
    entry = await start(hass)
    await feed(hass, grid=0, soc=50, solar=0, limit=200)
    assert coordinator(hass, entry).data["solar_yield"] == 0


async def test_the_solar_average_smooths_with_alpha(hass):
    entry = await start(hass)
    await feed(hass, grid=0, soc=50, solar=1000, limit=200)
    await feed(hass, grid=1, soc=50, solar=0, limit=200)
    assert coordinator(hass, entry).data["solar_ema"] == 700.0


async def test_the_smoothing_factor_comes_from_the_configuration(hass):
    entry = await start(hass, solar_ema_alpha=0.5)
    await feed(hass, grid=0, soc=50, solar=1000, limit=200)
    await feed(hass, grid=1, soc=50, solar=0, limit=200)
    assert coordinator(hass, entry).data["solar_ema"] == 500.0

"""S004: entities, statistics and the master switch."""
from homeassistant.helpers import device_registry as dr, entity_registry as er

from custom_components.inverter_controller.const import DOMAIN

from .conftest import coordinator, feed, start

SENSORS = {
    "target_power": ("Inverter Target Power", "W"),
    "solar_ema": ("Inverter Solar EMA", "W"),
    "house_load": ("Inverter Estimated House Load", "W"),
    "solar_yield": ("Inverter Solar Yield Ratio", "%"),
    "logic_state": ("Inverter Controller State", None),
}


def state_of(hass, platform, entry, key):
    entity_id = er.async_get(hass).async_get_entity_id(platform, DOMAIN, f"{entry.entry_id}_{key}")
    assert entity_id, key
    return hass.states.get(entity_id)


async def test_five_sensors_show_the_controller_values(hass):
    entry = await start(hass)
    await feed(hass, grid=-30, soc=50, solar=400, limit=200)
    for key, (name, unit) in SENSORS.items():
        state = state_of(hass, "sensor", entry, key)
        registered = er.async_get(hass).async_get(state.entity_id)
        assert registered.original_name == name
        assert state.attributes.get("unit_of_measurement") == unit
    assert state_of(hass, "sensor", entry, "house_load").state == "170.0"
    assert state_of(hass, "sensor", entry, "solar_yield").state == "50.0"
    assert state_of(hass, "sensor", entry, "logic_state").state == "Exporting (Decrease)"


async def test_the_power_sensors_have_the_power_device_class(hass):
    entry = await start(hass)
    for key in ("target_power", "solar_ema", "house_load"):
        assert state_of(hass, "sensor", entry, key).attributes["device_class"] == "power"
    assert "device_class" not in state_of(hass, "sensor", entry, "solar_yield").attributes


async def test_two_binary_sensors_show_boost_and_guard(hass):
    entry = await start(hass)
    await feed(hass, grid=0, soc=96, solar=600, limit=300)
    assert state_of(hass, "binary_sensor", entry, "hard_boost").state == "on"
    assert state_of(hass, "binary_sensor", entry, "guard_active").state == "off"
    await feed(hass, grid=1, soc=50, solar=600, limit=300)
    assert state_of(hass, "binary_sensor", entry, "hard_boost").state == "off"


async def test_every_entity_belongs_to_one_device(hass):
    entry = await start(hass)
    devices = dr.async_entries_for_config_entry(dr.async_get(hass), entry.entry_id)
    assert [d.name for d in devices] == ["Inverter Controller"]
    registry = er.async_get(hass)
    entries = er.async_entries_for_config_entry(registry, entry.entry_id)
    assert len(entries) == 8
    assert {e.device_id for e in entries} == {devices[0].id}
    assert all(e.unique_id.startswith(entry.entry_id + "_") for e in entries)


async def test_the_master_switch_stops_and_resumes_the_writes(hass, set_value_calls):
    entry = await start(hass)
    switch = state_of(hass, "switch", entry, "enabled")
    assert switch.state == "on"
    assert er.async_get(hass).async_get(switch.entity_id).original_name == "Inverter Controller Enabled"
    await hass.services.async_call("switch", "turn_off", {"entity_id": switch.entity_id}, blocking=True)
    assert coordinator(hass, entry).enabled is False
    assert state_of(hass, "switch", entry, "enabled").state == "off"
    await feed(hass, grid=100, soc=50, solar=500, limit=200)
    assert set_value_calls == []
    await hass.services.async_call("switch", "turn_on", {"entity_id": switch.entity_id}, blocking=True)
    await feed(hass, grid=101, soc=50, solar=500, limit=200)
    assert [c.data["value"] for c in set_value_calls] == [250]

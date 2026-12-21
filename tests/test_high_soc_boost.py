"""S003: high state of charge, solar passthrough and hysteresis."""
from .conftest import coordinator, feed, start


async def test_a_full_battery_passes_the_solar_power_through(hass, set_value_calls):
    entry = await start(hass)
    await feed(hass, grid=0, soc=96, solar=600, limit=300)
    data = coordinator(hass, entry).data
    assert data["hard_boost"] is True
    assert data["target_power"] == 550
    assert data["logic_state"] == "Boosting (Passthrough: 550W)"
    assert [c.data["value"] for c in set_value_calls] == [550]


async def test_a_full_battery_still_covers_the_load_when_the_sun_is_weak(hass):
    entry = await start(hass)
    await feed(hass, grid=100, soc=96, solar=100, limit=400)
    data = coordinator(hass, entry).data
    assert data["target_power"] == 450
    assert data["logic_state"] == "Boosting (Covering Load)"


async def test_the_passthrough_margin_comes_from_the_configuration(hass):
    entry = await start(hass, solar_margin=100)
    await feed(hass, grid=0, soc=96, solar=600, limit=300)
    assert coordinator(hass, entry).data["target_power"] == 500


async def test_the_boost_stays_on_until_two_points_below_the_threshold(hass):
    entry = await start(hass)
    await feed(hass, grid=0, soc=95, solar=600, limit=300)
    assert coordinator(hass, entry).data["hard_boost"] is True
    await feed(hass, grid=1, soc=94, solar=600, limit=300)
    assert coordinator(hass, entry).data["hard_boost"] is True
    await feed(hass, grid=0, soc=93, solar=600, limit=300)
    assert coordinator(hass, entry).data["hard_boost"] is False


async def test_below_the_threshold_the_boost_does_not_start(hass):
    entry = await start(hass)
    await feed(hass, grid=0, soc=94, solar=600, limit=300)
    assert coordinator(hass, entry).data["hard_boost"] is False


async def test_the_boost_threshold_comes_from_the_configuration(hass):
    entry = await start(hass, boost_threshold=80)
    await feed(hass, grid=0, soc=80, solar=600, limit=300)
    assert coordinator(hass, entry).data["hard_boost"] is True

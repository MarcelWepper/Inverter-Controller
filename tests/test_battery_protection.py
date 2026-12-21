"""S002: battery protection and the stepped start-up limiter."""
from .conftest import coordinator, feed, start


async def test_an_empty_battery_caps_the_limit_at_the_solar_power(hass, set_value_calls):
    entry = await start(hass)
    await feed(hass, grid=100, soc=10, solar=200, limit=300)
    data = coordinator(hass, entry).data
    assert data["target_power"] == 200
    assert data["logic_state"] == "Solar Only (Capped at 200W)"
    assert [c.data["value"] for c in set_value_calls] == [200]


async def test_an_empty_battery_without_sun_parks_the_inverter_at_the_minimum(hass, set_value_calls):
    entry = await start(hass)
    await feed(hass, grid=100, soc=5, solar=5, limit=300)
    data = coordinator(hass, entry).data
    assert data["target_power"] == 100
    assert data["logic_state"] == "Standby (Empty Battery)"
    assert [c.data["value"] for c in set_value_calls] == [100]


async def test_the_battery_share_grows_between_empty_and_resume(hass):
    entry = await start(hass)
    await feed(hass, grid=100, soc=12, solar=100, limit=400)
    data = coordinator(hass, entry).data
    assert data["logic_state"] == "Battery Protection (Capped at 420W)"
    assert data["target_power"] == 420


async def test_from_the_resume_threshold_the_battery_may_deliver_everything(hass):
    entry = await start(hass)
    await feed(hass, grid=100, soc=15, solar=0, limit=700)
    data = coordinator(hass, entry).data
    assert data["target_power"] == 750
    assert data["logic_state"] == "Importing (Increase)"


async def test_the_empty_threshold_comes_from_the_configuration(hass):
    entry = await start(hass, empty_threshold=30)
    await feed(hass, grid=100, soc=30, solar=200, limit=300)
    assert coordinator(hass, entry).data["logic_state"] == "Solar Only (Capped at 200W)"


async def test_the_stepped_limiter_caps_below_ten_percent_at_100_watts(hass):
    entry = await start(hass, startup_limiter=True)
    await feed(hass, grid=100, soc=5, solar=500, limit=150)
    data = coordinator(hass, entry).data
    assert data["target_power"] == 100
    assert data["logic_state"] == "Start-up Limiter (Capped at 100W)"


async def test_the_stepped_limiter_caps_below_fifteen_percent_at_200_watts(hass):
    entry = await start(hass, startup_limiter=True)
    await feed(hass, grid=100, soc=12, solar=500, limit=250)
    data = coordinator(hass, entry).data
    assert data["target_power"] == 200
    assert data["logic_state"] == "Start-up Limiter (Capped at 200W)"


async def test_the_stepped_limiter_caps_below_twenty_percent_at_400_watts(hass):
    entry = await start(hass, startup_limiter=True)
    await feed(hass, grid=100, soc=17, solar=500, limit=450)
    data = coordinator(hass, entry).data
    assert data["target_power"] == 400
    assert data["logic_state"] == "Start-up Limiter (Capped at 400W)"


async def test_the_stepped_limiter_lets_go_from_twenty_percent(hass):
    entry = await start(hass, startup_limiter=True)
    await feed(hass, grid=100, soc=25, solar=0, limit=450)
    data = coordinator(hass, entry).data
    assert data["target_power"] == 500
    assert data["logic_state"] == "Importing (Increase)"

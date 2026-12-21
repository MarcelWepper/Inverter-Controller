"""Fixtures for the Inverter Controller tests in Home Assistant's own harness."""
from __future__ import annotations

import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry, async_mock_service

from custom_components.inverter_controller.const import DOMAIN

pytest_plugins = "pytest_homeassistant_custom_component"

GRID, SOC, SOLAR, LIMIT = "sensor.grid", "sensor.battery", "sensor.solar", "input_number.limit"


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Load the integration from custom_components/."""
    yield


@pytest.fixture(autouse=True)
def set_value_calls(hass):
    """Record every write to the inverter limit entity."""
    return async_mock_service(hass, "input_number", "set_value")


async def start(hass, options=None, **data):
    """Set the integration up and return its entry. Options override the entry data."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        data={"grid_sensor": GRID, "soc_sensor": SOC, "solar_sensor": SOLAR, "inverter_limit_entity": LIMIT, **data},
        options=options or {},
    )
    entry.add_to_hass(hass)
    hass.states.async_set(LIMIT, "100")
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    return entry


async def feed(hass, grid, soc, solar, limit):
    """Publish a reading. The limit is set first because only the three sensors trigger a run."""
    hass.states.async_set(LIMIT, str(limit))
    hass.states.async_set(GRID, str(grid))
    hass.states.async_set(SOC, str(soc))
    hass.states.async_set(SOLAR, str(solar))
    await hass.async_block_till_done()


def coordinator(hass, entry):
    return hass.data[DOMAIN][entry.entry_id]

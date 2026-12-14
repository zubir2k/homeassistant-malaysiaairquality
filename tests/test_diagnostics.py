"""Tests for Malaysia Air Quality diagnostics."""
from __future__ import annotations

from homeassistant.components.diagnostics import REDACTED
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.malaysia_airquality.const import (
    CONF_STATION,
    DOMAIN,
    STATION_NEAREST,
)
from custom_components.malaysia_airquality.diagnostics import (
    async_get_config_entry_diagnostics,
)


async def test_diagnostics_fixed_station(
    hass: HomeAssistant, mock_config_entry: MockConfigEntry
) -> None:
    """Test diagnostics for a fixed station entry."""
    mock_config_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(mock_config_entry.entry_id)
    await hass.async_block_till_done()

    diag = await async_get_config_entry_diagnostics(hass, mock_config_entry)

    assert diag["follows_home"] is False
    assert diag["station"]["station_id"] == "CAQM001"
    assert diag["total_stations"] == 2


async def test_diagnostics_nearest_redacts_coordinates(hass: HomeAssistant) -> None:
    """Test diagnostics redacts coordinates and distance when following zone.home."""
    hass.config.latitude = 3.106
    hass.config.longitude = 101.725
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Nearest",
        data={CONF_STATION: STATION_NEAREST},
        unique_id=STATION_NEAREST,
    )
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    diag = await async_get_config_entry_diagnostics(hass, entry)

    assert diag["follows_home"] is True
    assert diag["distance_km"] == REDACTED
    assert diag["station"]["latitude"] == REDACTED
    assert diag["station"]["longitude"] == REDACTED

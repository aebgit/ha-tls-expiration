"""AEB HA TLS Certificate Expiration."""
from __future__ import annotations

import logging
from datetime import datetime

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .cert import fetch_expiry
from .const import CONF_HOST, CONF_PORT, DOMAIN, UPDATE_INTERVAL

_LOGGER = logging.getLogger(__name__)
PLATFORMS = ["sensor"]


class CertCoordinator(DataUpdateCoordinator[datetime]):
    """Holt regelmäßig das Ablaufdatum."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        super().__init__(
            hass,
            _LOGGER,
            config_entry=entry,
            name=f"{DOMAIN} {entry.data[CONF_HOST]}",
            update_interval=UPDATE_INTERVAL,
        )
        self.host = entry.data[CONF_HOST]
        self.port = entry.data[CONF_PORT]

    async def _async_update_data(self) -> datetime:
        try:
            return await self.hass.async_add_executor_job(
                fetch_expiry, self.host, self.port
            )
        except Exception as err:  # noqa: BLE001
            raise UpdateFailed(f"{self.host}:{self.port}: {err}") from err


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    coordinator = CertCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    if ok := await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        hass.data[DOMAIN].pop(entry.entry_id)
    return ok

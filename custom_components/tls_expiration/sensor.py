"""Sensor: Restlaufzeit in Tagen."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import UnitOfTime
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from . import CertCoordinator
from .const import DOMAIN


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities([TlsRemainingSensor(hass.data[DOMAIN][entry.entry_id], entry)])


class TlsRemainingSensor(CoordinatorEntity[CertCoordinator], SensorEntity):
    """Verbleibende Tage bis zum Ablauf des Zertifikats."""

    _attr_has_entity_name = True
    _attr_name = "Zertifikat Restlaufzeit"
    _attr_icon = "mdi:certificate-outline"
    _attr_device_class = SensorDeviceClass.DURATION
    _attr_native_unit_of_measurement = UnitOfTime.DAYS
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_suggested_display_precision = 0

    def __init__(self, coordinator: CertCoordinator, entry: ConfigEntry) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{entry.unique_id}_days_remaining"
        self._attr_device_info = {
            "identifiers": {(DOMAIN, entry.entry_id)},
            "name": entry.title,
            "entry_type": "service",
        }

    @property
    def native_value(self) -> int | None:
        expiry: datetime | None = self.coordinator.data
        if expiry is None:
            return None
        delta = expiry - datetime.now(timezone.utc)
        # Negativ, wenn bereits abgelaufen
        return int(delta.total_seconds() // 86400)

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        expiry = self.coordinator.data
        return {"expires_at": expiry.isoformat()} if expiry else {}

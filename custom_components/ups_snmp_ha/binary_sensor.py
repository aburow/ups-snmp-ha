# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Anthony Burow
# https://github.com/aburow/ups-snmp-ha

"""Binary sensor definitions for UPS SNMP."""

from __future__ import annotations

import logging

from homeassistant.components.binary_sensor import BinarySensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import (
    UpsSnmpBinarySensorDescription,
    binary_sensor_icon_for_key,
    DOMAIN,
    KEY_COORDINATOR,
    SNMP_BINARY_SENSOR_DESCRIPTIONS,
)
from .coordinator import UpsSnmpCoordinator
from .sensor_availability_unified import entity_enabled_default

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the UPS binary sensors."""
    coordinator: UpsSnmpCoordinator = hass.data[DOMAIN][entry.entry_id][KEY_COORDINATOR]
    binary_sensor_descriptions = [
        description
        for description in SNMP_BINARY_SENSOR_DESCRIPTIONS
        if coordinator.apc_mib_available or not description.key.startswith("apc_")
    ]
    _LOGGER.debug("Setting up %d SNMP binary sensors", len(binary_sensor_descriptions))

    async_add_entities(
        UpsSnmpBinarySensor(coordinator, description, entry.entry_id)
        for description in binary_sensor_descriptions
    )


class UpsSnmpBinarySensor(CoordinatorEntity, BinarySensorEntity):
    """Expose UPS boolean/status values as binary sensor entities."""

    has_entity_name = True

    def __init__(
        self,
        coordinator: UpsSnmpCoordinator,
        description: UpsSnmpBinarySensorDescription,
        entry_id: str,
    ) -> None:
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_unique_id = f"{DOMAIN}_{entry_id}_{description.key}"
        self._attr_icon = binary_sensor_icon_for_key(
            description.key, description.data_key
        )
        self._attr_entity_registry_enabled_default = entity_enabled_default(
            description.key
        )
        if description.key.startswith("apc_"):
            self._attr_entity_registry_enabled_default = coordinator.apc_mib_available
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry_id)},
            name=coordinator.device_name,
            manufacturer=coordinator.manufacturer or "UPS",
            model=coordinator.hw_model or "UPS",
            serial_number=coordinator.serial_number,
            sw_version=coordinator.fw_version,
            configuration_url=f"http://{coordinator.host}",
        )

    @property
    def is_on(self) -> bool | None:
        """Return the current state of the binary sensor."""
        value = self.coordinator.data.get(self.entity_description.data_key)
        if value is None:
            return None
        return bool(value)

    @property
    def icon(self) -> str:
        """Return a deterministic mdi icon for this binary sensor."""
        return binary_sensor_icon_for_key(
            self.entity_description.key,
            self.entity_description.data_key,
        )

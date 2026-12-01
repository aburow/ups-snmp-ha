# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Anthony Burow
# https://github.com/aburow/ups-snmp-ha

"""Constants for the UPS SNMP integration."""

from dataclasses import dataclass
from datetime import timedelta

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntityDescription,
)
from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntityDescription,
    SensorStateClass,
)
from .icons_unified import resolve_binary_sensor_icon, resolve_sensor_icon

DOMAIN = "ups_snmp_ha"
DEFAULT_NAME = "UPS"
DEFAULT_SNMP_COMMUNITY = "public"
DEFAULT_FAST_POLL_INTERVAL = 10
DEFAULT_SLOW_POLL_INTERVAL = 300

CONF_DEVICE_NAME = "device_name"
CONF_SNMP_COMMUNITY = "snmp_community"
CONF_FAST_POLL_INTERVAL = "fast_poll_interval"
CONF_SLOW_POLL_INTERVAL = "slow_poll_interval"

KEY_COORDINATOR = "coordinator"

SUPPORTED_PLATFORMS = ["sensor", "binary_sensor", "button"]
SERVICE_RESET_MONITORS = "reset_monitors"


@dataclass
class UpsSnmpSensorDescription(SensorEntityDescription):
    """Describe a UPS SNMP sensor."""

    data_key: str = ""


@dataclass
class UpsSnmpBinarySensorDescription(BinarySensorEntityDescription):
    """Describe a UPS SNMP binary sensor."""

    data_key: str = ""


FAST_POLL_INTERVAL = timedelta(seconds=DEFAULT_FAST_POLL_INTERVAL)
SLOW_POLL_INTERVAL = timedelta(seconds=DEFAULT_SLOW_POLL_INTERVAL)

SNMP_SENSOR_DESCRIPTIONS = [
    UpsSnmpSensorDescription(
        key="output_source",
        name="Output Source",
        data_key="output_source",
        state_class=None,
    ),
    UpsSnmpSensorDescription(
        key="apc_output_status",
        name="APC Output Status",
        data_key="apc_output_status",
        state_class=None,
    ),
    UpsSnmpSensorDescription(
        key="test_status",
        name="Test Status",
        data_key="test_status",
        state_class=None,
    ),
    UpsSnmpSensorDescription(
        key="apc_calibration_status",
        name="APC Calibration Status",
        data_key="apc_calibration_status",
        state_class=None,
    ),
    UpsSnmpSensorDescription(
        key="runtime_remaining",
        name="Runtime Remaining",
        native_unit_of_measurement="min",
        device_class=SensorDeviceClass.DURATION,
        state_class=SensorStateClass.MEASUREMENT,
        data_key="runtime_remaining",
    ),
    UpsSnmpSensorDescription(
        key="alarms_present",
        name="Alarms Present",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="alarms_present",
    ),
    UpsSnmpSensorDescription(
        key="battery_charge",
        name="Battery Charge",
        native_unit_of_measurement="%",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="battery_charge",
    ),
    UpsSnmpSensorDescription(
        key="battery_status",
        name="Battery Status",
        data_key="battery_status_text",
        state_class=None,
    ),
    UpsSnmpSensorDescription(
        key="battery_temperature",
        name="Battery Temperature",
        native_unit_of_measurement="°C",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="battery_temperature",
    ),
    UpsSnmpSensorDescription(
        key="battery_voltage",
        name="Battery Voltage",
        native_unit_of_measurement="V",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="battery_voltage",
    ),
    UpsSnmpSensorDescription(
        key="bypass_frequency",
        name="Bypass Frequency",
        native_unit_of_measurement="Hz",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="bypass_frequency",
    ),
    UpsSnmpSensorDescription(
        key="bypass_line_count",
        name="Bypass Line Count",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="bypass_line_count",
    ),
    UpsSnmpSensorDescription(
        key="input_frequency",
        name="Input Frequency",
        native_unit_of_measurement="Hz",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="input_frequency",
    ),
    UpsSnmpSensorDescription(
        key="input_line_count",
        name="Input Line Count",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="input_line_count",
    ),
    UpsSnmpSensorDescription(
        key="input_voltage",
        name="Input Voltage",
        native_unit_of_measurement="V",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="input_voltage",
    ),
    UpsSnmpSensorDescription(
        key="output_frequency",
        name="Output Frequency",
        native_unit_of_measurement="Hz",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="output_frequency",
    ),
    UpsSnmpSensorDescription(
        key="output_line_count",
        name="Output Line Count",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="output_line_count",
    ),
    UpsSnmpSensorDescription(
        key="output_load",
        name="Output Load",
        native_unit_of_measurement="%",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="output_load",
    ),
    UpsSnmpSensorDescription(
        key="seconds_on_battery",
        name="Seconds On Battery",
        native_unit_of_measurement="s",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="seconds_on_battery",
    ),
    UpsSnmpSensorDescription(
        key="apc_runtime_remaining",
        name="APC Runtime Remaining",
        native_unit_of_measurement="min",
        device_class=SensorDeviceClass.DURATION,
        state_class=SensorStateClass.MEASUREMENT,
        data_key="apc_runtime_remaining",
    ),
    UpsSnmpSensorDescription(
        key="apc_battery_charge",
        name="APC Battery Charge",
        native_unit_of_measurement="%",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="apc_battery_charge",
    ),
    UpsSnmpSensorDescription(
        key="apc_battery_status",
        name="APC Battery Status",
        data_key="apc_battery_status_text",
        state_class=None,
    ),
    UpsSnmpSensorDescription(
        key="apc_battery_temperature",
        name="APC Battery Temperature",
        native_unit_of_measurement="°C",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="apc_battery_temperature",
    ),
    UpsSnmpSensorDescription(
        key="apc_input_frequency",
        name="APC Input Frequency",
        native_unit_of_measurement="Hz",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="apc_input_frequency",
    ),
    UpsSnmpSensorDescription(
        key="apc_input_voltage",
        name="APC Input Voltage",
        native_unit_of_measurement="V",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="apc_input_voltage",
    ),
    UpsSnmpSensorDescription(
        key="apc_output_voltage",
        name="APC Output Voltage",
        native_unit_of_measurement="V",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="apc_output_voltage",
    ),
    UpsSnmpSensorDescription(
        key="apc_output_frequency",
        name="APC Output Frequency",
        native_unit_of_measurement="Hz",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="apc_output_frequency",
    ),
    UpsSnmpSensorDescription(
        key="apc_output_load",
        name="APC Output Load",
        native_unit_of_measurement="%",
        state_class=SensorStateClass.MEASUREMENT,
        data_key="apc_output_load",
    ),
]

# AP9631 Universal I/O currently exposes the documented first sensor index on
# each port. These entities are added only when a UIO sensor is detected.
UIO_SENSOR_DESCRIPTIONS = [
    UpsSnmpSensorDescription(
        key=f"uio_port_{port}_{field}",
        name=f"UIO Port {port} {label}",
        native_unit_of_measurement=unit,
        device_class=(
            SensorDeviceClass.TEMPERATURE
            if field == "temperature"
            else SensorDeviceClass.HUMIDITY
            if field == "humidity"
            else None
        ),
        state_class=SensorStateClass.MEASUREMENT if unit else None,
        data_key=f"uio_port_{port}_{field}",
    )
    for port in (1, 2)
    for field, label, unit in (
        ("name", "Sensor Name", None),
        ("location", "Sensor Location", None),
        ("temperature", "Temperature", "°C"),
        ("humidity", "Relative Humidity", "%"),
        ("alarm_status", "Alarm Status", None),
        ("communications_status", "Communications Status", None),
    )
]

SNMP_BINARY_SENSOR_DESCRIPTIONS = [
    UpsSnmpBinarySensorDescription(
        key="ac_power",
        name="AC Power",
        device_class=BinarySensorDeviceClass.POWER,
        data_key="ac_power",
    ),
    UpsSnmpBinarySensorDescription(
        key="on_battery",
        name="On Battery",
        device_class=BinarySensorDeviceClass.BATTERY,
        data_key="on_battery",
    ),
    UpsSnmpBinarySensorDescription(
        key="on_bypass",
        name="On Bypass",
        device_class=BinarySensorDeviceClass.POWER,
        data_key="on_bypass",
    ),
    UpsSnmpBinarySensorDescription(
        key="apc_ac_power",
        name="APC AC Power",
        device_class=BinarySensorDeviceClass.POWER,
        data_key="apc_ac_power",
    ),
    UpsSnmpBinarySensorDescription(
        key="apc_on_battery",
        name="APC On Battery",
        device_class=BinarySensorDeviceClass.BATTERY,
        data_key="apc_on_battery",
    ),
    UpsSnmpBinarySensorDescription(
        key="apc_on_bypass",
        name="APC On Bypass",
        device_class=BinarySensorDeviceClass.POWER,
        data_key="apc_on_bypass",
    ),
]


def sensor_icon_for_key(*keys: str | None) -> str:
    """Resolve a deterministic mdi icon from sensor key patterns."""
    lookup_value = "_".join(part.lower() for part in keys if part)
    return resolve_sensor_icon(lookup_value)


def binary_sensor_icon_for_key(*keys: str | None) -> str:
    """Resolve deterministic mdi icons for binary sensors by semantic patterns."""
    lookup_value = "_".join(part.lower() for part in keys if part)
    return resolve_binary_sensor_icon(lookup_value)

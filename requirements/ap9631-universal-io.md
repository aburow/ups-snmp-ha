# AP9631 Universal I/O sensor requirements

## Goal

Expose sensors attached to the two Universal I/O (UIO) ports on APC AP9631
network management cards. Support the environmental readings documented for
AP9335T and AP9335TH probes. Keep this capability optional so devices without
UIO probes continue to work normally.

## Scope and terminology

- The UIO MIB branch is `1.3.6.1.4.1.318.1.1.25`.
- There are two UIO ports. OID instances include a port number and a sensor
  index; the supplied examples use port 1, sensor index 1.
- The probe types in scope are AP9335T (temperature) and AP9335TH
  (temperature and relative humidity).
- AP9810 dry-contact I/O accessory support is identified as a desired hardware
  type, but its OIDs, value mapping, and entity behavior are not specified by
  the available source requirements. Do not infer those details from the
  environmental OIDs.

## Functional requirements

1. Query the AP9631 Universal I/O branch independently of the existing UPS-MIB
   and APC PowerNet branches. UIO data must not depend on which UPS protocol
   supplied the core UPS values.
2. Probe the documented sensor-name OID for index 1 on each UIO port. The
   initial implementation supports the two ports at sensor index 1; broader
   index enumeration requires confirmation of the table layout and a walk
   strategy.
3. For each discovered environmental sensor, retrieve and expose:
   - Sensor name: `{UIO}.1.2.1.3.{port}.{index}`
   - Sensor location: `{UIO}.1.2.1.4.{port}.{index}`
   - Temperature in °F: `{UIO}.1.2.1.5.{port}.{index}`
   - Temperature in °C: `{UIO}.1.2.1.6.{port}.{index}`
   - Relative humidity: `{UIO}.1.2.1.7.{port}.{index}`
   - Alarm status: `{UIO}.1.2.1.9.{port}.{index}`
   - Communications status: `{UIO}.1.2.1.10.{port}.{index}`
4. Treat the humidity value `-1` as “not provided” for AP9335T. It must not
   appear as a real relative-humidity reading. AP9335TH humidity is already
   expressed as relative humidity percent; expose it without additional
   scaling.
5. Expose temperature with explicit units. Prefer the Celsius OID as the
   canonical Home Assistant temperature value; Fahrenheit may be retained as
   auxiliary metadata or offered as a separate sensor if that matches the
   integration’s entity conventions.
6. Preserve the sensor name and location as entity attributes and use port
   identity in stable entity IDs so the two ports remain distinguishable.
7. Missing UIO OIDs, empty responses, unsupported probe types, and absent
   probes must not make the UPS config entry fail. Suppress unsupported OIDs
   using the integration’s existing missing-OID behavior where applicable.
8. Poll enabled UIO values on the configured fast polling interval. Do not
   issue UIO reads for disabled UIO entities.
9. Make UIO sensor metadata available through the repository’s unified sensor
   catalog and capability profile surfaces where appropriate, while retaining
   their documented contract and default-enabled semantics.
10. AP9810 dry-contact support requires a follow-up specification containing
    the relevant OIDs and expected contact state/alarm mappings before it can
    be implemented reliably.

## Acceptance criteria

- With an AP9335T on port 1, its name, location, Celsius temperature, alarm
  status, and communications status are represented. A humidity value of `-1`
  produces no humidity reading.
- With an AP9335TH on port 2, its temperature and relative humidity are
  represented with °C and `%` units, respectively.
- Sensor instances on both ports and multiple indices have distinct stable
  entity IDs and preserve their names/locations.
- A device with no UIO sensors, or with some UIO OIDs absent, continues
  reporting its existing UPS entities without setup or polling failure.
- UIO readings are refreshed on the configured fast polling schedule and
  follow the integration’s existing handling of disabled non-core entities.
- AP9810 behavior is not claimed as supported until its OIDs and mappings are
  specified and implemented.

## Repository review against these requirements

The implementation probes the UIO sensor-name OIDs for index 1 on both ports,
creates optional sensor entities when either responds, and polls enabled
entities on the configured fast interval. It exposes Celsius temperature and
omits the AP9335T humidity sentinel. Dynamic sensor-index enumeration and
AP9810 contact support remain outside the current implementation because the
supplied requirements do not specify their table or value mappings.

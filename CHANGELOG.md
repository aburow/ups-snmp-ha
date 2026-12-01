# Changelog

All notable changes to the UPS SNMP integration will be documented in this file.

## [1.2.2-dev3] - 2026-12-02

### Added

- Added optional AP9631 Universal I/O sensors for temperature, humidity, sensor name/location, alarm status, and communications status on both ports.
- Detects UIO sensors at index 1, creates entities only when a sensor is detected, and polls enabled UIO entities at the configured fast interval.
- Ignores the AP9335T humidity sentinel value of `-1`.

### Changed

- Added the AP9631 UIO environmental sensors to the unified sensor catalog.
- Added the UPS device configuration URL to device information.

## [1.2.2-dev2] - 2026-08-05

### Fixed

- Marked `Runtime Remaining` and `APC Runtime Remaining` as duration sensors while retaining measurement statistics. Home Assistant can now display either sensor in a selected duration unit.

## [1.2.2-dev1] - 2026-07-31

### Added

- Added `Test Status` for RFC 1628 UPS-MIB devices. It distinguishes an active UPS diagnostic test from an ordinary battery event.
- Added `APC Calibration Status` for devices with the APC PowerNet MIB. It reports pending, active, successful, refused, aborted, and invalid runtime calibrations.

## [1.2.1] - 2026-07-13

### Added

- Added APC PowerNet telemetry as parallel `APC ...` sensors and binary sensors when the device exposes the Schneider/APC PowerNet MIB, alongside the existing RFC1628 entities.
- Added a separate `APC Output Status` sensor exposing the complete APC PowerNet output-status detail without replacing RFC1628 `Output Source` values.
- Added compatibility with both legacy `pysnmp-lextudio`/PySNMP 6 and modern PySNMP 7 APIs while leaving dependency version selection to Home Assistant.

### Fixed

- Removed the Home Assistant `snmp` integration dependency introduced in `1.2.1-dev1`, avoiding SNMP package conflicts during integration setup.
- Removed the legacy `pysnmp-lextudio` compatibility import path and restored the existing modern PySNMP API used by supported Home Assistant installations.
- Treat RFC1628 `booster(6)` and `reducer(7)` as active AC operation so AVR boost/trim no longer reports AC Power as off.
- Corrected APC PowerNet output-status mappings, including SmartBoost, SmartTrim, bypass variants, and vendor-specific operating modes.

### Changed

- Kept RFC1628 and APC PowerNet entity namespaces separate so RFC1628 sensor names always report RFC1628 values and APC sensor names always report APC PowerNet values.
- Limited APC-prefixed entity creation and polling to devices where APC PowerNet MIB access is detected.
- Documented the tested hardware matrix in the README, including APC Smart-UPS units with AP9619, AP9630, and AP9631 cards plus CPS OLS3000ERT2UA with RMCARD205.
- Documented APC Smart-UPS 700 behavior differences across AP9619 and AP9631 cards, including the AP9631 case where RFC1628 output-load OIDs are absent and `APC Output Load` remains the valid load sensor.
- Combined UPS-MIB, APC model, and enterprise identity discovery into one concurrent probe batch per SNMP version to avoid sequential detection delays.

## [1.2.1-dev4] - 2026-07-08

### Changed

- Documented the tested hardware matrix in the README, including APC Smart-UPS units with AP9619, AP9630, and AP9631 cards plus CPS OLS3000ERT2UA with RMCARD205.
- Documented APC Smart-UPS 700 behavior differences across AP9619 and AP9631 cards, including the AP9631 case where RFC1628 output-load OIDs are absent and `APC Output Load` remains the valid load sensor.

## [1.2.1-dev3] - 2026-07-08

### Added

- Added APC PowerNet telemetry as parallel `APC ...` sensors and binary sensors when the device exposes the Schneider/APC PowerNet MIB, alongside the existing RFC1628 entities.

### Changed

- Kept RFC1628 and APC PowerNet entity namespaces separate so RFC1628 sensor names always report RFC1628 values and APC sensor names always report APC PowerNet values.
- Limited APC-prefixed entity creation and polling to devices where APC PowerNet MIB access is detected.

## [1.2.1-dev2] - 2026-07-08

### Fixed

- Removed the Home Assistant `snmp` integration dependency introduced in `1.2.1-dev1`, avoiding SNMP package conflicts during integration setup.
- Removed the legacy `pysnmp-lextudio` compatibility import path and restored the existing modern PySNMP API used by supported Home Assistant installations.

## [1.2.1-dev1] - 2026-07-08

### Added

- Added a separate `APC Output Status` sensor exposing the complete APC PowerNet output-status detail without replacing RFC1628 `Output Source` values.
- Added compatibility with both legacy `pysnmp-lextudio`/PySNMP 6 and modern PySNMP 7 APIs while leaving dependency version selection to Home Assistant.

### Fixed

- Treat RFC1628 `booster(6)` and `reducer(7)` as active AC operation so AVR boost/trim no longer reports AC Power as off.
- Corrected APC PowerNet output-status mappings, including SmartBoost, SmartTrim, bypass variants, and vendor-specific operating modes.

### Changed

- Declared Home Assistant's core `snmp` integration as a dependency without pinning or installing a competing SNMP package.
- Combined UPS-MIB, APC model, and enterprise identity discovery into one concurrent probe batch per SNMP version to avoid sequential detection delays.

## [1.2.0] - 2026-07-07

### Added

- Added shared, dependency-free unified icon, availability, device information, capability profile, and sensor catalog modules for cross-project interoperability.
- Added UPS-MIB and APC-MIB capability metadata with canonical OIDs, SNMP blocks, poll groups, sensor keys, aliases, units, and categories.
- Added a reset-monitors button and service for restoring core and non-core entity defaults.
- Added contract acceptance tests for standalone loading, safe fallback behavior, canonical device information, and capability-profile schemas.
- Added coordinator update-cycle and detailed poll-timing logs for runtime performance diagnosis.

### Fixed

- Normalized the root license text so GitHub Licensee and HACS identify the repository as GNU AGPLv3.
- Corrected source SPDX identifiers to `AGPL-3.0-or-later`.
- Hardened unified icon and availability resolvers against malformed input.
- Prioritized state and condition icon keys for deterministic alarm, overload, bypass, and power-state presentation.

### Changed

- Default-enabled only core entities and made non-core polling follow Entity Registry enablement while preserving required profiling and derived-state dependencies.
- Moved project-specific licensing information to the README and kept the root `LICENSE` canonical.
- Updated authoritative integration and package version metadata for the 1.2.0 release.

## [1.1.1-dev8] - 2026-04-20

- Add `custom_components/ups_snmp_ha/sensor_catalog_unified.py` as a dependency-free, import-free unified sensor catalog for downstream selection/picklists
- Keep unified contract behavior unchanged; catalog metadata remains exhaustive/selectable only and does not alter default exposure semantics
- Add profile-aligned static catalog entries for `ups_snmp_ups_mib` and `ups_snmp_apc_mib` with canonical key + alias normalization
- Align catalog file path with the integration package (`custom_components/ups_snmp_ha/`) and document intentional `ups_snmp_ups_mib` `serial_number` omission due to missing static OID mapping

## [1.1.1-dev7] - 2026-04-17

- Add info-level coordinator update-cycle boundary logs (`Starting update cycle`, `Update cycle complete`) for normal runtime visibility
- Add info-level coordinator poll timing breakdown (`total`, `lock_wait`, `snmp_locked`, `protocol_detect`, `fast_fetch`, `slow_fetch`, `derive`, `metadata`) for hotspot isolation
- Update README troubleshooting guidance for timing instrumentation

## [1.1.1-dev6] - 2026-04-13

- Add `custom_components/ups_snmp_ha/capability_profile_unified.py` with UPS Unified interop contract version `2.0.0`
- Define SNMP capability profiles for UPS-MIB and APC-MIB with canonical `oids`, `snmp_blocks`, and `poll_groups`
- Keep coordinator runtime behavior intact while sourcing fast-poll keys from capability profile metadata
- Harden `icons_unified.resolve_sensor_icon()` / `resolve_binary_sensor_icon()` against malformed inputs
- Add contract acceptance tests in `tests/test_unified_contract.py`:
  - dependency-free module import checks
  - interface no-raise behavior
  - canonical/non-empty device info output
  - profile key, block, and poll-group schema validation

## [1.1.1-dev5] - 2026-04-12

- Add `custom_components/ups_snmp_ha/device_info_unified.py` for ups-docker-ha bridge compatibility
- Export `CONTRACT_VERSION = "1.0"` and `resolve_device_info(values, source)` with canonical device metadata output
- Ensure device info resolver is dependency-free, HA-import free, deterministic, and safe-fallback (`{}`) for unsupported/malformed inputs
- Add acceptance tests for bridge contract behavior in `tests/test_device_info_unified.py`

## [1.1.1-dev4] - 2026-04-12

- Harden `sensor_availability_unified.entity_enabled_default()` to never raise and return `True` on exception, matching ups-docker-ha compatibility contract requirements
- Confirm additive contract compliance for external module loading from ups-docker-ha:
  - `icons_unified.py` exports required icon resolvers with `mdi:*` defaults
  - `sensor_availability_unified.py` exports `entity_enabled_default(local_entity_key: str) -> bool`

## [1.1.1-dev3] - 2026-04-11

- Add dependency-free unified availability template for canonical core metric membership and local key adapters
- Default-enable only core entities; non-core entities are Entity Registry opt-in by default
- Make SNMP polling protocol-aware and availability-aware:
  - poll protocol-valid core keys by default (APC and non-APC aware)
  - poll non-core keys only when their entities are enabled
  - keep required profiling and derived-state dependency keys always polled
- Keep protocol detection, device profiling, and missing-OID suppression behavior unchanged

## [1.1.1-dev2] - 2026-04-11

- Expand unified sensor icon mapping with explicit state/condition keys for `buzzer_muted`, power/failure states, overload, bypass, and output conditions
- Prioritize these state/condition keys before generic `load`/`status` matches to improve deterministic icon selection for alarm-like metrics

## [1.1.1-dev1] - 2026-04-11

- Replace in-module icon pattern tables with the shared standalone [icons_unified.py] icon resolver
- Add `custom_components/ups_snmp_ha/icons_unified.py` as the canonical cross-project icon mapping source
- Keep deterministic icon assignment in entity setup while delegating all mapping logic to unified resolver functions

## [1.1.0] - 2026-04-11

- Add deterministic `mdi:` icon resolution for sensors and binary sensors to avoid frontend fallback icon mismatches
- Add semantic icon mapping helpers keyed by entity key/data key patterns, including future dynamic key families
- Add state-aware binary sensor icons for on/off representation
- Add local `uv` + `pre-commit` lint framework with manual tasks (`make lint`, `make lint-fix`, `make lint-security`)
- Add manual security/style hooks for semgrep, sqlfluff, shellcheck, shfmt, and CodeQL
- Add project-local CodeQL runner isolation to avoid cross-repo concurrency collisions
- Refresh developer documentation for lint bootstrap and execution flow

## [1.0.3] - 2026-02-18

- Add robust handling for missing OIDs by distinguishing `noSuchObject` / `noSuchInstance` / `endOfMibView` from empty values
- Cache unsupported OIDs per device and skip them on future polls
- Add UPS-MIB output load fallback from `.1.3.6.1.2.1.33.1.4.4.1.5.1` to `.1.3.6.1.2.1.33.1.4.4.1.5.0` for devices with alternate indexing
- Add multi-OID key resolution support so metrics can probe OIDs in priority order
- Update documentation and debugging guidance for fast/slow polling behavior and RFC1628 walk troubleshooting

## [1.0.3-dev2] - 2026-02-18

- Add UPS-MIB output load fallback for devices exposing `upsOutputPercentLoad` at `.5.0` instead of `.5.1`
- Add multi-OID key resolution so a metric can try OIDs in priority order

## [1.0.3-dev1] - 2026-02-18

- Detect non-existent OIDs (`noSuchObject` / `noSuchInstance` / `endOfMibView`) separately from empty/null values
- Cache and skip unsupported OIDs on future polls for each device

## [1.0.2] - 2026-02-18

- Move `output_load` to fast polling (default 10s), matching runtime cadence

## [1.0.1] - 2026-02-18

- Add `output_load` sensor entity (`%`) for Home Assistant
- Add RFC1628 UPS-MIB output load OID support alongside existing APC enterprise support

## [1.0.0] - 2026-02-08

- Mark the integration as stable 1.0.0 with no functional changes since 0.4.7

## [0.4.7] - 2026-01-29

- Offload pysnmp queries to executor threads to avoid blocking the HA event loop
- Serialize SNMP polling per host and add exponential backoff for repeated failures
- Add clearer debug logging for polling, lock waits, and backoff

## [0.4.6] - 2026-01-29

- Remove pysnmp requirement to use Home Assistant’s bundled version

## [0.4.5] - 2026-01-29

- Show human-readable battery status for UPS-MIB and APC devices

## [0.4.4] - 2026-01-29

- Poll battery charge and input voltage on the fast interval for UPS-MIB and APC devices

## [0.4.3] - 2026-01-28

- Poll seconds on battery on the fast interval

## [0.4.2] - 2026-01-28

- Reorder sensors so fast-poll values appear first, then slow-poll values alphabetically

## [0.4.1] - 2026-01-28

- Fix handling of missing SNMP values so protocol detection can fall back cleanly

## [0.4.0] - 2026-01-28

### Added
- SNMP-only polling with RFC1628 (UPS-MIB) primary support and APC enterprise fallback
- Fast/slow polling split for runtime and AC power vs. other metrics
- SNMPv2c to SNMPv1 autodetect for older management cards

### Changed
- Integration branding updated for ups-snmp-ha

---

## [0.3.4] - 2026-01-26

### Added
- UPS SNMP branded icons for the integration
- Rack PDU SNMP OIDs and phase sensor block reads for improved coverage

### Changed
- Integration icon updated to `mdi:uninterruptible-power-supply`

### Fixed
- SNMP async API usage updated for pysnmp v3arch compatibility (PySnmp 7.1.22)
- Removed invalid manifest icon reference

## [0.1.0] - 2026-01-25

### Added
- Initial release of UPS SNMP integration
- SNMP protocol support
- Configuration UI for easy setup
- Support for multiple UPS devices
- Battery status, load, voltage, and temperature monitoring
- Power source and runtime monitoring
- Firmware and device information via SNMP

### Features
- Real-time UPS status monitoring
- Input/output voltage and current sensors
- Battery charge percentage and runtime estimation
- Device model, serial number, and firmware version (via SNMP)
- Graceful fallback when specific OIDs are unavailable

### Fixed
- Resolved SNMP dependency conflict with Home Assistant core
- Improved error handling for connection timeouts

---

For detailed information about each release, visit the [releases page](https://github.com/aburow/ups-snmp-ha/releases).

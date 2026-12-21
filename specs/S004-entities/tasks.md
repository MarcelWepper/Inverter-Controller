# Tasks S004

## Evidence

- [x] FR-01 `test_five_sensors_show_the_controller_values` in `tests/test_entities.py`
- [x] FR-02 `test_the_power_sensors_have_the_power_device_class` in `tests/test_entities.py`
- [x] FR-03 `test_two_binary_sensors_show_boost_and_guard` in `tests/test_entities.py`
- [x] FR-04 `test_every_entity_belongs_to_one_device` in `tests/test_entities.py`
- [x] FR-05 `test_the_master_switch_stops_and_resumes_the_writes` in `tests/test_entities.py`
- [ ] FR-06 Switch state after reload: confirmed by probe on 2026-12-21 (`enabled` is `True` again after `async_reload`). Needs `RestoreEntity` or an option; open.

## Files

- custom_components/inverter_controller/sensor.py
- custom_components/inverter_controller/binary_sensor.py
- custom_components/inverter_controller/switch.py
- tests/test_entities.py

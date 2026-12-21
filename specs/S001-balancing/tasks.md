# Tasks S001

## Evidence

- [x] FR-01 `test_import_above_the_threshold_raises_the_limit_by_one_step` in `tests/test_balancing.py`
- [x] FR-02 `test_export_below_the_threshold_lowers_the_limit_by_one_step` in `tests/test_balancing.py`
- [x] FR-03 `test_readings_inside_the_deadband_leave_the_limit_alone` in `tests/test_balancing.py`
- [x] FR-04 `test_thresholds_and_step_come_from_the_configuration` in `tests/test_balancing.py`
- [x] FR-05 `test_the_target_never_leaves_the_minimum_and_maximum` in `tests/test_balancing.py`
- [x] FR-06 `test_the_limit_is_written_only_when_the_target_differs`, `test_a_disabled_controller_calculates_but_does_not_write`, `test_the_inverter_limit_entity_may_be_any_number_domain` in `tests/test_balancing.py`
- [x] FR-07 `test_an_unreadable_sensor_skips_the_run`, `test_a_missing_sensor_skips_the_run` in `tests/test_balancing.py`
- [x] FR-08 `test_the_statistics_follow_the_reading`, `test_the_solar_yield_is_zero_without_sun`, `test_the_solar_average_smooths_with_alpha`, `test_the_smoothing_factor_comes_from_the_configuration` in `tests/test_balancing.py`
- [x] FR-09 `test_the_controller_waits_for_the_first_reading` in `tests/test_balancing.py`
- [ ] FR-10 A failed write: `coordinator.py` line 140 lets `ServiceNotFound` escape into the state listener. Needs a decision and a test; open.

## Files

- custom_components/inverter_controller/coordinator.py
- custom_components/inverter_controller/const.py
- tests/conftest.py
- tests/test_balancing.py

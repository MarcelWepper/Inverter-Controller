# Tasks S003

## Evidence

- [x] FR-01 `test_a_full_battery_passes_the_solar_power_through` in `tests/test_high_soc_boost.py`
- [x] FR-02 `test_a_full_battery_still_covers_the_load_when_the_sun_is_weak` in `tests/test_high_soc_boost.py`
- [x] FR-03 `test_the_passthrough_margin_comes_from_the_configuration` in `tests/test_high_soc_boost.py`
- [x] FR-04 `test_the_boost_stays_on_until_two_points_below_the_threshold` in `tests/test_high_soc_boost.py`
- [x] FR-05 `test_below_the_threshold_the_boost_does_not_start` in `tests/test_high_soc_boost.py`
- [x] FR-06 `test_the_boost_threshold_comes_from_the_configuration` in `tests/test_high_soc_boost.py`
- [ ] FR-07 `guard_active` is always `False` (`coordinator.py`, final `data.update`). Marcel decides: implement the low-sun guard (the archived `inverter_controller_dev` README describes a 100 W safety floor) or remove the entity. Open.

## Files

- custom_components/inverter_controller/coordinator.py
- tests/test_high_soc_boost.py

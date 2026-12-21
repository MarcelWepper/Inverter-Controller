# Tasks S002

## Evidence

- [x] FR-01 `test_an_empty_battery_caps_the_limit_at_the_solar_power` in `tests/test_battery_protection.py`
- [x] FR-02 `test_an_empty_battery_without_sun_parks_the_inverter_at_the_minimum` in `tests/test_battery_protection.py`
- [x] FR-03 `test_the_battery_share_grows_between_empty_and_resume` in `tests/test_battery_protection.py`
- [x] FR-04 `test_from_the_resume_threshold_the_battery_may_deliver_everything` in `tests/test_battery_protection.py`
- [x] FR-05 `test_the_empty_threshold_comes_from_the_configuration` in `tests/test_battery_protection.py`
- [x] FR-06 `test_the_stepped_limiter_caps_below_ten_percent_at_100_watts`, `test_the_stepped_limiter_caps_below_fifteen_percent_at_200_watts`, `test_the_stepped_limiter_caps_below_twenty_percent_at_400_watts`, `test_the_stepped_limiter_lets_go_from_twenty_percent` in `tests/test_battery_protection.py`

## Files

- custom_components/inverter_controller/coordinator.py
- tests/test_battery_protection.py

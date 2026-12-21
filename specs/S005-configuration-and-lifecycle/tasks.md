# Tasks S005

## Evidence

- [x] FR-01 `test_the_setup_form_asks_for_the_four_entities_and_the_tuning` in `tests/test_config_and_lifecycle.py`
- [x] FR-02 `test_submitting_the_form_creates_an_entry_with_the_defaults`, `test_the_schema_offers_its_defaults` in `tests/test_config_and_lifecycle.py`
- [x] FR-03 `test_the_form_refuses_a_missing_entity` in `tests/test_config_and_lifecycle.py`
- [x] FR-04 `test_the_options_form_starts_from_the_saved_values` in `tests/test_config_and_lifecycle.py`
- [x] FR-05 `test_saved_options_take_over_and_restart_the_controller` in `tests/test_config_and_lifecycle.py`
- [x] FR-06 `test_options_win_over_the_entry_data` in `tests/test_config_and_lifecycle.py`
- [x] FR-07 `test_the_english_texts_cover_every_form_field` in `tests/test_config_and_lifecycle.py`
- [x] FR-08 `test_unloading_stops_the_controller` in `tests/test_config_and_lifecycle.py`
- [ ] FR-09 `hass.data[DOMAIN]` keeps the entry after unload (probe 2026-12-21). Small fix in `__init__.py`; open.

## Files

- custom_components/inverter_controller/config_flow.py
- custom_components/inverter_controller/__init__.py
- custom_components/inverter_controller/translations/en.json
- tests/test_config_and_lifecycle.py

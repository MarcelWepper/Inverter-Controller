# S005 Configuration, options and lifecycle

Status: draft, written after the fact from code, README and tests (2026-12-21).

## Scope

Modules: `config_flow.py`, `__init__.py`, `translations/en.json`.

## User Scenarios & Testing

### 1. Set the controller up (Priority: P1)

Given the user adds the integration, a form asks for the four entities and the tuning values and creates one entry with the defaults filled in.

Independent test: `tests/test_config_and_lifecycle.py` (FR-01, FR-02, FR-03).

### 2. Tune it later (Priority: P1)

Given the options form, the saved values are prefilled; saving options reloads the controller with the new values.

Independent test: `tests/test_config_and_lifecycle.py` (FR-04, FR-05, FR-06).

### 3. Remove it cleanly (Priority: P2)

Given the entry is unloaded, the controller stops reacting to sensors.

Independent test: `tests/test_config_and_lifecycle.py` (FR-08).

## Edge cases

- Unloading leaves the coordinator in `hass.data` (open, FR-09).
- Only English texts exist (FR-07).

## Out of scope

Control logic (S001-S003), entities (S004).

## Requirements

- FR-01 The setup form asks for grid, battery and solar sensors, the inverter limit entity and ten tuning values.
- FR-02 A submitted form creates one entry titled `Inverter Controller` with all defaults filled in.
- FR-03 An incomplete form is refused.
- FR-04 The options form starts from the saved values.
- FR-05 Saved options reload the integration and the new controller uses them.
- FR-06 An option wins over the entry data, which wins over the default.
- FR-07 The English texts cover every form field of setup and options.
- FR-08 Unloading the entry stops the sensor listener, so no more writes happen.
- FR-09 Unloading removes the coordinator from `hass.data`. Not implemented: `async_unload_entry` does not pop it.

## Success criteria

- SC-01 The mapped tests pass and the three modules stay at 100 % coverage in CI.

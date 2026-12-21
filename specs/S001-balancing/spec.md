# S001 Balancing: step the inverter limit toward the house load

Status: draft, written after the fact from code, README and tests (2026-12-21).

## Scope

Module: `coordinator.py` (the part that reads the sensors, steps the limit and writes it), `const.py` defaults. Excludes battery protection (S002) and the high state-of-charge boost (S003).

## User Scenarios & Testing

### 1. Follow the house load (Priority: P1)

Given the grid sensor reports import above the import threshold, when a reading arrives, then the limit goes up by one step; export below the export threshold lowers it by one step. Readings inside the band change nothing.

Independent test: `tests/test_balancing.py` (FR-01, FR-02, FR-03).

### 2. Stay inside safe bounds (Priority: P1)

Given any reading, the limit written never leaves the configured minimum and maximum and is written only when it differs from the current value and the controller is enabled.

Independent test: `tests/test_balancing.py` (FR-05, FR-06).

### 3. Ignore bad readings (Priority: P1)

Given a sensor is `unavailable`, `unknown` or missing, the run is skipped and nothing is written.

Independent test: `tests/test_balancing.py` (FR-07).

## Edge cases

- A limit entity of the `number` domain is written with `number.set_value`, one of `input_number` with `input_number.set_value` (FR-06).
- Before the first reading the controller shows `Initializing` and the minimum power (FR-09).

## Out of scope

Battery limits (S002), boost (S003), entities (S004), configuration form (S005).

## Requirements

- FR-01 Grid import above `import_threshold` raises the limit by `step_size` and sets the state `Importing (Increase)`.
- FR-02 Grid export below minus `export_threshold` lowers the limit by `step_size` and sets the state `Exporting (Decrease)`.
- FR-03 A reading inside the band keeps the limit and sets the state `Balanced`.
- FR-04 `import_threshold`, `export_threshold` and `step_size` come from the options, then the entry data, then the defaults.
- FR-05 The target is never below `min_power` and never above `max_power`.
- FR-06 The limit entity is written with the `set_value` action of its own domain only when the target differs from the current value and the master switch is on. A disabled controller still calculates.
- FR-07 A reading in which a sensor or the limit entity is missing, `unavailable` or `unknown` skips the run and changes nothing.
- FR-08 Each run publishes the estimated house load (limit plus grid), the solar yield ratio (limit as percent of solar, 0 without sun) and the exponential moving average of solar power with factor `solar_ema_alpha`; the first reading starts the average.
- FR-09 The controller waits for the first reading of a grid, battery or solar sensor; until then it shows `Initializing` and a target of 100 W.
- FR-10 A failed write of the limit (action missing or entity refused) is logged and does not stop later runs.

## Success criteria

- SC-01 The mapped tests pass and `coordinator.py` stays at 100 % line coverage in CI.
- SC-02 The controller never writes a limit outside `min_power`..`max_power`.

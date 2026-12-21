# S004 Entities: statistics, binary sensors and the master switch

Status: draft, written after the fact from code, README and tests (2026-12-21).

## Scope

Modules: `sensor.py`, `binary_sensor.py`, `switch.py`.

## User Scenarios & Testing

### 1. See what the controller does (Priority: P1)

Given the controller ran, five sensors show target power, solar average, estimated house load, solar yield and the state text; two binary sensors show the boost and the guard.

Independent test: `tests/test_entities.py` (FR-01, FR-02, FR-03).

### 2. Switch the controller off (Priority: P1)

Given the master switch is turned off, the controller keeps calculating but stops writing to the inverter; turning it on resumes writing.

Independent test: `tests/test_entities.py` (FR-05).

## Edge cases

- The switch value is not stored: a reload of the integration (also after saving options) turns it on again (open, FR-06).

## Out of scope

The control logic itself (S001-S003).

## Requirements

- FR-01 Five sensors exist: target power, solar EMA, estimated house load (W, power), solar yield ratio (%), controller state (text).
- FR-02 The three power sensors have the power device class; yield and state have none.
- FR-03 Two binary sensors exist: Hard Boost and Low Sun Guard.
- FR-04 All entities belong to one device named `Inverter Controller` and have unique ids that start with the entry id.
- FR-05 The switch `Inverter Controller Enabled` stops and resumes the writes to the inverter.
- FR-06 The switch state survives a reload of the integration. Not implemented: `coordinator.enabled` resets to `True`.

## Success criteria

- SC-01 The mapped tests pass.
- SC-02 Eight entities per entry, none duplicated.

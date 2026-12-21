# S003 High state of charge: solar passthrough and hysteresis

Status: draft, written after the fact from code, README and tests (2026-12-21).

## Scope

Module: `coordinator.py` sections "hard boost" and "Apply Overrides", options `boost_threshold` and `solar_margin`. The `Hard Boost` binary sensor is covered in S004.

## User Scenarios & Testing

### 1. Export the surplus when the battery is full (Priority: P1)

Given the battery reaches the boost threshold, when the sun produces more than the house needs, then the limit follows the solar power minus the margin.

Independent test: `tests/test_high_soc_boost.py` (FR-01, FR-02, FR-03).

### 2. No flapping at the threshold (Priority: P1)

Given the boost is on, it stays on until the state of charge falls to two points below the threshold.

Independent test: `tests/test_high_soc_boost.py` (FR-04, FR-05).

## Edge cases

- While the boost is on, the battery caps of S002 are not applied (code order: boost first). Recorded, not changed.
- The binary sensor `Low Sun Guard` is created but nothing ever sets `guard_active`; it is always off (open, FR-07).

## Out of scope

Battery protection (S002), entities (S004).

## Requirements

- FR-01 At or above `boost_threshold` the boost turns on; the limit is at least solar minus `solar_margin` and the state is `Boosting (Passthrough: NW)`.
- FR-02 When that passthrough is below the load-following limit, the state is `Boosting (Covering Load)`.
- FR-03 `solar_margin` comes from the options, the entry data or the default 50.
- FR-04 The boost turns off only when the state of charge is at most `boost_threshold - 2`.
- FR-05 Below the threshold the boost does not start.
- FR-06 `boost_threshold` comes from the options, the entry data or the default 95.
- FR-07 The `guard_active` flag reports a real condition. Not implemented: the value is the constant `False`.

## Success criteria

- SC-01 The mapped tests pass.
- SC-02 The boost never switches within the two-point band.

# S002 Battery protection and the stepped start-up limiter

Status: draft, written after the fact from code, README and tests (2026-12-21).

## Scope

Module: `coordinator.py` section "Battery Protection Limits" and the `empty_threshold` and `startup_limiter` options.

## User Scenarios & Testing

### 1. Do not drain an empty battery (Priority: P1)

Given the battery is at or below the empty threshold, when the house imports power, then the limit is capped at the solar power (stateless), and with almost no sun the inverter parks at the minimum.

Independent test: `tests/test_battery_protection.py` (FR-01, FR-02).

### 2. Let the battery in gradually (Priority: P1)

Given the battery is between the empty threshold and the resume threshold (empty plus 5), the battery may add a share that grows linearly up to the maximum power.

Independent test: `tests/test_battery_protection.py` (FR-03, FR-04).

### 3. Stepped start-up (Priority: P2)

Given the stepped limiter is on, the cap is 100 W below 10 %, 200 W below 15 %, 400 W below 20 % and `max_power` from 20 %.

Independent test: `tests/test_battery_protection.py` (FR-06).

## Edge cases

- The README says 300 W below 20 %, the code says 400 W (open, see S006 FR-06).
- The stepped limiter uses fixed state-of-charge steps and ignores `empty_threshold` (FR-06).

## Out of scope

Boost above the boost threshold (S003).

## Requirements

- FR-01 With the stepped limiter off and the state of charge at or below `empty_threshold`, the limit is capped at the raw solar power; the state is `Solar Only (Capped at NW)`.
- FR-02 In that case with solar below 10 W the state is `Standby (Empty Battery)` and the target is `min_power`.
- FR-03 Between `empty_threshold` and `empty_threshold + 5` the allowed battery power is `max_power` times the progress; the cap is solar plus that share and the state is `Battery Protection (Capped at NW)`.
- FR-04 From `empty_threshold + 5` the battery may deliver the full `max_power` and the base logic applies unchanged.
- FR-05 `empty_threshold` comes from the options, the entry data or the default 10.
- FR-06 With `startup_limiter` on, the cap is 100 W below 10 %, 200 W below 15 %, 400 W below 20 %, otherwise `max_power`; the state is `Start-up Limiter (Capped at NW)`.

## Success criteria

- SC-01 The mapped tests pass.
- SC-02 An empty battery is never asked for more than the solar power (stateless mode).

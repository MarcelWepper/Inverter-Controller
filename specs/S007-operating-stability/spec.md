# S007 Operating stability: flapping, offline state and load spikes

Status: proposed, not implemented (2026-12-21). Source: read-only HA history of the last 24 h (v.1.1.0), reported by the Home Assistant session. No control logic changes until Marcel says yes (constitution III).

## Scope

Module: `coordinator.py`. Behaviour of the controller state text, the stepped start-up limiter and the reaction to grid spikes and a lost inverter.

## User Scenarios & Testing

### 1. Calm state text (Priority: P1)

Given a low battery and 120-225 W of solar, the state does not flip between `Balanced` and `Start-up Limiter (Capped at NW)` every 10-20 s, and the cap does not flip between 100 W and 200 W while the state of charge hovers around 10 %.

Evidence in the history: 52 state changes in 24 h, several per minute from 11:16 to 13:15. Code cause: the text depends on whether `desired > max_physical_limit` in this run; a state of charge near a step edge (10 %, 15 %, 20 %) moves the cap.

### 2. Honest state without the inverter (Priority: P1)

Given the solar sensor or the inverter switch is `unavailable`, the controller shows an offline state and resets the limiter step instead of keeping the last text (seen: `Start-up Limiter (Capped at 100W)` from 14:27 into the evening).

### 3. Short load spikes do not move the limit (Priority: P2)

Given a 40 s spike of about 2 kW at the grid, the limit does not step up by `step_size` every run.

## Evidence from the history (2026-12-20 and 2026-12-21, read-only CSV from the Home Assistant session)

- 52 state events: 21 `Balanced`, 18 `Start-up Limiter (Capped at 200W)`, 5 at 100 W, 5 `Importing (Increase)`, 2 `Exporting (Decrease)`, 1 `Initializing`. Median gap between changes 10 s; 31 of 49 gaps are 30 s or shorter.
- The limiter text changes between 100 W and 200 W 6 times, between 11:16 and 13:15.
- Solar daily maximum over 15 days (2026-12-07 to 2026-12-21): 129 to 240 W. `max_power` 800 W is never near.
- Solar steps between about 122 W and 221 W, in parallel with `battery_out` 131 W and 236 W. That points to stepped output of the inverter and battery, not to the controller. Not verified: the controller writes the limit; the device behaviour is outside this repository.
- Above 2 kW grid import (11:45-12:25, 14:15-14:30) `battery_out` stays at 131/236 W.
- `battery_soc` has no statistics; only the state history exists.

Raw data of 2026-12-21 11:00-14:35 (second delivery, read-only):

- The state of charge hovers between 8 % and 11 %. The limit falls to 100 W exactly after each drop to 9 % (SoC 9 at 11:41:30, limit 100 at 11:41:33; SoC 9 at 12:42:43, limit 100 at 12:42:46; SoC 9 at 13:15:51, limit 100 at 13:15:54) and climbs again in 25 W steps after each return to 10 % (11:53:33 then 11:53:35; 13:02:48 then 13:02:51). The stepped limiter edge at 10 % is the cause of the 100 W / 200 W toggling (FR-02).
- The limit changes only 22 times in 3.5 hours, always in 25 W steps from `step_size`. The limit entity itself accepts any value from 30 to 800 W in steps of 1 W, so the steps come from the controller, not from the device.
- With the limit at the 200 W cap, grid import between 12:00:26 and 12:04 swings 0 to 130 W, above `import_threshold` (25 W) and below `export_threshold` (10 W) alternately. Each run then yields `Importing`, `Balanced` or `Start-up Limiter (Capped at 200W)`: the text flaps while the limit stays put (FR-01).
- The 2 kW spike at 12:00:00 to 12:00:16 did not raise the limit because the cap held it at 200 W. Without the stepped limiter the same spike would raise it by one step per run (FR-05 stays relevant).
- The `solar_sensor` option points to the battery input sensor, not to the inverter output sensor. Values around 87-100 W at 11:00. The controller therefore balances against what the battery receives (FR-06).
- Configuration values differ from the defaults: `min_power` 75, `step_size` 25, `import_threshold` 25, `export_threshold` 10, `solar_margin` 100, `solar_ema_alpha` 0.8, `boost_threshold` 99, `empty_threshold` 10, `startup_limiter` on.
- The grid sensor delivers a value about every 10 s, the inverter output sensor about every 13 s, the battery sensors about once a minute.

## Edge cases

- The history shows the stepped limiter capping 119-228 W solar at 100/200 W for the whole active time; `max_power` 800 W is never reached. Whether the cap is wanted at this battery level is Marcel's decision (FR-04).
- Sensors that are only briefly `unavailable` (restart 21:23-21:31) must not flap the state.

## Out of scope

Hardware, the Noah battery and the plug `switch.bkw_steckdose`. The controller never switches them.

## Requirements

- FR-01 A minimum hold time (or hysteresis band) keeps the state text and the cap steady for a configurable time; proposed default to be decided.
- FR-02 The stepped limiter has hysteresis at its edges (10 %, 15 %, 20 %) so a state of charge hovering at an edge does not toggle the cap.
- FR-03 When the solar sensor or the limit entity is `unavailable`, the state is `Offline` (new text) and the limiter step is reset; the limit is not written.
- FR-04 Decision for Marcel: with solar below the cap, the stepped limiter should not cap further, or the cap stays. The behaviour is written down before any change.
- FR-06 Decided (Marcel, 2026-12-21): the `solar_sensor` option is the raw PV power, for example the PV input of the battery; the inverter output is not used because it follows the limit. The README says so.
- FR-05 Grid readings are smoothed or debounced so a spike shorter than a configured time does not cause an increase step.

## Success criteria

- SC-01 In a replay of the 52 recorded changes the number of state changes drops (target decided with Marcel).
- SC-02 Every new behaviour has a named test before the code changes.

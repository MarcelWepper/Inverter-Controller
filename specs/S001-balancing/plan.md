# Plan S001

Drive the real coordinator through Home Assistant's harness: set the three sensors and the limit entity, let the state events fire and read `coordinator.data` and the mocked `set_value` action. No change to the control logic. Evidence is the named tests; the control formulas are read from `coordinator.py` lines 54-140.

Constitution check: no change to the control logic, defaults or limits (constitution III). Tests only add evidence.

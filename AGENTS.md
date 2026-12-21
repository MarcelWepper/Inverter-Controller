# Notes for coding agents

Home Assistant custom integration "Solar Inverter Controller", domain `inverter_controller`. It watches a grid power sensor, a battery state of charge and a solar power sensor and writes a power limit to a `number` or `input_number` entity of an inverter. Owner: Marcel (@MarcelWepper). Write commits and docs in English.

## Layout

- `custom_components/inverter_controller/`: `coordinator.py` holds all control logic; `sensor.py`, `binary_sensor.py` and `switch.py` expose it; `config_flow.py` has the setup and options form.
- `tests/`: tests in Home Assistant's own harness.
- `specs/`: one spec per behaviour (`S001`–`S006`).

## Test

```bash
python3 -m venv .venv && .venv/bin/pip install pytest-homeassistant-custom-component==0.13.375 habluetooth==7.3.0
.venv/bin/python -m pytest tests -q -o asyncio_mode=auto
./scripts/spec-context --check
```

## Rules

- The controller writes to a real inverter: do not change the control logic, limits or defaults without Marcel's yes and a spec change.
- No secrets, tokens, IPs or account data in the repository.
- No commit, push, tag, release or Home Assistant action without Marcel's yes in chat.

## Spec-driven work

Every change belongs to one spec in `specs/`. Follow `docs/SPEC-KIT.md` and `.specify/memory/constitution.md`. Run `./scripts/spec-context --check` before a pull request. Use one feature branch and one draft pull request per spec; squash-merge after the checks pass and Marcel approves.

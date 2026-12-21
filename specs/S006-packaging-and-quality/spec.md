# S006 Packaging, documentation, CI and releases

Status: draft, written after the fact from code, README and tests (2026-12-21).

## Scope

Files: `manifest.json`, `hacs.json`, `README.md`, `.github/workflows/`, release tags.

## User Scenarios & Testing

### 1. Install it from HACS (Priority: P1)

Given the repository, the manifest and `hacs.json` are valid and the manifest links to this repository.

Independent test: `tests/test_packaging.py` (FR-01, FR-02, FR-03) and the hassfest and HACS workflows.

### 2. Trust the documentation (Priority: P2)

Given the README, every setup field of the form appears in it under the name the form shows.

Independent test: `tests/test_packaging.py` (FR-04).

## Edge cases

- Tags are named `v1.0.0`, `v1.0.2` and `v.1.0.1`, `v.1.1.0` (a stray dot). The latest release is `v.1.1.0` while `manifest.json` says `1.0.0` (open, FR-07).

## Out of scope

The inverter hardware and the control logic.

## Requirements

- FR-01 `manifest.json` has the domain `inverter_controller`, `config_flow: true` and a semantic version.
- FR-02 `documentation` and `issue_tracker` point to `MarcelWepper/Inverter-Controller`.
- FR-03 `hacs.json` names the integration and a minimum Home Assistant version.
- FR-04 The README names every setup field as the form does.
- FR-05 CI runs hassfest, the HACS check, the spec check and the harness tests with 100 % coverage on every pull request.
- FR-06 The README and the code agree on the stepped start-up limiter. Not true: README 300 W below 20 %, code 400 W.
- FR-07 A release tag equals the manifest version and uses one naming scheme (`vZ.X.Y`). Not true: see edge cases.

## Success criteria

- SC-01 The mapped tests pass and the four workflows are green on the pull request.

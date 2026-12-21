# Inverter Controller Constitution

## I. Spec first
Every change to the integration, its tests, its documentation or its CI belongs to a spec under `specs/`. A spec folder holds `spec.md`, `plan.md`, `tasks.md` and `state.md`. Earlier work without a spec gets one after the fact, written from code, README and tests, with gaps listed as open instead of invented.

## II. Evidence
Each requirement (`FR-NN`) is mapped in `tasks.md` to a named test or to a recorded manual or live check. A checked task means the test body was read, not that a test with a similar name exists. The full test suite runs on the frozen working tree before a release is proposed. Skips, failures and untested paths are recorded.

## III. Safety of the home
The controller writes a power limit to a real inverter. Never change its control logic, its limits or its defaults without Marcel's yes in chat and a spec that states the new behaviour. Never write to a live inverter entity, restart Home Assistant or reload the integration on Marcel's system without his yes. No secrets, tokens, IPs or account data in the repository, in specs or in evidence.

## IV. Scope and ownership
Work happens on a feature branch named after its spec. One spec per branch, one draft pull request per reviewable change. Another person's uncommitted work stays untouched. Pull first and report conflicts. Commits, pushes, tags, releases, installs and live Home Assistant actions need Marcel's yes each time. Public docs, commits and code are English.

## V. Bounded scope
This repository holds the Home Assistant integration only: balancing, battery protection, entities, configuration and packaging. The inverter, the meter and the battery are other people's devices; a spec states what it leaves out.

## Governance
Marcel approves changes to this constitution. A change to a requirement updates its spec, its task mapping and its test in the same pull request. `scripts/spec-context --check` and `scripts/spec-gate` check structure and paths. They do not replace review of behaviour.

**Version** 1.0.0 | **Ratified** 2026-12-21 (adopted from the Monsieur Cuisine HA constitution at Marcel's request: "mache auch bei inverter Controller bitte alles spec driven") | **Last amended** 2026-12-21

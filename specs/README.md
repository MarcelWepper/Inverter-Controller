# Specs

Every change belongs to one spec. Load one packet with `./scripts/spec-context S001`. Check the index with `./scripts/spec-context --check`. See [docs/SPEC-KIT.md](../docs/SPEC-KIT.md) and the [constitution](../.specify/memory/constitution.md).

Specs marked draft were written after the fact from code, README and tests. Their task lists show which requirement has a named test and which gaps stay open.

| ID | Spec | Packet | Status |
|---|---|---|---|
| S001 | Balancing: step the inverter limit toward the house load | [spec](S001-balancing/spec.md) · [state](S001-balancing/state.md) | Draft |
| S002 | Battery protection and the stepped start-up limiter | [spec](S002-battery-protection/spec.md) · [state](S002-battery-protection/state.md) | Draft |
| S003 | High state of charge: solar passthrough and hysteresis | [spec](S003-high-soc-boost/spec.md) · [state](S003-high-soc-boost/state.md) | Draft |
| S004 | Entities: statistics, binary sensors and the master switch | [spec](S004-entities/spec.md) · [state](S004-entities/state.md) | Draft |
| S005 | Configuration, options and lifecycle | [spec](S005-configuration-and-lifecycle/spec.md) · [state](S005-configuration-and-lifecycle/state.md) | Draft |
| S006 | Packaging, documentation, CI and releases | [spec](S006-packaging-and-quality/spec.md) · [state](S006-packaging-and-quality/state.md) | Draft |
| S007 | Operating stability: flapping, offline state and load spikes | [spec](S007-operating-stability/spec.md) · [state](S007-operating-stability/state.md) | Proposed |

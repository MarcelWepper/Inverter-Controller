# Spec-driven work

All changes to this integration follow its [constitution](../.specify/memory/constitution.md). A change belongs to one spec in [`specs/`](../specs/README.md). The work uses [GitHub Spec Kit](https://github.com/github/spec-kit) 1.5.1 with the Claude Code skills in `.claude/skills/speckit-*`.

| Step | Skill | Result |
|---|---|---|
| Rules, only when they change | `/speckit-constitution` | Updated constitution |
| New requirement | `/speckit-specify` | `specs/SNNN-name/spec.md` with `FR-NN` and `SC-NN` |
| Open questions | `/speckit-clarify` | Decisions recorded in `spec.md` |
| Design | `/speckit-plan` | `plan.md` with test approach |
| Split the work | `/speckit-tasks` | `tasks.md` with a file list under `## Files` |
| Consistency | `/speckit-analyze` | Conflicts resolved before code |
| Build | `/speckit-implement` | One slice with tests |
| Gaps | `/speckit-converge` | Code compared with the spec |

Spec IDs are `S001`, `S002`, … (S for solar).

## Checks

```bash
./scripts/spec-context --check          # index, FR to task coverage, named tests, constitution
./scripts/spec-context S001             # load one packet
./scripts/spec-gate S001 FILE...        # are the files planned in tasks.md?
git config core.hooksPath .githooks     # run the gate before each commit
SPEC=S001 git commit ...                # name the spec for the gate
```

Spec Kit's own scripts find a spec through its folder: `SPECIFY_FEATURE_DIRECTORY=$PWD/specs/S001-balancing .specify/scripts/bash/check-prerequisites.sh --json --require-spec --require-tasks --include-tasks`.

The gate lists files under `## Files` in `tasks.md`. It ignores specs, docs and top-level Markdown. CI runs `./scripts/spec-context --check` on every pull request. These checks verify structure and paths. They do not prove behaviour: each `FR-NN` still needs a test or a recorded check, which review reads.

## Tests

```bash
python3 -m venv .venv && .venv/bin/pip install pytest-homeassistant-custom-component==0.13.375 habluetooth==7.3.0
.venv/bin/python -m pytest tests -q -o asyncio_mode=auto
```

## Existing work

Features written before this process get a draft spec after the fact. The spec states what the code and tests show, marks a requirement as covered only after the test body was read, and lists the rest as open.

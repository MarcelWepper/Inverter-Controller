# Tasks S006

## Evidence

- [x] FR-01 `test_the_manifest_names_the_domain_of_its_folder` in `tests/test_packaging.py`
- [x] FR-02 `test_the_manifest_links_point_to_this_repository` in `tests/test_packaging.py`
- [x] FR-03 `test_the_hacs_file_names_the_integration_and_a_minimum_core` in `tests/test_packaging.py`
- [x] FR-04 `test_the_readme_lists_every_configuration_field` in `tests/test_packaging.py`
- [x] FR-05 Workflows `.github/workflows/tests.yml`, `hassfest.yaml`, `hacs.yaml`; evidence is the green run of the pull request (recorded in `state.md` after the run).
- [ ] FR-06 README 300 W versus code 400 W below 20 %. Marcel decides which is intended; then fix the README or the code with its own spec change. Open.
- [ ] FR-07 Tags and version. The latest release `v.1.1.0` does not match manifest `1.0.0`. Marcel decides the next version and tag scheme. Open.

## Files

- custom_components/inverter_controller/manifest.json
- hacs.json
- .github/workflows/tests.yml
- .github/workflows/hassfest.yaml
- .github/workflows/hacs.yaml
- tests/test_packaging.py

"""S006: manifest, HACS metadata, CI and documentation stay consistent."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "custom_components/inverter_controller/manifest.json").read_text())
REPO = "https://github.com/MarcelWepper/Inverter-Controller"


def test_the_manifest_names_the_domain_of_its_folder():
    assert MANIFEST["domain"] == "inverter_controller"
    assert MANIFEST["config_flow"] is True
    assert re.fullmatch(r"\d+\.\d+\.\d+", MANIFEST["version"])


def test_the_manifest_links_point_to_this_repository():
    assert MANIFEST["documentation"] == REPO
    assert MANIFEST["issue_tracker"] == REPO + "/issues"


def test_the_hacs_file_names_the_integration_and_a_minimum_core():
    hacs = json.loads((ROOT / "hacs.json").read_text())
    assert hacs["name"] == "Inverter Controller"
    assert re.fullmatch(r"\d{4}\.\d+\.\d+", hacs["homeassistant"])


def test_the_readme_lists_every_configuration_field():
    readme = (ROOT / "README.md").read_text()
    texts = json.loads((ROOT / "custom_components/inverter_controller/translations/en.json").read_text())
    for label in texts["config"]["step"]["user"]["data"].values():
        name = re.sub(r" \(.*?\)| - .*", "", label)
        assert name in readme, name

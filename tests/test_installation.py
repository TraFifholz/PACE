import json

import pytest

from pace.cli import main
from pace.runtime.prompts import materialize_run_resources, validate_resource_snapshot


def test_list_problems_in_empty_workspace(tmp_path, capsys):
    assert main(["problems", "--output", str(tmp_path), "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == []


@pytest.mark.parametrize("variant", ["standard", "weak"])
def test_installed_resources_create_a_complete_snapshot(tmp_path, monkeypatch, variant):
    monkeypatch.delenv("PACE_REASATLAS_SKILL_DIR", raising=False)
    snapshot = tmp_path / "resources"
    materialize_run_resources(tmp_path, resource_variant=variant, destination=snapshot)
    validate_resource_snapshot(snapshot, resource_variant=variant)
    manifest = json.loads((snapshot / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["resource_variant"] == variant

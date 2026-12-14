import json
from pathlib import Path

from scripts.validate_project import validate_repository


def test_empty_scaffold_has_no_invalid_json(tmp_path: Path):
    (tmp_path / "README.md").write_text("test", encoding="utf-8")
    assert validate_repository(tmp_path) == []


def test_valid_pbip_project_structure(tmp_path: Path):
    project = tmp_path / "Sales"
    project.mkdir()
    (project / "Sales.pbip").write_text("{}", encoding="utf-8")

    report = project / "Sales.Report"
    (report / "definition").mkdir(parents=True)
    (report / "definition.pbir").write_text("{}", encoding="utf-8")
    (report / "definition" / "report.json").write_text(
        json.dumps({"$schema": "example", "name": "Sales"}),
        encoding="utf-8",
    )

    model = project / "Sales.SemanticModel"
    (model / "definition").mkdir(parents=True)
    (model / "definition.pbism").write_text("{}", encoding="utf-8")

    assert validate_repository(tmp_path) == []


def test_missing_report_marker_is_reported(tmp_path: Path):
    project = tmp_path / "Broken"
    project.mkdir()
    (project / "Broken.pbip").write_text("{}", encoding="utf-8")

    errors = validate_repository(tmp_path)
    assert any("expected sibling report folder" in error for error in errors)

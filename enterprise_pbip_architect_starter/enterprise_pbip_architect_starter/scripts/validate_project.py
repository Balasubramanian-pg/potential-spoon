"""Lightweight structural checks for a PBIP repository.

This is a repository hygiene check, not a full Power BI semantic validation tool.
Power BI Desktop/Fabric-aware validation is still required.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPORT_MARKER = "definition.pbir"
MODEL_MARKER = "definition.pbism"


def find_files(root: Path, pattern: str) -> list[Path]:
    return [p for p in root.rglob(pattern) if ".git" not in p.parts]


def validate_json_files(root: Path) -> list[str]:
    errors: list[str] = []
    for path in find_files(root, "*.json"):
        # Ignore local Desktop state; it is machine/user-specific.
        if ".pbi" in path.parts:
            continue
        try:
            with path.open("r", encoding="utf-8") as handle:
                json.load(handle)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"Invalid JSON: {path}: {exc}")
    return errors


def validate_pbip_structure(root: Path) -> list[str]:
    errors: list[str] = []
    pbip_files = find_files(root, "*.pbip")

    for pbip in pbip_files:
        # A PBIP entry point should sit alongside its report folder.
        report_dir = pbip.with_name(pbip.stem + ".Report")
        model_dir = pbip.with_name(pbip.stem + ".SemanticModel")

        if not report_dir.is_dir():
            errors.append(f"{pbip}: expected sibling report folder {report_dir.name}")
        elif not (report_dir / REPORT_MARKER).is_file():
            errors.append(f"{report_dir}: missing {REPORT_MARKER}")

        # Thin reports can legitimately have no local semantic model.
        if model_dir.exists() and not (model_dir / MODEL_MARKER).is_file():
            errors.append(f"{model_dir}: missing {MODEL_MARKER}")

    # Also inspect model projects that may be stored separately.
    for marker in find_files(root, MODEL_MARKER):
        model_dir = marker.parent
        if not (model_dir / "definition").is_dir():
            errors.append(f"{model_dir}: missing definition/ directory")

    for marker in find_files(root, REPORT_MARKER):
        report_dir = marker.parent
        if not (report_dir / "definition").is_dir():
            errors.append(f"{report_dir}: missing definition/ directory (PBIR expected)")

    return errors


def validate_repository(root: Path) -> list[str]:
    if not root.exists() or not root.is_dir():
        return [f"Repository root does not exist or is not a directory: {root}"]

    errors = validate_json_files(root)
    errors.extend(validate_pbip_structure(root))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate basic PBIP repository structure.")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Repository root")
    args = parser.parse_args()

    errors = validate_repository(args.root.resolve())
    if errors:
        print("PBIP validation FAILED")
        for error in errors:
            print(f" - {error}")
        return 1

    print("PBIP structural validation PASSED")
    print("Note: this does not validate DAX results, visual rendering, or deployment.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Execute the locked PS-1 constructed-collapse calibration."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.ps1_constructed_collapse import (  # noqa: E402
    render_markdown,
    run_calibration_suite,
    sha256_file,
    validate_preregistration,
)

DEFAULT_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "ps1-constructed-collapse-calibration-v0.1"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run the prospectively locked 32-pair PS-1 calibration."
    )
    parser.add_argument(
        "--preregistration",
        type=Path,
        default=DEFAULT_PACKAGE / "preregistration.json",
    )
    parser.add_argument(
        "--lock",
        type=Path,
        default=DEFAULT_PACKAGE / "preregistration.lock.json",
    )
    parser.add_argument("--json-report", type=Path, required=True)
    parser.add_argument("--md-report", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    preregistration_path = args.preregistration.resolve()
    lock_path = args.lock.resolve()
    json_path = args.json_report.resolve()
    markdown_path = args.md_report.resolve()
    preregistration = json.loads(preregistration_path.read_text(encoding="utf-8"))
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    validate_preregistration(preregistration, lock, preregistration_path)
    preregistration_sha256 = sha256_file(preregistration_path)
    report = run_calibration_suite(preregistration, preregistration_sha256)

    json_path.parent.mkdir(parents=True, exist_ok=True)
    markdown_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(
        json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    markdown_path.write_text(render_markdown(report), encoding="utf-8")
    print(json_path)
    print(markdown_path)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Verify a PS-1 calibration report against its compact result reference."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Mapping


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _get_path(record: Mapping[str, Any], dotted_path: str) -> Any:
    value: Any = record
    for key in dotted_path.split("."):
        if not isinstance(value, Mapping) or key not in value:
            raise KeyError(dotted_path)
        value = value[key]
    return value


def _same(expected: Any, observed: Any, tolerance: float) -> bool:
    if isinstance(expected, float) and isinstance(observed, (int, float)):
        return math.isclose(
            expected,
            float(observed),
            rel_tol=0.0,
            abs_tol=tolerance,
        )
    return expected == observed


def validate_report(
    report: Mapping[str, Any],
    reference: Mapping[str, Any],
    observed_sha256: str,
) -> list[str]:
    errors: list[str] = []
    if observed_sha256 != reference.get("report_sha256"):
        errors.append("report_sha256_mismatch")
    tolerance = float(reference.get("float_absolute_tolerance", 0.0))
    for path, expected in reference.get("expected_values", {}).items():
        try:
            observed = _get_path(report, path)
        except KeyError:
            errors.append(f"missing:{path}")
            continue
        if not _same(expected, observed, tolerance):
            errors.append(f"mismatch:{path}")
    return errors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Verify the PS-1 calibration report.")
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--reference", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    report_path = args.report.resolve()
    reference_path = args.reference.resolve()
    report = json.loads(report_path.read_text(encoding="utf-8"))
    reference = json.loads(reference_path.read_text(encoding="utf-8"))
    errors = validate_report(report, reference, sha256_file(report_path))
    if errors:
        raise SystemExit("PS-1 calibration verification failed: " + ", ".join(errors))
    print("PS-1 calibration verification passed")


if __name__ == "__main__":
    main()

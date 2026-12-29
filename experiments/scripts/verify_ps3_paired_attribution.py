#!/usr/bin/env python3
"""Verify the locked PS-3 paired-attribution execution artifact."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _read_path(record: Mapping[str, Any], path: str) -> Any:
    value: Any = record
    for part in path.split("."):
        if not isinstance(value, Mapping) or part not in value:
            return None
        value = value[part]
    return value


def validate_report(
    report: Mapping[str, Any],
    contract: Mapping[str, Any],
    report_sha256: str,
) -> list[str]:
    """Return every locked-result mismatch."""

    mismatches: list[str] = []
    if report_sha256 != contract.get("report_sha256"):
        mismatches.append(
            "report_sha256: expected "
            f"{contract.get('report_sha256')}, observed {report_sha256}"
        )
    for path, expected in contract.get("expected_values", {}).items():
        observed = _read_path(report, path)
        if observed != expected:
            mismatches.append(
                f"{path}: expected {expected!r}, observed {observed!r}"
            )
    return mismatches


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify the PS-3 v4.4.2 paired-attribution result."
    )
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--contract", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    report = json.loads(args.report.read_text(encoding="utf-8"))
    contract = json.loads(args.contract.read_text(encoding="utf-8"))
    digest = sha256_file(args.report)
    mismatches = validate_report(report, contract, digest)
    result = {
        "status": "PASS" if not mismatches else "FAIL",
        "report": str(args.report),
        "contract": str(args.contract),
        "report_sha256": digest,
        "gate_status": report.get("analysis", {}).get("gate_status"),
        "mismatches": mismatches,
        "claim_boundary": contract.get("claim_boundary"),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    if mismatches:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

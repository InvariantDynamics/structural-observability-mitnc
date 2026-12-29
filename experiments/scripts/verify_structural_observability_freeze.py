#!/usr/bin/env python3
"""Verify a v4.4 report against the frozen primary reference contract."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


def primary_report_sha256(report: Mapping[str, Any]) -> str:
    """Hash the report after removing declared unstable chart diagnostics."""

    primary = copy.deepcopy(report)
    for row in primary.get("rows", []):
        row.pop("chart_true_rank", None)
        row.pop("mrr_chart_true_rank", None)
        mof_record = row.get("mof_record", {})
        mof_record.pop("chart_coordinates", None)
        diagnostic_fields = mof_record.get("diagnostic_fields", {})
        diagnostic_fields.pop("chart_divergence", None)
    payload = json.dumps(
        primary,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def validate_report(
    report: Mapping[str, Any],
    contract: Mapping[str, Any],
) -> list[str]:
    """Return all contract mismatches; an empty list is a pass."""

    mismatches: list[str] = []
    for field in (
        "suite",
        "base_seed",
        "config_count",
        "n_trials_per_config",
    ):
        if report.get(field) != contract.get(field):
            mismatches.append(
                f"{field}: expected {contract.get(field)!r}, "
                f"observed {report.get(field)!r}"
            )

    observed_overall = report.get("overall", {})
    for field, expected in contract.get("expected_overall", {}).items():
        observed = observed_overall.get(field)
        if observed != expected:
            mismatches.append(
                f"overall.{field}: expected {expected!r}, observed {observed!r}"
            )

    observed_digest = primary_report_sha256(report)
    expected_digest = contract.get("primary_report_sha256")
    if observed_digest != expected_digest:
        mismatches.append(
            "primary_report_sha256: expected "
            f"{expected_digest}, observed {observed_digest}"
        )
    return mismatches


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify a Structural Observability v4.4 report."
    )
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--contract", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    report = json.loads(args.report.read_text(encoding="utf-8"))
    contract = json.loads(args.contract.read_text(encoding="utf-8"))
    mismatches = validate_report(report, contract)
    result = {
        "status": "PASS" if not mismatches else "FAIL",
        "report": str(args.report),
        "contract": str(args.contract),
        "primary_report_sha256": primary_report_sha256(report),
        "mismatches": mismatches,
        "claim_boundary": contract.get("claim_boundary"),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    if mismatches:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

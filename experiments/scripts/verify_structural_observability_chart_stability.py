#!/usr/bin/env python3
"""Verify a v4.4.1 chart-stable report against its compact reference."""

from __future__ import annotations

import argparse
from collections import Counter
from collections.abc import MutableMapping, Sequence
import copy
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


def _remove_path(record: MutableMapping[str, Any], path: str) -> None:
    parts = path.split(".")
    parent: Any = record
    for part in parts[:-1]:
        if not isinstance(parent, MutableMapping) or part not in parent:
            return
        parent = parent[part]
    if isinstance(parent, MutableMapping):
        parent.pop(parts[-1], None)


def projected_report_sha256(
    report: Mapping[str, Any],
    excluded_row_paths: Sequence[str],
) -> str:
    """Hash a report after removing only contract-declared row paths."""

    projected = copy.deepcopy(report)
    for row in projected.get("rows", []):
        for path in excluded_row_paths:
            _remove_path(row, path)
    payload = json.dumps(
        projected,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _chart_observations(report: Mapping[str, Any]) -> dict[str, Any]:
    rows = report.get("rows", [])
    status_counts = Counter(
        str(row.get("chart_evaluation_status")) for row in rows
    )
    claim_bearing_rows = sum(
        bool(row.get("chart_rank_claim_bearing")) for row in rows
    )
    null_rank_rows = sum(row.get("chart_true_rank") is None for row in rows)
    nonclaiming_nonzero_score_rows = 0
    for row in rows:
        if bool(row.get("chart_rank_claim_bearing")):
            continue
        scores = (
            row.get("mof_record", {})
            .get("diagnostic_fields", {})
            .get("chart_divergence", [])
        )
        if any(float(score) != 0.0 for score in scores):
            nonclaiming_nonzero_score_rows += 1
    return {
        "status_counts": dict(sorted(status_counts.items())),
        "claim_bearing_rows": claim_bearing_rows,
        "null_rank_rows": null_rank_rows,
        "nonclaiming_nonzero_score_rows": nonclaiming_nonzero_score_rows,
    }


def validate_report(
    report: Mapping[str, Any],
    contract: Mapping[str, Any],
) -> list[str]:
    """Return all contract mismatches; an empty list is a pass."""

    mismatches: list[str] = []
    for field in (
        "suite",
        "suite_version",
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

    observed_chart = _chart_observations(report)
    for field, expected in contract.get("expected_chart", {}).items():
        observed = observed_chart.get(field)
        if observed != expected:
            mismatches.append(
                f"chart.{field}: expected {expected!r}, observed {observed!r}"
            )

    exclusions = contract.get("projection", {}).get(
        "excluded_row_paths",
        [],
    )
    observed_digest = projected_report_sha256(report, exclusions)
    expected_digest = contract.get("projected_report_sha256")
    if observed_digest != expected_digest:
        mismatches.append(
            "projected_report_sha256: expected "
            f"{expected_digest}, observed {observed_digest}"
        )
    return mismatches


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify a Structural Observability v4.4.1 report."
    )
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--contract", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    report = json.loads(args.report.read_text(encoding="utf-8"))
    contract = json.loads(args.contract.read_text(encoding="utf-8"))
    exclusions = contract.get("projection", {}).get(
        "excluded_row_paths",
        [],
    )
    mismatches = validate_report(report, contract)
    result = {
        "status": "PASS" if not mismatches else "FAIL",
        "report": str(args.report),
        "contract": str(args.contract),
        "projected_report_sha256": projected_report_sha256(
            report,
            exclusions,
        ),
        "chart": _chart_observations(report),
        "mismatches": mismatches,
        "claim_boundary": contract.get("claim_boundary"),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    if mismatches:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

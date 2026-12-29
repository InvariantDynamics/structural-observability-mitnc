#!/usr/bin/env python3
"""Verify the immutable seed-606 result without rerunning the experiment."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

REQUIRED_RAW_FILES = {
    "constructed-guidance-report.json",
    "constructed-guidance-report.md",
    "execution-state.json",
    "preaccess-validation.json",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _load_object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _matches_expected(record: Mapping[str, Any], expected: Mapping[str, Any]) -> bool:
    return all(record.get(name) == value for name, value in expected.items())


def validate_result(raw_dir: Path, reference: Mapping[str, Any]) -> list[str]:
    raw_dir = raw_dir.resolve()
    errors: list[str] = []
    observed_files = (
        {path.name for path in raw_dir.iterdir()} if raw_dir.is_dir() else set()
    )
    if observed_files != REQUIRED_RAW_FILES:
        errors.append("raw_file_set_mismatch")
    if not REQUIRED_RAW_FILES.issubset(observed_files):
        return errors

    expected_hashes = reference.get("raw_file_sha256", {})
    if set(expected_hashes) != REQUIRED_RAW_FILES:
        errors.append("reference_raw_file_set_mismatch")
    for name in REQUIRED_RAW_FILES:
        if sha256_file(raw_dir / name) != expected_hashes.get(name):
            errors.append(f"raw_file_hash_mismatch:{name}")

    state = _load_object(raw_dir / "execution-state.json")
    report = _load_object(raw_dir / "constructed-guidance-report.json")
    preaccess = _load_object(raw_dir / "preaccess-validation.json")
    if not _matches_expected(state, reference.get("expected_state", {})):
        errors.append("execution_state_mismatch")

    analysis = report.get("analysis", {})
    primary = analysis.get("primary_attribution", {})
    sham = analysis.get("sham_equivalence", {})
    divergence = analysis.get("guidance_divergence", {})
    rates = analysis.get("rates", {})
    observed_analysis = {
        "gate_status": analysis.get("gate_status"),
        "bounded_warrant": analysis.get("bounded_warrant"),
        "all_design_gates_pass": analysis.get("all_design_gates_pass"),
        "all_outcome_gates_pass": analysis.get("all_outcome_gates_pass"),
        "paired_world_unit_count": analysis.get("paired_world_unit_count"),
        "world_decision_count_per_arm": analysis.get("world_decision_count_per_arm"),
        "primary_mean": primary.get("mean"),
        "primary_ci_low": primary.get("ci_low"),
        "primary_ci_high": primary.get("ci_high"),
        "sham_mean": sham.get("mean"),
        "sham_ci_low": sham.get("ci_low"),
        "sham_ci_high": sham.get("ci_high"),
        "guidance_divergence_mean": divergence.get("mean"),
        "guidance_divergence_ci_low": divergence.get("ci_low"),
        "guidance_divergence_ci_high": divergence.get("ci_high"),
        "identical_missing_mask_rate": rates.get("identical_missing_mask_rate"),
        "ps1_full_distinction_rate": rates.get("ps1_full_distinction_rate"),
        "ps1_sham_preservation_rate": rates.get("ps1_sham_preservation_rate"),
        "ps1_restricted_collapse_rate": rates.get("ps1_restricted_collapse_rate"),
        "restricted_action_identity_rate": rates.get("restricted_action_identity_rate"),
    }
    if observed_analysis != reference.get("expected_analysis", {}):
        errors.append("analysis_result_mismatch")
    if report.get("access_audit") != reference.get("expected_access_audit", {}):
        errors.append("access_audit_mismatch")
    paired_records = analysis.get("paired_records")
    if not isinstance(paired_records, list) or len(paired_records) != 32:
        errors.append("paired_record_count_mismatch")
    else:
        expected_grid = {
            (config_id, pair_index) for config_id in range(8) for pair_index in range(4)
        }
        observed_grid = {
            (record.get("config_id"), record.get("pair_index"))
            for record in paired_records
        }
        if observed_grid != expected_grid:
            errors.append("paired_record_grid_mismatch")
        for record in paired_records:
            config_id = record.get("config_id")
            pair_index = record.get("pair_index")
            if not isinstance(config_id, int) or not isinstance(pair_index, int):
                errors.append("paired_record_seed_mismatch")
                break
            expected_seed = 606 + (config_id * 10000) + (pair_index * 17)
            if (
                record.get("seed_graph") != expected_seed
                or record.get("seed_telemetry") != expected_seed + 5
            ):
                errors.append("paired_record_seed_mismatch")
                break

    contract = preaccess.get("contract_validation", {})
    readiness = preaccess.get("readiness_validation", {})
    if (
        preaccess.get("authorization_phrase_verified") is not True
        or preaccess.get("execution_count_before_access") != 0
        or preaccess.get("seed_606_accessed_before_execution") is not False
        or contract.get("valid") is not True
        or contract.get("seed_606_accessed") is not False
        or readiness.get("valid") is not True
        or readiness.get("seed_606_accessed") is not False
    ):
        errors.append("preaccess_boundary_mismatch")
    if state.get("report_sha256") != sha256_file(
        raw_dir / "constructed-guidance-report.json"
    ):
        errors.append("state_report_binding_mismatch")
    return errors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify the preserved one-time seed-606 PS-3 result."
    )
    parser.add_argument("--raw-dir", type=Path, required=True)
    parser.add_argument("--reference", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    reference = _load_object(args.reference.resolve())
    errors = validate_result(args.raw_dir, reference)
    if errors:
        raise SystemExit(
            "PS-3 seed-606 result verification failed: " + ", ".join(errors)
        )
    print("PS-3 seed-606 result verification passed")


if __name__ == "__main__":
    main()

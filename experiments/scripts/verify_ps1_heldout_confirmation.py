#!/usr/bin/env python3
"""Verify the preserved one-time PS-1 seed-404 execution without rerunning it."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Mapping

REQUIRED_RAW_FILES = {
    "execution-state.json",
    "frozen-suite-report.json",
    "heldout-confirmation-report.json",
    "heldout-confirmation-report.md",
    "preaccess-validation.json",
}
EXPECTED_FRAMES = {
    "full": [0, 1, 2, 3, 4],
    "task_preserving_sham": [0, 1, 2],
    "task_relevant_restricted": [2, 3, 4],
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


def validate_raw_execution(raw_dir: Path, reference: Mapping[str, Any]) -> list[str]:
    raw_dir = raw_dir.resolve()
    errors: list[str] = []
    for name in REQUIRED_RAW_FILES:
        if not (raw_dir / name).is_file():
            errors.append(f"missing_raw_file:{name}")
    if errors:
        return errors

    expected_hashes = reference.get("raw_file_sha256", {})
    if set(expected_hashes) != REQUIRED_RAW_FILES:
        errors.append("reference_raw_file_set_mismatch")
    for name in REQUIRED_RAW_FILES:
        if sha256_file(raw_dir / name) != expected_hashes.get(name):
            errors.append(f"raw_file_hash_mismatch:{name}")

    report = _load_object(raw_dir / "heldout-confirmation-report.json")
    state = _load_object(raw_dir / "execution-state.json")
    preaccess = _load_object(raw_dir / "preaccess-validation.json")
    core = _load_object(raw_dir / "frozen-suite-report.json")
    tolerance = float(reference.get("float_absolute_tolerance", 0.0))
    for dotted_path, expected in reference.get("expected_values", {}).items():
        try:
            observed = _get_path(report, dotted_path)
        except KeyError:
            errors.append(f"missing_expected_value:{dotted_path}")
            continue
        if not _same(expected, observed, tolerance):
            errors.append(f"expected_value_mismatch:{dotted_path}")

    if set(report.get("withheld_warrants", [])) != set(
        reference.get("required_withheld_warrants", [])
    ):
        errors.append("withheld_warrant_set_mismatch")
    if (
        state.get("status") != "COMPLETED_CONSUMED_NO_RERUN"
        or state.get("execution_count") != 1
        or state.get("heldout_seed_accessed") is not True
        or state.get("rerun_authorized") is not False
        or state.get("result_complete") is not True
    ):
        errors.append("execution_state_mismatch")
    if state.get("frozen_suite_report_sha256") != sha256_file(
        raw_dir / "frozen-suite-report.json"
    ) or state.get("heldout_confirmation_report_sha256") != sha256_file(
        raw_dir / "heldout-confirmation-report.json"
    ):
        errors.append("execution_state_hash_binding_mismatch")
    contract_validation = preaccess.get("contract_validation", {})
    if (
        preaccess.get("authorization_phrase_verified") is not True
        or preaccess.get("execution_count_before_access") != 0
        or preaccess.get("heldout_seed_accessed_before_execution") is not False
        or contract_validation.get("valid") is not True
        or contract_validation.get("heldout_seed_accessed") is not False
    ):
        errors.append("preaccess_boundary_mismatch")

    if (
        core.get("base_seed") != 404
        or core.get("pair_count") != 32
        or core.get("future_heldout_seed") != {"base_seed": 505, "accessed": False}
    ):
        errors.append("frozen_core_identity_mismatch")
    if report.get("bindings", {}).get("frozen_suite_report_sha256") != sha256_file(
        raw_dir / "frozen-suite-report.json"
    ):
        errors.append("report_core_hash_binding_mismatch")

    analysis = core.get("analysis", {})
    if (
        analysis.get("gate_status") != "ps1_measurement_contract_supported"
        or not all(analysis.get("design_gates", {}).values())
        or not all(analysis.get("outcome_gates", {}).values())
    ):
        errors.append("frozen_core_gate_mismatch")

    rows = core.get("rows", [])
    expected_pairs = {
        (config_id, pair_index) for config_id in range(8) for pair_index in range(4)
    }
    observed_pairs: set[tuple[int, int]] = set()
    if not isinstance(rows, list) or len(rows) != 32:
        errors.append("frozen_core_row_count_mismatch")
        rows = []
    for row in rows:
        config_id = int(row.get("config_id", -1))
        pair_index = int(row.get("pair_index", -1))
        observed_pairs.add((config_id, pair_index))
        expected_graph_seed = 404 + (config_id * 10000) + (pair_index * 17)
        if (
            row.get("seed_graph") != expected_graph_seed
            or row.get("seed_telemetry") != expected_graph_seed + 5
        ):
            errors.append(f"row_seed_mismatch:{config_id}:{pair_index}")
        if (
            row.get("construction_valid") is not True
            or row.get("all_missing_masks_identical") is not True
            or not all(row.get("task_distinction", {}).values())
        ):
            errors.append(f"row_contract_mismatch:{config_id}:{pair_index}")
        frames = row.get("frames", {})
        observed_frames = {
            name: frames.get(name, {}).get("retained_metric_indices")
            for name in EXPECTED_FRAMES
        }
        if observed_frames != EXPECTED_FRAMES:
            errors.append(f"row_frame_mismatch:{config_id}:{pair_index}")
    if observed_pairs != expected_pairs:
        errors.append("frozen_core_pair_grid_mismatch")
    return errors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify the preserved PS-1 seed-404 execution."
    )
    parser.add_argument("--raw-dir", type=Path, required=True)
    parser.add_argument("--reference", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    reference = _load_object(args.reference.resolve())
    errors = validate_raw_execution(args.raw_dir, reference)
    if errors:
        raise SystemExit("PS-1 held-out verification failed: " + ", ".join(errors))
    print("PS-1 held-out verification passed")


if __name__ == "__main__":
    main()

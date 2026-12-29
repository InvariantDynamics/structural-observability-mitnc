#!/usr/bin/env python3
"""Verify the preserved seed-303 adapter rehearsal without rerunning it."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

REQUIRED_RAW_FILES = {"rehearsal-report.json", "rehearsal-rows.json"}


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


def validate_rehearsal(raw_dir: Path, reference: Mapping[str, Any]) -> list[str]:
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

    report = _load_object(raw_dir / "rehearsal-report.json")
    rows = json.loads((raw_dir / "rehearsal-rows.json").read_text(encoding="utf-8"))
    rehearsal = report.get("rehearsal", {})
    heldout = report.get("heldout_access_in_this_rehearsal", {})
    expected = reference.get("expected_report", {})
    observed = {
        "status": report.get("status"),
        "scientific_result_emitted": report.get("scientific_result_emitted"),
        "rehearsal_base_seed": rehearsal.get("base_seed"),
        "row_count": rehearsal.get("row_count"),
        "adapter_contract_passed": rehearsal.get("adapter_contract_passed"),
        "scientific_effect_computed": rehearsal.get("scientific_effect_computed"),
        "seed_505_accessed": heldout.get("seed_505"),
        "seed_606_accessed": heldout.get("seed_606"),
        "new_heldout_seed_selected": heldout.get("new_heldout_seed_selected"),
        "new_heldout_contract_locked": heldout.get("new_heldout_contract_locked"),
    }
    if observed != expected:
        errors.append("rehearsal_report_mismatch")
    if not isinstance(rows, list) or len(rows) != 32:
        errors.append("rehearsal_rows_shape_mismatch")
    if report.get("raw_rows_sha256") != sha256_file(raw_dir / "rehearsal-rows.json"):
        errors.append("report_rows_binding_mismatch")
    return errors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify the preserved seed-303 PS-3 adapter rehearsal."
    )
    parser.add_argument("--raw-dir", type=Path, required=True)
    parser.add_argument("--reference", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    reference = _load_object(args.reference.resolve())
    errors = validate_rehearsal(args.raw_dir, reference)
    if errors:
        raise SystemExit(
            "PS-3 adapter rehearsal verification failed: " + ", ".join(errors)
        )
    print("PS-3 adapter rehearsal verification passed")


if __name__ == "__main__":
    main()

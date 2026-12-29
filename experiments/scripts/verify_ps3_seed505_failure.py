#!/usr/bin/env python3
"""Verify the immutable seed-505 adapter failure without rerunning it."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

REQUIRED_RAW_FILES = {
    "execution-state.json",
    "failure-record.json",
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


def validate_failure(raw_dir: Path, reference: Mapping[str, Any]) -> list[str]:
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

    state = _load_object(raw_dir / "execution-state.json")
    failure = _load_object(raw_dir / "failure-record.json")
    preaccess = _load_object(raw_dir / "preaccess-validation.json")
    if not _matches_expected(state, reference.get("expected_state", {})):
        errors.append("execution_state_mismatch")
    if not _matches_expected(failure, reference.get("expected_failure", {})):
        errors.append("failure_record_mismatch")
    contract = preaccess.get("contract_validation", {})
    if (
        preaccess.get("authorization_phrase_verified") is not True
        or preaccess.get("execution_count_before_access") != 0
        or preaccess.get("seed_505_accessed_before_execution") is not False
        or contract.get("valid") is not True
        or contract.get("seed_505_accessed") is not False
    ):
        errors.append("preaccess_boundary_mismatch")
    for name in reference.get("prohibited_result_files", []):
        if (raw_dir / name).exists():
            errors.append(f"prohibited_result_file:{name}")
    return errors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify the preserved seed-505 adapter failure."
    )
    parser.add_argument("--raw-dir", type=Path, required=True)
    parser.add_argument("--reference", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    reference = _load_object(args.reference.resolve())
    errors = validate_failure(args.raw_dir, reference)
    if errors:
        raise SystemExit(
            "PS-3 seed-505 failure verification failed: " + ", ".join(errors)
        )
    print("PS-3 seed-505 failure verification passed")


if __name__ == "__main__":
    main()

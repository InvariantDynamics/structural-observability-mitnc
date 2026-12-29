"""Validate the completed PS-3 node-warrant and brittleness review decision."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.ps3_natural_frame_methods_node_warrant_brittleness_review import (
    assess_node_warrant_brittleness_review_decision,
    validate_node_warrant_brittleness_review_package,
)
from ps_suite.ps3_natural_frame_methods_typed_edge_review import sha256_file

DECISION_STATUS = "NODE_WARRANT_BRITTLENESS_REVIEW_ACCEPTED_INTEGRATION_NOT_YET_EXECUTED"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-node-warrant-brittleness-review-decision-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-node-warrant-brittleness-review-v0.1"
)
EXPECTED_PARENT_BINDINGS = {
    "review_contract_sha256": "76fef0613cf3483ba73e7e73761c25b445c92005fd71b782063c358cf99114e2",
    "review_lock_sha256": "1176bd7b8da950a6c27db97abf3f9df85db906b237d013ef6cc62070ef7f4117",
    "review_manifest_sha256": "b01e17a443483ad5ff2d75948c0ce958cab4abb99fd2c1c0423e5fb916977e99",
    "decision_schema_sha256": "2130e8b6f6a174f10dd75ec6da09cf5f16b57191a3168e24ba850e28aeba0dc5",
    "warrant_review_register_sha256": "8891afd1183c6e044f82a3fd94771a46c02a122aa6725d008b99173d8e772bcd",
    "brittleness_proposals_sha256": "e3693f755ec417f8c57314819c134f95f8f73a3a18b8c85e9da0e7961fe33ab7",
    "review_checklist_sha256": "4b7b6b812b76b9fa2727587163842db82c7f21a0ce92da3c00a1bb0ba3013746",
}
PARENT_FILES = {
    "review_contract_sha256": "review-contract.json",
    "review_lock_sha256": "review.lock.json",
    "review_manifest_sha256": "manifest.json",
    "decision_schema_sha256": "decision-record.schema.json",
    "warrant_review_register_sha256": "node-warrant-review-register.jsonl",
    "brittleness_proposals_sha256": "brittleness-recalculation-proposals.jsonl",
    "review_checklist_sha256": "review-checklist.md",
}
EXPECTED_DECISION_HASHES = {
    "README.md": "fedb88e63dfa7227b4f875256fb6411ab08a42dd43c7014a10457a14072e9c1c",
    "reviewer-instruction.md": "3e0fb667aa773c2519dae685e89997da61db08d6886524d129aa027c4b3125a4",
    "decision-record.json": "e1afa197c0c0b7076f436a466ebaf75047d49d8377d6bf06731d35a8407a40a7",
}
LOCK_SHA256 = "b685486a86b400c0ec0b8b37eb3d4cd7a93d068442222061176ecc38001d63ba"
REVIEW_IDS = {f"NWB-REV-{number:02d}" for number in range(1, 10)}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/ps3_natural_frame_methods_node_warrant_brittleness_review_decision.py",
    "experiments/scripts/validate_ps3_natural_frame_methods_node_warrant_brittleness_review_decision.py",
    "experiments/tests/test_ps3_natural_frame_methods_node_warrant_brittleness_review_decision.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_DECISION_HASHES},
    f"{PACKAGE_RELATIVE}/decision.lock.json",
}
PROHIBITED_PATHS = {
    "claim-warrant-status.jsonl",
    "node-warrant-status.jsonl",
    "node-brittleness-overlay.jsonl",
    "array-overlay-state.json",
    "fault-closure.json",
    "publication-package.json",
}


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _sequence(value: Any) -> list[Any]:
    return list(value) if isinstance(value, list) else []


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def _manifest_path(relative: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative)
    try:
        child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / child


def validate_node_warrant_brittleness_review_decision_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate acceptance without treating it as an applied integration."""

    errors: list[str] = []
    required = set(EXPECTED_DECISION_HASHES) | {"decision.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_package_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_NODE_WARRANT_BRITTLENESS_REVIEW_DECISION_PACKAGE", "errors": errors}

    review_package = repo_root / REVIEW_PACKAGE_RELATIVE
    parent = validate_node_warrant_brittleness_review_package(review_package, repo_root)
    _error(
        errors,
        parent.get("valid") is True
        and parent.get("pending_review_item_count") == 9
        and parent.get("proposed_claim_warrant_grant_count") == 0
        and parent.get("proposed_node_warrant_grant_count") == 0,
        "parent_review_invalid",
    )
    lock = _object(package_dir / "decision.lock.json")
    decision = _object(package_dir / "decision-record.json")
    manifest = _object(package_dir / "manifest.json")
    schema = _object(review_package / "decision-record.schema.json")
    for name, expected in EXPECTED_DECISION_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_decision_file_hash_mismatch:{name}")
    _error(errors, sha256_file(package_dir / "decision.lock.json") == LOCK_SHA256, "unexpected_decision_lock_hash")
    _error(errors, _mapping(lock.get("decision_files_sha256")) == EXPECTED_DECISION_HASHES, "lock_decision_hash_set_mismatch")
    _error(errors, _mapping(lock.get("parent_bindings")) == EXPECTED_PARENT_BINDINGS, "parent_binding_set_mismatch")
    for key, expected in EXPECTED_PARENT_BINDINGS.items():
        path = review_package / PARENT_FILES[key]
        _error(errors, path.is_file(), f"missing_parent_binding:{PARENT_FILES[key]}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{PARENT_FILES[key]}")
    decision_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(decision))
    _error(errors, not decision_errors, "decision_record_schema_invalid")
    assessment = assess_node_warrant_brittleness_review_decision(decision)
    _error(
        errors,
        assessment.get("status") == "ACCEPT_NODE_WARRANT_BRITTLENESS_REVIEW"
        and assessment.get("eligible_for_separate_integration") is True
        and assessment.get("claim_warrant_changed") is False
        and assessment.get("node_warrant_changed") is False
        and assessment.get("brittleness_recalculated") is False,
        "decision_assessment_mismatch",
    )
    items = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in _sequence(decision.get("review_items"))
    }
    _error(
        errors,
        len(items) == 9
        and set(items) == REVIEW_IDS
        and all(item.get("disposition") == "ACCEPT_PROPOSED" for item in items.values())
        and all(bool(item.get("notes")) and not item.get("change_requests") for item in items.values()),
        "accepted_review_item_set_mismatch",
    )
    _error(
        errors,
        lock.get("status") == DECISION_STATUS
        and lock.get("review_item_count") == 9
        and lock.get("accepted_item_count") == 9
        and lock.get("accepted_claim_withholding_count") == 5
        and lock.get("accepted_node_withholding_count") == 2
        and lock.get("accepted_brittleness_recalculation_count") == 2
        and lock.get("accepted_ref3_anchor") is True
        and lock.get("review_completed") is True
        and lock.get("eligible_for_separate_integration") is True
        and lock.get("claim_warrant_change_count") == 0
        and lock.get("node_warrant_change_count") == 0
        and lock.get("brittleness_recalculated") is False
        and lock.get("fault_status") == "OPEN_BLOCKING"
        and lock.get("fault_closed") is False
        and lock.get("publication_authorized") is False
        and lock.get("next_gate") == "BUILD_NODE_STATUS_AND_BRITTLENESS_INTEGRATION_OVERLAY",
        "decision_lock_boundary_mismatch",
    )
    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(errors, set(manifest_files) == EXPECTED_MANIFEST_PATHS, "manifest_file_set_mismatch")
    for relative, expected in manifest_files.items():
        path = _manifest_path(relative, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")
    for name in PROHIBITED_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")
    return {
        "valid": not errors,
        "status": DECISION_STATUS if not errors else "INVALID_NODE_WARRANT_BRITTLENESS_REVIEW_DECISION_PACKAGE",
        "errors": sorted(set(errors)),
        "accepted_item_count": sum(item.get("disposition") == "ACCEPT_PROPOSED" for item in items.values()),
        "accepted_claim_withholding_count": 5,
        "accepted_node_withholding_count": 2,
        "accepted_brittleness_recalculation_count": 2,
        "accepted_ref3_anchor": True,
        "eligible_for_separate_integration": assessment.get("eligible_for_separate_integration") is True,
        "claim_warrant_change_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "BUILD_NODE_STATUS_AND_BRITTLENESS_INTEGRATION_OVERLAY",
    }

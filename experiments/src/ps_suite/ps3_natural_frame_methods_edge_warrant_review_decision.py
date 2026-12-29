"""Validate the completed PS-3 natural-frame methods warrant-review decision."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.ps3_natural_frame_methods_edge_warrant_review import (
    assess_edge_warrant_review_decision,
    validate_edge_warrant_review_package,
)
from ps_suite.ps3_natural_frame_methods_typed_edge_review import sha256_file

DECISION_STATUS = "EDGE_WARRANT_REVIEW_ACCEPTED_WARRANT_INTEGRATION_NOT_YET_EXECUTED"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-edge-warrant-review-decision-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-edge-warrant-review-v0.1"
)
EXPECTED_PARENT_BINDINGS = {
    "review_contract_sha256": "fe8eaec745e7cd65af0f8c5dfc406a823d9cc40262cfdfd9a8bb1f92e8b0c624",
    "review_lock_sha256": "29b7a6ca066fb644d7a9570943951ae400a5f106b315ed337ade4991b833be87",
    "review_manifest_sha256": "35f9d25c4374269dc4c0a437d06082bcdf962e805da58b8a878a6947dd1a0e4a",
    "decision_schema_sha256": "215f1752097fb8ed81871ce43b99ba192b11cc116675dfbcfa4c0698961b0a76",
    "warrant_review_register_sha256": "d30b9e7bd587c1cd2c32af4fc6bccccdba9566c41efc36a828bc8725f88e1aed",
    "review_checklist_sha256": "f11e92b4f9911150febb43716d2c447066b6339dff3a7432cd7ea74a22a13fc2",
}
PARENT_FILES = {
    "review_contract_sha256": "warrant-review-contract.json",
    "review_lock_sha256": "review.lock.json",
    "review_manifest_sha256": "manifest.json",
    "decision_schema_sha256": "decision-record.schema.json",
    "warrant_review_register_sha256": "warrant-review-register.jsonl",
    "review_checklist_sha256": "review-checklist.md",
}
EXPECTED_DECISION_HASHES = {
    "README.md": "7ef81859b08365578e9ac943ea916269b9ce2d688701306de111a02d78f13ee8",
    "reviewer-instruction.md": "cb9a24212134e1787d780b7326d3e8bb75fb4b2d2a617c194b9311bccc94c71b",
    "decision-record.json": "a7f301bab523b1a0d07c69b31fd5d7086544b0599f055c01a33e0706846105d2",
}
LOCK_SHA256 = "686d55218e1546d86786a28a427b3761ce489307fe885574237d9560ac283b75"
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/ps3_natural_frame_methods_edge_warrant_review_decision.py",
    "experiments/scripts/validate_ps3_natural_frame_methods_edge_warrant_review_decision.py",
    "experiments/tests/test_ps3_natural_frame_methods_edge_warrant_review_decision.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_DECISION_HASHES},
    f"{PACKAGE_RELATIVE}/decision.lock.json",
}
REVIEW_IDS = {f"EWARRANT-REV-{number:02d}" for number in range(1, 9)}
PROHIBITED_PATHS = {
    "edge-warrants.jsonl",
    "node-source-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "brittleness-recalculation.json",
    "warrant-integration.lock.json",
    "publication-package.json",
}


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"expected JSON object line: {path}")
        records.append(value)
    return records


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


def validate_edge_warrant_review_decision_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate acceptance while proving that warrant integration has not occurred."""

    errors: list[str] = []
    required = set(EXPECTED_DECISION_HASHES) | {"decision.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_package_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_EDGE_WARRANT_REVIEW_DECISION_PACKAGE",
            "errors": errors,
        }

    review_package = repo_root / REVIEW_PACKAGE_RELATIVE
    parent_validation = validate_edge_warrant_review_package(review_package, repo_root)
    _error(
        errors,
        parent_validation.get("valid") is True
        and parent_validation.get("warrant_review_item_count") == 8
        and parent_validation.get("edge_warrant_count") == 0,
        "parent_edge_warrant_review_invalid",
    )

    lock = _object(package_dir / "decision.lock.json")
    decision = _object(package_dir / "decision-record.json")
    manifest = _object(package_dir / "manifest.json")
    schema = _object(review_package / "decision-record.schema.json")
    register = _jsonl(review_package / "warrant-review-register.jsonl")
    deferred = _jsonl(review_package / "deferred-warrant-gaps.jsonl")

    for name, expected in EXPECTED_DECISION_HASHES.items():
        _error(
            errors,
            sha256_file(package_dir / name) == expected,
            f"locked_decision_file_hash_mismatch:{name}",
        )
    _error(
        errors,
        sha256_file(package_dir / "decision.lock.json") == LOCK_SHA256,
        "unexpected_decision_lock_hash",
    )
    _error(
        errors,
        _mapping(lock.get("files_sha256")) == EXPECTED_DECISION_HASHES,
        "lock_decision_hash_set_mismatch",
    )

    parent_bindings = _mapping(lock.get("parent_bindings"))
    _error(
        errors,
        parent_bindings == EXPECTED_PARENT_BINDINGS,
        "parent_binding_set_mismatch",
    )
    for key, expected in EXPECTED_PARENT_BINDINGS.items():
        path = review_package / PARENT_FILES[key]
        _error(errors, path.is_file(), f"missing_parent_binding:{PARENT_FILES[key]}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected,
                f"parent_binding_hash_mismatch:{PARENT_FILES[key]}",
            )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    decision_schema_errors = list(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(decision)
    )
    _error(errors, not decision_schema_errors, "decision_record_schema_invalid")
    assessment = assess_edge_warrant_review_decision(decision)
    _error(
        errors,
        assessment.get("status") == "ACCEPT_EDGE_WARRANT_REVIEW"
        and assessment.get("eligible_for_separate_warrant_integration") is True
        and assessment.get("edge_warrant_granted") is False
        and assessment.get("node_warrant_changed") is False
        and assessment.get("brittleness_recalculated") is False,
        "decision_assessment_mismatch",
    )

    decisions = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in _sequence(decision.get("review_items"))
    }
    proposals = {
        str(item.get("warrant_review_id")): item
        for item in register
    }
    _error(
        errors,
        len(decisions) == 8
        and set(decisions) == REVIEW_IDS
        and set(proposals) == REVIEW_IDS,
        "review_item_identity_set_mismatch",
    )
    for review_id in sorted(REVIEW_IDS):
        proposal = proposals.get(review_id, {})
        item = decisions.get(review_id, {})
        _error(
            errors,
            proposal.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("disposition") == "ACCEPT_PROPOSED"
            and bool(item.get("notes"))
            and not item.get("change_requests"),
            f"accepted_review_item_mismatch:{review_id}",
        )

    bounded = [
        item
        for item in register
        if item.get("proposed_warrant_class") == "BOUNDED_METHOD_WARRANT"
    ]
    boundary = [
        item
        for item in register
        if item.get("proposed_warrant_class") == "BOUNDARY_RELATION_WARRANT"
    ]
    _error(errors, len(bounded) == 5, "accepted_bounded_method_count_mismatch")
    _error(
        errors,
        len(boundary) == 3
        and all(item.get("positive_support_counting") is False for item in boundary),
        "accepted_boundary_relation_count_or_polarity_mismatch",
    )
    _error(
        errors,
        len(deferred) == 2
        and all(item.get("warrant_review_eligible") is False for item in deferred),
        "deferred_ineligible_set_mismatch",
    )

    _error(
        errors,
        lock.get("status") == DECISION_STATUS
        and lock.get("review_item_count") == 8
        and lock.get("accepted_item_count") == 8
        and lock.get("accepted_bounded_method_warrant_count") == 5
        and lock.get("accepted_boundary_relation_warrant_count") == 3
        and lock.get("accepted_positive_support_count") == 5
        and lock.get("accepted_non_positive_boundary_count") == 3
        and lock.get("deferred_ineligible_count") == 2
        and lock.get("overall_disposition") == "ACCEPT_EDGE_WARRANT_REVIEW"
        and lock.get("review_completed") is True
        and lock.get("eligible_for_separate_warrant_integration") is True
        and lock.get("edge_warrant_count") == 0
        and lock.get("node_warrant_change_count") == 0
        and lock.get("brittleness_recalculated") is False
        and lock.get("claim_graph_seed_modified") is False
        and lock.get("base_array_seed_modified") is False
        and lock.get("fault_status") == "OPEN_BLOCKING"
        and lock.get("fault_closed") is False
        and lock.get("publication_authorized") is False
        and lock.get("next_gate") == "BUILD_EDGE_WARRANT_INTEGRATION_ARTIFACT",
        "decision_lock_boundary_mismatch",
    )

    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(
        errors,
        set(manifest_files) == EXPECTED_MANIFEST_PATHS,
        "manifest_file_set_mismatch",
    )
    for relative, expected in manifest_files.items():
        path = _manifest_path(relative, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected,
                f"manifest_file_hash_mismatch:{relative}",
            )
    for name in PROHIBITED_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": DECISION_STATUS
        if not errors
        else "INVALID_EDGE_WARRANT_REVIEW_DECISION_PACKAGE",
        "errors": sorted(set(errors)),
        "review_item_count": len(decisions),
        "accepted_item_count": sum(
            item.get("disposition") == "ACCEPT_PROPOSED" for item in decisions.values()
        ),
        "accepted_bounded_method_warrant_count": len(bounded),
        "accepted_boundary_relation_warrant_count": len(boundary),
        "accepted_positive_support_count": len(bounded),
        "accepted_non_positive_boundary_count": len(boundary),
        "deferred_ineligible_count": len(deferred),
        "review_completed": assessment.get("review_completed") is True,
        "eligible_for_separate_warrant_integration": assessment.get(
            "eligible_for_separate_warrant_integration"
        )
        is True,
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "BUILD_EDGE_WARRANT_INTEGRATION_ARTIFACT",
    }

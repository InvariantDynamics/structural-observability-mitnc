"""Validate the accepted PS-3 natural-frame typed-edge review decision."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.ps3_natural_frame_methods_typed_edge_review import (
    assess_typed_edge_review_decision,
    sha256_file,
)

DECISION_STATUS = "TYPED_EDGE_REVIEW_ACCEPTED_INTEGRATION_NOT_YET_EXECUTED"
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-typed-edge-review-decision-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-typed-edge-review-v0.1"
)
DECISION_LOCK_SHA256 = "876372ab5c20d61f527f8995d0db70b63e11233f815ac800fbb20117118b7543"
EXPECTED_PARENT_BINDINGS = {
    "review_contract_sha256": (
        f"{REVIEW_PACKAGE_RELATIVE}/edge-review-contract.json",
        "53db6a3ea5b97b3492b521184e7009899e7e3fb5ca4daf77eceaa67843e14141",
    ),
    "review_lock_sha256": (
        f"{REVIEW_PACKAGE_RELATIVE}/review.lock.json",
        "27585898d73b5b568b0030a744ba1da022ed44b35a5683b1956bad051101371c",
    ),
    "review_manifest_sha256": (
        f"{REVIEW_PACKAGE_RELATIVE}/manifest.json",
        "f9e1824df042c15281680839081094a706788e0e64948ceba1d730a6e970a1e3",
    ),
    "decision_schema_sha256": (
        f"{REVIEW_PACKAGE_RELATIVE}/decision-record.schema.json",
        "5a2225e3e5003bba10ae7acd4f410c4ef26cf15db10adc392d8b5f8d1b8d93b7",
    ),
    "edge_review_register_sha256": (
        f"{REVIEW_PACKAGE_RELATIVE}/edge-review-register.jsonl",
        "8931d9241e70106fcf57d6507708983b68bfe7b5521ff26ef795f353b4638b20",
    ),
    "frozen_review_checklist_sha256": (
        f"{REVIEW_PACKAGE_RELATIVE}/review-checklist.md",
        "e2406da46e867a5fa0220b42df1e9bf115c970de7e50c5bc717ed65b3024213a",
    ),
}
EXPECTED_DECISION_HASHES = {
    "README.md": "a41c067a556b302270b59e2aa822d05c601fc922e551bd691024c74541bc69c6",
    "decision-record.json": "88d69c283b349b7abc89ae0cf1f3ed9f8778b2900dc07b59e46f0afd56da847a",
    "reviewer-marked-checklist.md": "a453b452e03e3f7cdf7631122626ec215d1612f9af0aaca3bef72c33c935c182",
    "reviewer-boundary-attestation.md": "13a9ec5afbe026596b4d0c8869e5cbeb6c812495d0fd2f9e62ec1fae2128351d",
    "reviewer-completed-checklist.md": "f6d40017565db9aed06c3e9d6dd0d5480c9bb448c6016d17ec2e656361f43fef",
}
REVIEW_ITEM_IDS = {f"TEDGE-REV-{number:02d}" for number in range(1, 11)}
PROHIBITED_PATHS = {
    "typed-edges.jsonl",
    "node-source-warrants.jsonl",
    "brittleness-recalculation.json",
    "integration.lock.json",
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


def validate_typed_edge_review_decision_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate review acceptance without creating typed edges or warrants."""

    errors: list[str] = []
    required = set(EXPECTED_DECISION_HASHES) | {"decision.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_decision_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_TYPED_EDGE_REVIEW_DECISION_PACKAGE",
            "errors": errors,
        }

    lock = _object(package_dir / "decision.lock.json")
    manifest = _object(package_dir / "manifest.json")
    record = _object(package_dir / "decision-record.json")
    schema = _object(repo_root / REVIEW_PACKAGE_RELATIVE / "decision-record.schema.json")

    _error(
        errors,
        sha256_file(package_dir / "decision.lock.json") == DECISION_LOCK_SHA256,
        "unexpected_decision_lock_hash",
    )
    _error(errors, lock.get("status") == DECISION_STATUS, "decision_status_mismatch")
    _error(
        errors,
        _mapping(lock.get("files_sha256")) == EXPECTED_DECISION_HASHES,
        "decision_lock_file_set_mismatch",
    )
    for name, expected in EXPECTED_DECISION_HASHES.items():
        _error(
            errors,
            sha256_file(package_dir / name) == expected,
            f"locked_decision_file_hash_mismatch:{name}",
        )

    parent_bindings = _mapping(lock.get("parent_bindings"))
    _error(
        errors,
        set(parent_bindings) == set(EXPECTED_PARENT_BINDINGS),
        "parent_binding_set_mismatch",
    )
    for binding_name, (relative, expected) in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(
            errors,
            parent_bindings.get(binding_name) == expected,
            f"parent_binding_value_mismatch:{binding_name}",
        )
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected,
                f"parent_binding_hash_mismatch:{relative}",
            )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_parent_decision_schema")
    schema_errors = list(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(record)
    )
    _error(errors, not schema_errors, "accepted_decision_schema_invalid")
    assessment = assess_typed_edge_review_decision(record)
    _error(
        errors,
        assessment.get("status") == "ACCEPT_TYPED_EDGE_REVIEW"
        and assessment.get("eligible_for_separate_typed_edge_integration") is True
        and assessment.get("typed_edge_created") is False
        and assessment.get("external_source_warrant_granted") is False
        and assessment.get("node_warrant_changed") is False
        and assessment.get("brittleness_recalculated") is False
        and assessment.get("fault_closed") is False,
        "accepted_decision_assessment_mismatch",
    )

    items = [_mapping(item) for item in _sequence(record.get("review_items"))]
    _error(
        errors,
        len(items) == 10
        and {str(item.get("id")) for item in items} == REVIEW_ITEM_IDS
        and all(item.get("disposition") == "ACCEPT_PROPOSED" for item in items),
        "accepted_item_set_mismatch",
    )

    item_evidence = (package_dir / "reviewer-marked-checklist.md").read_text(
        encoding="utf-8"
    )
    boundary_evidence = (
        package_dir / "reviewer-boundary-attestation.md"
    ).read_text(encoding="utf-8")
    completed_evidence = (
        package_dir / "reviewer-completed-checklist.md"
    ).read_text(encoding="utf-8")
    marked_item_count = item_evidence.count("- [ x]") + item_evidence.count("- [x ]")
    marked_boundary_count = boundary_evidence.count("- [ x]") + boundary_evidence.count(
        "- [x ]"
    )
    _error(errors, marked_item_count == 10, "item_decision_evidence_mismatch")
    _error(errors, marked_boundary_count == 5, "boundary_evidence_mismatch")
    _error(
        errors,
        completed_evidence.count("- [x]") == 26,
        "completed_checklist_evidence_mismatch",
    )

    evidence = _mapping(lock.get("review_evidence"))
    _error(
        errors,
        evidence
        == {
            "item_decisions_marked": True,
            "overall_boundary_marked": True,
            "explicit_all_marked_confirmation_recorded": True,
        },
        "review_evidence_state_mismatch",
    )
    _error(
        errors,
        lock.get("review_item_count") == 10
        and lock.get("accepted_item_count") == 10
        and lock.get("accepted_bounded_method_support_count") == 5
        and lock.get("accepted_boundary_or_limitation_count") == 3
        and lock.get("accepted_deferred_no_edge_count") == 2
        and lock.get("eligible_active_edge_count") == 8
        and lock.get("overall_disposition") == "ACCEPT_TYPED_EDGE_REVIEW"
        and lock.get("review_completed") is True
        and lock.get("eligible_for_separate_typed_edge_integration") is True
        and lock.get("typed_edge_count") == 0
        and lock.get("warranted_edge_count") == 0
        and lock.get("node_warrant_changed") is False
        and lock.get("brittleness_recalculated") is False
        and lock.get("fault_status") == "OPEN_BLOCKING"
        and lock.get("fault_closed") is False
        and lock.get("publication_authorized") is False
        and lock.get("next_gate") == "BUILD_TYPED_EDGE_INTEGRATION_ARTIFACT",
        "decision_gate_state_mismatch",
    )

    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    for relative, expected in manifest_files.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected,
                f"manifest_file_hash_mismatch:{relative}",
            )
    for name in PROHIBITED_PATHS:
        _error(
            errors,
            not (package_dir / name).exists(),
            f"prohibited_integration_path_present:{name}",
        )

    return {
        "valid": not errors,
        "status": (
            DECISION_STATUS
            if not errors
            else "INVALID_TYPED_EDGE_REVIEW_DECISION_PACKAGE"
        ),
        "errors": sorted(set(errors)),
        "review_item_count": len(items),
        "accepted_item_count": sum(
            item.get("disposition") == "ACCEPT_PROPOSED" for item in items
        ),
        "eligible_active_edge_count": 8,
        "deferred_no_edge_count": 2,
        "typed_edge_count": 0,
        "warranted_edge_count": 0,
        "brittleness_recalculated": False,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "BUILD_TYPED_EDGE_INTEGRATION_ARTIFACT",
    }


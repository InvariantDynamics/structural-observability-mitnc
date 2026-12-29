"""Validate the pending PS-3 natural-frame methods edge-warrant review."""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.ps3_natural_frame_methods_typed_edge_integration import (
    validate_typed_edge_integration,
)
from ps_suite.ps3_natural_frame_methods_typed_edge_review import sha256_file

REVIEW_STATUS = "READY_FOR_HUMAN_EDGE_WARRANT_REVIEW_NOT_REVIEWED"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-edge-warrant-review-v0.1"
)
INTEGRATION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-typed-edge-integration-v0.1"
)
CONTRACT_SHA256 = "fe8eaec745e7cd65af0f8c5dfc406a823d9cc40262cfdfd9a8bb1f92e8b0c624"
LOCK_SHA256 = "29b7a6ca066fb644d7a9570943951ae400a5f106b315ed337ade4991b833be87"
EXPECTED_PARENT_BINDINGS = {
    f"{INTEGRATION_PACKAGE_RELATIVE}/manifest.json": "880f385a7d4db41437c8c5d5cfc51e4c5b528df77adb9b9d926c49d692d5fbab",
    f"{INTEGRATION_PACKAGE_RELATIVE}/integration.lock.json": "ed06bf8efca5699cb7903adde77563218ac0ec623e6f1c8e4db783f5317e4345",
    f"{INTEGRATION_PACKAGE_RELATIVE}/typed-edges.jsonl": "5e5fea6198cae4e12c7e1b036b1852f7f77e19a422808c4c35cc1ac8de532588",
    f"{INTEGRATION_PACKAGE_RELATIVE}/deferred-edge-gaps.jsonl": "0e66db146d75440c139af28a7d57ded4e06b71b05f64102fd98160b6e705ede9",
    f"{INTEGRATION_PACKAGE_RELATIVE}/claim-edge-summary.jsonl": "e1ebb25a0622a6b77658a864eaf3b6f467757737e1653ea21e45c92e7437a8bf",
    f"{INTEGRATION_PACKAGE_RELATIVE}/typed-edge.schema.json": "f14bf7f87d19a51f8b283ac301b97659df8632ab87b609539cae145655b33728",
}
EXPECTED_REVIEW_HASHES = {
    "README.md": "75463718f5d56d3ec1be551692ac400d13e704cf6ae80ecbf73ecace18eb1d25",
    "warrant-review-contract.json": CONTRACT_SHA256,
    "warrant-review-register.jsonl": "d30b9e7bd587c1cd2c32af4fc6bccccdba9566c41efc36a828bc8725f88e1aed",
    "review-brief.md": "39cd4586d4cc17e2bc7ac37a4a35e2d06ae26475f3c479f602d92eeb18ff1f2b",
    "review-checklist.md": "f11e92b4f9911150febb43716d2c447066b6339dff3a7432cd7ea74a22a13fc2",
    "decision-record.schema.json": "215f1752097fb8ed81871ce43b99ba192b11cc116675dfbcfa4c0698961b0a76",
    "decision-record.template.json": "4ede219756737d9ed6e4f39f3322922206a68cad4cfec059fdab7073480fdd9c",
    "deferred-warrant-gaps.jsonl": "48f2571e6c999bf29642397ed7083a95968acaf92f175abcd017a53872498d3d",
    "review-state.json": "e72c140a876a9946142e4bc2215e2be35b1387eca8b3ac099db257740efb7a43",
    "fault-findings.jsonl": "13ebe46dbd438a5ce53d5168c5312972b99bb70d72cfae32f7d87e167c7995d5",
    "resolution-events.jsonl": "5c31da3cc489a1a47db24700a8b716cf66dfad0c92a8c13bf30212c112d37860",
}
REVIEW_IDS = {f"EWARRANT-REV-{number:02d}" for number in range(1, 9)}
EDGE_IDS = {
    "NF-TYPED-EDGE-0002",
    "NF-TYPED-EDGE-0003",
    "NF-TYPED-EDGE-0004",
    "NF-TYPED-EDGE-0005",
    "NF-TYPED-EDGE-0006",
    "NF-TYPED-EDGE-0007",
    "NF-TYPED-EDGE-0009",
    "NF-TYPED-EDGE-0010",
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/ps3_natural_frame_methods_edge_warrant_review.py",
    "experiments/scripts/validate_ps3_natural_frame_methods_edge_warrant_review.py",
    "experiments/tests/test_ps3_natural_frame_methods_edge_warrant_review.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_REVIEW_HASHES},
    f"{PACKAGE_RELATIVE}/review.lock.json",
}
PROHIBITED_PATHS = {
    "edge-warrants.jsonl",
    "node-source-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "brittleness-recalculation.json",
    "decision-record.json",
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


def _timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def _decision_result(status: str, errors: list[str]) -> dict[str, Any]:
    return {
        "status": status,
        "errors": errors,
        "review_completed": status
        in {
            "ACCEPT_EDGE_WARRANT_REVIEW",
            "REVISE_EDGE_WARRANT_REVIEW",
            "REJECT_EDGE_WARRANT_REVIEW",
        },
        "eligible_for_separate_warrant_integration": status
        == "ACCEPT_EDGE_WARRANT_REVIEW",
        "edge_warrant_granted": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "claim_graph_seed_modified": False,
        "base_array_seed_modified": False,
        "fault_closed": False,
        "publication_authorized": False,
    }


def assess_edge_warrant_review_decision(record: Mapping[str, Any]) -> dict[str, Any]:
    """Assess a warrant review without granting a warrant or changing a node."""

    if record.get("artifact") != "ps3-natural-frame-methods-edge-warrant-review-decision-v0.1":
        return _decision_result("INVALID_REVIEW_RECORD", ["identity_mismatch"])
    if record.get("parent_contract_sha256") != CONTRACT_SHA256:
        return _decision_result("INVALID_REVIEW_RECORD", ["parent_binding_mismatch"])
    authority = _mapping(record.get("authority_boundary"))
    true_keys = {"typed_relations_integrated_by_parent"}
    if (
        set(authority)
        != {
            "typed_relations_integrated_by_parent",
            "edge_warrant_granted",
            "node_warrant_changed",
            "brittleness_recalculated",
            "claim_graph_seed_modified",
            "base_array_seed_modified",
            "scientific_result_created",
            "fault_closed",
            "publication_authorized",
        }
        or any(authority.get(key) is not True for key in true_keys)
        or any(value is not False for key, value in authority.items() if key not in true_keys)
    ):
        return _decision_result("INVALID_REVIEW_RECORD", ["review_exceeds_authority"])

    items = [_mapping(item) for item in _sequence(record.get("review_items"))]
    if len(items) != 8 or {str(item.get("id")) for item in items} != REVIEW_IDS:
        return _decision_result("INVALID_REVIEW_RECORD", ["review_item_set_mismatch"])
    dispositions = [item.get("disposition") for item in items]
    if any(value not in {"PENDING", "ACCEPT_PROPOSED", "REVISE", "REJECT"} for value in dispositions):
        return _decision_result("INVALID_REVIEW_RECORD", ["invalid_item_disposition"])

    if record.get("record_status") == "DRAFT_REVIEW_RECORD":
        reviewer = _mapping(record.get("reviewer"))
        attestation = _mapping(record.get("attestation"))
        pristine = (
            record.get("overall_disposition") == "PENDING"
            and record.get("overall_rationale") is None
            and all(value == "PENDING" for value in dispositions)
            and all(item.get("notes") is None and not item.get("change_requests") for item in items)
            and reviewer.get("reviewer_id") is None
            and reviewer.get("reviewed_at") is None
            and attestation.get("reviewer_signature") is None
            and all(value is False for key, value in attestation.items() if key != "reviewer_signature")
        )
        return _decision_result(
            "PENDING_REVIEW" if pristine else "INVALID_REVIEW_RECORD",
            [] if pristine else ["draft_record_not_pristine"],
        )

    errors: list[str] = []
    if record.get("record_status") != "REVIEW_COMPLETE" or "PENDING" in dispositions:
        errors.append("completion_status_mismatch")
    if any(item.get("disposition") == "REVISE" and not item.get("change_requests") for item in items):
        errors.append("revision_without_change_request")
    if any(item.get("disposition") == "REJECT" and not item.get("notes") for item in items):
        errors.append("rejection_without_rationale")
    expected_overall = (
        "REJECT_EDGE_WARRANT_REVIEW"
        if "REJECT" in dispositions
        else "REVISE_EDGE_WARRANT_REVIEW"
        if "REVISE" in dispositions
        else "ACCEPT_EDGE_WARRANT_REVIEW"
    )
    if record.get("overall_disposition") != expected_overall or not record.get("overall_rationale"):
        errors.append("overall_disposition_or_rationale_mismatch")
    reviewer = _mapping(record.get("reviewer"))
    attestation = _mapping(record.get("attestation"))
    if (
        not reviewer.get("reviewer_id")
        or _timestamp(reviewer.get("reviewed_at")) is None
        or not attestation.get("reviewer_signature")
        or not all(value is True for key, value in attestation.items() if key != "reviewer_signature")
    ):
        errors.append("reviewer_or_attestation_incomplete")
    return _decision_result(
        "INVALID_REVIEW_RECORD" if errors else expected_overall,
        sorted(set(errors)),
    )


def _manifest_path(relative: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative)
    try:
        child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / child


def validate_edge_warrant_review_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate the frozen pending warrant review and fail closed on grants."""

    errors: list[str] = []
    required = set(EXPECTED_REVIEW_HASHES) | {"review.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_package_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_EDGE_WARRANT_REVIEW_PACKAGE",
            "errors": errors,
        }

    contract = _object(package_dir / "warrant-review-contract.json")
    lock = _object(package_dir / "review.lock.json")
    state = _object(package_dir / "review-state.json")
    schema = _object(package_dir / "decision-record.schema.json")
    template = _object(package_dir / "decision-record.template.json")
    manifest = _object(package_dir / "manifest.json")
    register = _jsonl(package_dir / "warrant-review-register.jsonl")
    deferred = _jsonl(package_dir / "deferred-warrant-gaps.jsonl")
    findings = _jsonl(package_dir / "fault-findings.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(errors, sha256_file(package_dir / "warrant-review-contract.json") == CONTRACT_SHA256, "unexpected_contract_hash")
    _error(errors, sha256_file(package_dir / "review.lock.json") == LOCK_SHA256, "unexpected_review_lock_hash")
    _error(
        errors,
        contract.get("status") == REVIEW_STATUS
        and lock.get("status") == REVIEW_STATUS
        and state.get("status") == REVIEW_STATUS,
        "review_status_mismatch",
    )
    for name, expected in EXPECTED_REVIEW_HASHES.items():
        _error(
            errors,
            sha256_file(package_dir / name) == expected,
            f"locked_review_file_hash_mismatch:{name}",
        )
    _error(
        errors,
        _mapping(lock.get("review_files_sha256")) == EXPECTED_REVIEW_HASHES,
        "lock_review_hash_set_mismatch",
    )

    parents = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("parent_bindings"))
    }
    _error(errors, parents == EXPECTED_PARENT_BINDINGS, "parent_binding_set_mismatch")
    for relative, expected in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected,
                f"parent_binding_hash_mismatch:{relative}",
            )

    integration_validation = validate_typed_edge_integration(
        repo_root / INTEGRATION_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        integration_validation.get("valid") is True
        and integration_validation.get("typed_edge_count") == 8
        and integration_validation.get("external_source_warrant_count") == 0,
        "typed_edge_integration_invalid",
    )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    decision_errors = list(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(template)
    )
    _error(errors, not decision_errors, "decision_template_schema_invalid")
    _error(
        errors,
        assess_edge_warrant_review_decision(template).get("status") == "PENDING_REVIEW",
        "decision_template_not_pending",
    )

    parent_edges = {
        str(item.get("edge_id")): item
        for item in _jsonl(repo_root / INTEGRATION_PACKAGE_RELATIVE / "typed-edges.jsonl")
    }
    review_items = {str(item.get("warrant_review_id")): item for item in register}
    _error(
        errors,
        len(register) == 8
        and set(review_items) == REVIEW_IDS
        and {str(item.get("edge_id")) for item in register} == EDGE_IDS,
        "warrant_review_identity_set_mismatch",
    )
    for item in register:
        review_id = str(item.get("warrant_review_id"))
        edge = parent_edges.get(str(item.get("edge_id")), {})
        expected_warrant_class = (
            "BOUNDED_METHOD_WARRANT"
            if edge.get("edge_class") == "BOUNDED_METHOD_SUPPORT"
            else "BOUNDARY_RELATION_WARRANT"
        )
        expected_positive = expected_warrant_class == "BOUNDED_METHOD_WARRANT"
        _error(errors, bool(edge), f"missing_typed_edge_binding:{review_id}")
        _error(
            errors,
            item.get("claim_id") == edge.get("claim_id")
            and item.get("node_ids") == edge.get("node_ids")
            and item.get("source_candidate_id") == edge.get("source_candidate_id")
            and item.get("source_appraisal_id") == edge.get("source_appraisal_id")
            and item.get("edge_class") == edge.get("edge_class")
            and item.get("edge_type") == edge.get("edge_type")
            and item.get("edge_polarity") == edge.get("edge_polarity")
            and item.get("explicit_non_support") == edge.get("explicit_non_support")
            and item.get("transfer_or_limitation") == edge.get("transfer_or_limitation"),
            f"typed_edge_relation_binding_mismatch:{review_id}",
        )
        _error(
            errors,
            item.get("proposed_warrant_class") == expected_warrant_class
            and item.get("positive_support_counting") is expected_positive
            and item.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("review_status") == "PENDING"
            and item.get("edge_warrant_granted") is False
            and item.get("node_warrant_changed") is False
            and item.get("brittleness_recalculated") is False,
            f"warrant_review_authority_mismatch:{review_id}",
        )

    class_counts = {
        warrant_class: sum(item.get("proposed_warrant_class") == warrant_class for item in register)
        for warrant_class in ("BOUNDED_METHOD_WARRANT", "BOUNDARY_RELATION_WARRANT")
    }
    _error(
        errors,
        class_counts
        == {"BOUNDED_METHOD_WARRANT": 5, "BOUNDARY_RELATION_WARRANT": 3},
        "warrant_class_count_mismatch",
    )
    _error(
        errors,
        _mapping(contract.get("proposed_outcome_counts")) == class_counts,
        "contract_warrant_count_mismatch",
    )
    boundary_items = [
        item
        for item in register
        if item.get("proposed_warrant_class") == "BOUNDARY_RELATION_WARRANT"
    ]
    _error(
        errors,
        len(boundary_items) == 3
        and all(item.get("positive_support_counting") is False for item in boundary_items),
        "boundary_warrant_positive_support_mismatch",
    )

    parent_deferred = {
        str(item.get("deferred_id")): item
        for item in _jsonl(repo_root / INTEGRATION_PACKAGE_RELATIVE / "deferred-edge-gaps.jsonl")
    }
    _error(errors, len(deferred) == 2, "deferred_warrant_count_mismatch")
    for item in deferred:
        deferred_id = str(item.get("deferred_id"))
        parent = parent_deferred.get(deferred_id, {})
        _error(
            errors,
            item.get("claim_id") == parent.get("claim_id")
            and item.get("source_candidate_id") == parent.get("source_candidate_id")
            and item.get("incomplete_item_id") == parent.get("incomplete_item_id")
            and item.get("status") == "DEFERRED_NO_EDGE"
            and item.get("warrant_review_eligible") is False
            and item.get("edge_warrant_granted") is False
            and item.get("node_warrant_changed") is False,
            f"deferred_warrant_binding_mismatch:{deferred_id}",
        )

    authority = _mapping(contract.get("authority_boundary"))
    _error(
        errors,
        authority.get("typed_relations_integrated_by_parent") is True
        and all(
            value is False
            for key, value in authority.items()
            if key != "typed_relations_integrated_by_parent"
        ),
        "contract_authority_boundary_mismatch",
    )
    _error(
        errors,
        state.get("warrant_review_item_count") == 8
        and state.get("pending_warrant_review_item_count") == 8
        and state.get("recommended_accept_proposed_count") == 8
        and state.get("proposed_bounded_method_warrant_count") == 5
        and state.get("proposed_boundary_relation_warrant_count") == 3
        and state.get("proposed_positive_support_count") == 5
        and state.get("proposed_non_positive_boundary_count") == 3
        and state.get("deferred_ineligible_count") == 2
        and state.get("edge_warrant_count") == 0
        and state.get("node_warrant_change_count") == 0
        and state.get("overall_disposition") == "PENDING"
        and state.get("human_edge_warrant_review_completed") is False
        and state.get("brittleness_recalculated") is False
        and state.get("claim_graph_seed_modified") is False
        and state.get("base_array_seed_modified") is False
        and state.get("fault_status") == "OPEN_BLOCKING"
        and state.get("fault_closed") is False
        and state.get("next_gate") == "HUMAN_EDGE_WARRANT_REVIEW_DECISION",
        "review_state_mismatch",
    )
    _error(
        errors,
        lock.get("warrant_review_item_count") == 8
        and lock.get("pending_warrant_review_item_count") == 8
        and lock.get("edge_warrant_count") == 0
        and lock.get("node_warrant_change_count") == 0
        and lock.get("brittleness_recalculated") is False
        and lock.get("fault_status") == "OPEN_BLOCKING"
        and lock.get("next_gate") == "HUMAN_EDGE_WARRANT_REVIEW_DECISION",
        "review_lock_boundary_mismatch",
    )
    _error(
        errors,
        len(findings) == 1
        and findings[0].get("status") == "OPEN_BLOCKING"
        and findings[0].get("closed") is False
        and findings[0].get("warrant_effect") == "NONE",
        "fault_state_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("review_completed") is False
        and events[0].get("edge_warrant_granted") is False
        and events[0].get("node_warrant_changed") is False
        and events[0].get("brittleness_recalculated") is False
        and events[0].get("fault_status_after") == "OPEN_BLOCKING",
        "resolution_event_mismatch",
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
        "status": REVIEW_STATUS if not errors else "INVALID_EDGE_WARRANT_REVIEW_PACKAGE",
        "errors": sorted(set(errors)),
        "warrant_review_item_count": len(register),
        "pending_warrant_review_item_count": sum(
            item.get("review_status") == "PENDING" for item in register
        ),
        "proposed_bounded_method_warrant_count": class_counts[
            "BOUNDED_METHOD_WARRANT"
        ],
        "proposed_boundary_relation_warrant_count": class_counts[
            "BOUNDARY_RELATION_WARRANT"
        ],
        "deferred_ineligible_count": len(deferred),
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "HUMAN_EDGE_WARRANT_REVIEW_DECISION",
    }


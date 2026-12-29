"""Validate the accepted REF-5 / REF-8 edge-warrant review decision."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_ref58_edge_warrant_review import (
    assess_ref58_edge_warrant_review_decision,
    validate_ref58_edge_warrant_review_package,
)
from ps_suite.critical_band_ref58_typed_edge_proposals import sha256_file


DECISION_STATUS = "REF58_EDGE_WARRANT_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_REF58_EDGE_WARRANT_INTEGRATION_ARTIFACT"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-decision-ref-5-ref-8-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-ref-5-ref-8-v0.1"
)
EXPECTED_PARENT_BINDINGS = {
    "review_contract_sha256": "45220820ea26d3a82a6468355b4e8a41de54c8caadb254dade4d63b7f414258c",
    "review_lock_sha256": "98b66a896703ee00097472a7bb80cc90aacb11103b739614fd73482aa8c7eb34",
    "review_manifest_sha256": "4ec440ef7307f9f69e01bc4a0b537f29b5cd8f24e509b4fb7265e2d0812ac472",
    "decision_schema_sha256": "498bc325a48ad86f7fd9c7c6dee2a5e376da1cbdee6087fc80aa3862d031c18f",
    "decision_template_sha256": "963baa45cdddd6877b8104b8dd76514a6e09f69883cd2cd0bc916c5e1a79a1e2",
    "warrant_review_register_sha256": "f0b9041022158d8e39109c3d02be93aff810574a48b71121ea6cc66f891825d0",
    "review_checklist_sha256": "df340c8081cea82948670f5c1e0276922a61d3ef3f8464c35ae2d16283e25787",
    "deferred_warrant_gaps_sha256": "60f9f3c79eee4e5552ee925d632e0d40bf7e0b699acac8c76bb9712aa653c7d1",
    "review_state_sha256": "f08a0f121c6fd994e9263e7ba7dd1a822212ca74ef4003bd72f4057f5b294de9",
    "fault_routing_readback_sha256": "687f1751d71183c9c343fcdb987fbeb81c03637ece316dbde677f7a6210efc28",
}
PARENT_FILES = {
    "review_contract_sha256": "warrant-review-contract.json",
    "review_lock_sha256": "review.lock.json",
    "review_manifest_sha256": "manifest.json",
    "decision_schema_sha256": "decision-record.schema.json",
    "decision_template_sha256": "decision-record.template.json",
    "warrant_review_register_sha256": "warrant-review-register.jsonl",
    "review_checklist_sha256": "review-checklist.md",
    "deferred_warrant_gaps_sha256": "deferred-warrant-gaps.jsonl",
    "review_state_sha256": "review-state.json",
    "fault_routing_readback_sha256": "fault-routing-readback.jsonl",
}
EXPECTED_DECISION_HASHES = {
    "README.md": "e0ac333f3aab857ef6640fbbc792ba8cc13bc85412a0948980b868f3ce770a6f",
    "reviewer-instruction.md": "cd72a9c892ca5c88906b78ab1df0a4102eccd1231287a31a20bbad1e29aa8d7b",
    "decision-record.json": "5ac98fb395dae55ad4c7e9769aa3b6132ec3c076b2790b5d41bc92d9304c50cc",
}
LOCK_SHA256 = "3b49152656788c65d233d46b029600c03eac1df5ccd0029699ff50017bb9a5a9"
REVIEW_IDS = {f"REF58-EWARRANT-REV-{number:02d}" for number in range(1, 10)}
EXPECTED_CLASS_COUNTS = {
    "BOUNDED_CONCEPTUAL_WARRANT": 1,
    "BOUNDED_ARCHITECTURE_WARRANT": 1,
    "BOUNDED_METHOD_WARRANT": 5,
    "BOUNDARY_RELATION_WARRANT": 2,
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/critical_band_ref58_edge_warrant_review_decision.py",
    "experiments/scripts/validate_critical_band_ref58_edge_warrant_review_decision.py",
    "experiments/tests/test_critical_band_ref58_edge_warrant_review_decision.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_DECISION_HASHES},
    f"{PACKAGE_RELATIVE}/decision.lock.json",
}
PROHIBITED_PATHS = {
    "external-source-warrants.jsonl",
    "edge-warrants.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "brittleness-recalculation.json",
    "fault-status-changes.jsonl",
    "claim-graph-mutation.json",
    "array-seed-mutation.json",
    "monograph-patch.md",
    "warrant-integration.lock.json",
    "publication-package.json",
}


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"expected object line: {path}")
            rows.append(value)
    return rows


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _sequence(value: Any) -> list[Any]:
    return list(value) if isinstance(value, list) else []


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_ref58_edge_warrant_review_decision_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate acceptance while proving that no warrant was integrated."""

    errors: list[str] = []
    required = set(EXPECTED_DECISION_HASHES) | {"decision.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_REF58_EDGE_WARRANT_REVIEW_DECISION", "errors": errors}

    review_package = repo_root / REVIEW_PACKAGE_RELATIVE
    parent_result = validate_ref58_edge_warrant_review_package(review_package, repo_root)
    _error(
        errors,
        parent_result.get("valid") is True
        and parent_result.get("warrant_review_item_count") == 9
        and parent_result.get("edge_warrant_count") == 0,
        "parent_edge_warrant_review_invalid",
    )

    lock = _object(package_dir / "decision.lock.json")
    decision = _object(package_dir / "decision-record.json")
    manifest = _object(package_dir / "manifest.json")
    schema = _object(review_package / "decision-record.schema.json")
    register = _jsonl(review_package / "warrant-review-register.jsonl")
    deferred = _jsonl(review_package / "deferred-warrant-gaps.jsonl")

    for name, expected in EXPECTED_DECISION_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_decision_file_hash_mismatch:{name}")
    _error(errors, sha256_file(package_dir / "decision.lock.json") == LOCK_SHA256, "unexpected_decision_lock_hash")
    _error(errors, _mapping(lock.get("files_sha256")) == EXPECTED_DECISION_HASHES, "lock_decision_hash_roster_mismatch")

    parent_bindings = _mapping(lock.get("parent_bindings"))
    _error(errors, parent_bindings == EXPECTED_PARENT_BINDINGS, "parent_binding_roster_mismatch")
    for key, expected in EXPECTED_PARENT_BINDINGS.items():
        path = review_package / PARENT_FILES[key]
        _error(errors, path.is_file(), f"missing_parent_binding:{PARENT_FILES[key]}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{PARENT_FILES[key]}")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    schema_errors = list(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(decision)
    )
    _error(errors, not schema_errors, "decision_record_schema_invalid")
    assessment = assess_ref58_edge_warrant_review_decision(decision)
    _error(
        errors,
        assessment.get("status") == "ACCEPT_REF58_EDGE_WARRANT_REVIEW"
        and assessment.get("review_completed") is True
        and assessment.get("eligible_for_separate_warrant_integration") is True
        and assessment.get("external_source_warrant_granted") is False
        and assessment.get("edge_warrant_granted") is False
        and assessment.get("node_warrant_changed") is False
        and assessment.get("brittleness_recalculated") is False
        and assessment.get("fault_statuses_changed") is False
        and assessment.get("faults_closed") is False,
        "decision_assessment_mismatch",
    )

    decisions = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in _sequence(decision.get("review_items"))
    }
    proposals = {str(item.get("warrant_review_id")): item for item in register}
    _error(
        errors,
        len(decisions) == 9 and set(decisions) == REVIEW_IDS and set(proposals) == REVIEW_IDS,
        "review_item_identity_roster_mismatch",
    )
    for review_id in sorted(REVIEW_IDS):
        proposal = _mapping(proposals.get(review_id))
        item = _mapping(decisions.get(review_id))
        _error(
            errors,
            proposal.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("disposition") == "ACCEPT_PROPOSED"
            and bool(item.get("notes"))
            and not item.get("change_requests"),
            f"accepted_review_item_mismatch:{review_id}",
        )

    class_counts = {
        warrant_class: sum(item.get("proposed_warrant_class") == warrant_class for item in register)
        for warrant_class in EXPECTED_CLASS_COUNTS
    }
    _error(errors, class_counts == EXPECTED_CLASS_COUNTS, "accepted_warrant_class_count_mismatch")
    boundary = [item for item in register if item.get("proposed_warrant_class") == "BOUNDARY_RELATION_WARRANT"]
    _error(
        errors,
        len(boundary) == 2 and all(item.get("positive_support_counting") is False for item in boundary),
        "accepted_boundary_relation_count_or_polarity_mismatch",
    )
    item_two = _mapping(proposals.get("REF58-EWARRANT-REV-02"))
    _error(
        errors,
        item_two.get("proposal_revision_id") == "REF58-EDGE-PROP-0002-R1"
        and item_two.get("proposed_warrant_class") == "BOUNDARY_RELATION_WARRANT"
        and item_two.get("positive_support_counting") is False
        and "Feasibility and safety remain separate questions" in str(item_two.get("limitation")),
        "accepted_item_02_narrowing_mismatch",
    )
    item_nine = _mapping(proposals.get("REF58-EWARRANT-REV-09"))
    _error(
        errors,
        item_nine.get("relation_type") == "GOVERNANCE_BOUNDARY"
        and item_nine.get("positive_support_counting") is False
        and "not scientific support" in str(item_nine.get("limitation")),
        "accepted_item_09_governance_boundary_mismatch",
    )
    _error(
        errors,
        len(deferred) == 3
        and all(item.get("warrant_review_eligible") is False for item in deferred)
        and all(item.get("edge_warrant_granted") is False for item in deferred),
        "deferred_ineligible_set_mismatch",
    )

    _error(
        errors,
        lock.get("status") == DECISION_STATUS
        and lock.get("review_item_count") == 9
        and lock.get("accepted_item_count") == 9
        and lock.get("accepted_bounded_conceptual_warrant_count") == 1
        and lock.get("accepted_bounded_architecture_warrant_count") == 1
        and lock.get("accepted_bounded_method_warrant_count") == 5
        and lock.get("accepted_boundary_relation_warrant_count") == 2
        and lock.get("accepted_positive_support_count") == 7
        and lock.get("accepted_non_positive_boundary_count") == 2
        and lock.get("deferred_ineligible_count") == 3
        and lock.get("overall_disposition") == "ACCEPT_REF58_EDGE_WARRANT_REVIEW"
        and lock.get("review_completed") is True
        and lock.get("eligible_for_separate_warrant_integration") is True
        and lock.get("external_source_warrant_count") == 0
        and lock.get("edge_warrant_count") == 0
        and lock.get("node_warrant_change_count") == 0
        and lock.get("brittleness_recalculated") is False
        and _mapping(lock.get("fault_statuses")) == {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"}
        and lock.get("fault_statuses_changed") is False
        and lock.get("fault_closure_count") == 0
        and lock.get("claim_graph_seed_modified") is False
        and lock.get("base_array_seed_modified") is False
        and lock.get("monograph_edited") is False
        and lock.get("scientific_result_created") is False
        and lock.get("action_authority_granted") is False
        and lock.get("publication_authorized") is False
        and lock.get("commit_created") is False
        and lock.get("pushed") is False
        and lock.get("next_gate") == NEXT_GATE,
        "decision_lock_boundary_mismatch",
    )

    _error(errors, manifest.get("status") == DECISION_STATUS and manifest.get("next_gate") == NEXT_GATE, "manifest_gate_mismatch")
    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(errors, set(manifest_files) == EXPECTED_MANIFEST_PATHS, "manifest_file_roster_mismatch")
    for relative, expected in manifest_files.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")
    gate_result = _mapping(manifest.get("gate_result"))
    _error(
        errors,
        gate_result.get("review_item_count") == 9
        and gate_result.get("accepted_item_count") == 9
        and gate_result.get("accepted_positive_support_count") == 7
        and gate_result.get("accepted_non_positive_boundary_count") == 2
        and gate_result.get("deferred_ineligible_count") == 3
        and gate_result.get("review_completed") is True
        and gate_result.get("eligible_for_separate_warrant_integration") is True
        and gate_result.get("external_source_warrant_count") == 0
        and gate_result.get("edge_warrant_count") == 0
        and gate_result.get("node_warrant_change_count") == 0
        and gate_result.get("brittleness_recalculated") is False
        and gate_result.get("fault_status_changes") == 0
        and gate_result.get("fault_closures") == 0
        and gate_result.get("next_gate") == NEXT_GATE,
        "manifest_gate_result_mismatch",
    )
    authority = _mapping(manifest.get("authority_boundary"))
    _error(
        errors,
        authority.get("typed_relations_integrated_by_parent") is True
        and authority.get("human_edge_warrant_review_completed") is True
        and all(
            value is False
            for key, value in authority.items()
            if key not in {"typed_relations_integrated_by_parent", "human_edge_warrant_review_completed"}
        ),
        "manifest_authority_boundary_mismatch",
    )

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": DECISION_STATUS if not errors else "INVALID_REF58_EDGE_WARRANT_REVIEW_DECISION",
        "errors": sorted(set(errors)),
        "review_item_count": len(decisions),
        "accepted_item_count": sum(item.get("disposition") == "ACCEPT_PROPOSED" for item in decisions.values()),
        "accepted_bounded_conceptual_warrant_count": class_counts["BOUNDED_CONCEPTUAL_WARRANT"],
        "accepted_bounded_architecture_warrant_count": class_counts["BOUNDED_ARCHITECTURE_WARRANT"],
        "accepted_bounded_method_warrant_count": class_counts["BOUNDED_METHOD_WARRANT"],
        "accepted_boundary_relation_warrant_count": class_counts["BOUNDARY_RELATION_WARRANT"],
        "accepted_positive_support_count": 7,
        "accepted_non_positive_boundary_count": len(boundary),
        "deferred_ineligible_count": len(deferred),
        "review_completed": assessment.get("review_completed") is True,
        "eligible_for_separate_warrant_integration": assessment.get("eligible_for_separate_warrant_integration") is True,
        "external_source_warrant_count": 0,
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status_changes": 0,
        "fault_closures": 0,
        "next_gate": NEXT_GATE,
    }


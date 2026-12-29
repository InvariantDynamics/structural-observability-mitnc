"""Validate the pending REF-5 / REF-8 human edge-warrant review package."""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_ref58_typed_edge_integration import (
    validate_ref58_typed_edge_integration_package,
)
from ps_suite.critical_band_ref58_typed_edge_proposals import sha256_file


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-ref-5-ref-8-v0.1"
)
INTEGRATION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-integration-ref-5-ref-8-v0.1"
)
REVIEW_STATUS = "READY_FOR_HUMAN_REF58_EDGE_WARRANT_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_REF58_EDGE_WARRANT_REVIEW_DECISION"
CONTRACT_SHA256 = "45220820ea26d3a82a6468355b4e8a41de54c8caadb254dade4d63b7f414258c"
LOCK_SHA256 = "98b66a896703ee00097472a7bb80cc90aacb11103b739614fd73482aa8c7eb34"
EXPECTED_PARENT_BINDINGS = {
    f"{INTEGRATION_PACKAGE_RELATIVE}/manifest.json": "7e4371cf3a03ed9c0bc860b417a01b88072702c7b6cfffc424c5f12f8ac133ca",
    f"{INTEGRATION_PACKAGE_RELATIVE}/integration.lock.json": "cde82e020ad6c737194b12e15cee6bd3f288c5869c2eaab41f05e9e3220d9bc6",
    f"{INTEGRATION_PACKAGE_RELATIVE}/typed-source-edges.jsonl": "c1306a049c65788f0d710ceecb9c4f4c0dc2eb7be459e8426ccab8298a54fcb6",
    f"{INTEGRATION_PACKAGE_RELATIVE}/deferred-no-edge-readback.jsonl": "7365f0fabb38ad09a06c8d01535f565c2722ca8caebba569e2ae3c36ed0cbf98",
    f"{INTEGRATION_PACKAGE_RELATIVE}/claim-edge-summary.jsonl": "0c86b8549475107906cf4d3a3fe4ee151cb564be6816c8db88b6882193803dab",
    f"{INTEGRATION_PACKAGE_RELATIVE}/typed-source-edge.schema.json": "b227288844de9e441c904f6ea6593ca8933062756af1b230342c5656de24b9c6",
    f"{INTEGRATION_PACKAGE_RELATIVE}/integration-state.json": "d203ef9887fc05b136397e52460886644612b38ba667c2fe41a1b2ff259e5b8f",
    f"{INTEGRATION_PACKAGE_RELATIVE}/fault-routing-readback.jsonl": "ab697a7b7a93b694731a3c34cf40c50ebbffe2ab3d9221799cb92964695c9fbc",
}
EXPECTED_REVIEW_HASHES = {
    "README.md": "18f44a477e619ee501bd56504860f82742dbafb499f0b359559c950879cd0c28",
    "warrant-review-contract.json": CONTRACT_SHA256,
    "warrant-review-register.jsonl": "f0b9041022158d8e39109c3d02be93aff810574a48b71121ea6cc66f891825d0",
    "review-brief.md": "14db8f3f009f26bec5a70d47fbdba507a5d1ad7671621969845be4d3d5da777c",
    "review-checklist.md": "df340c8081cea82948670f5c1e0276922a61d3ef3f8464c35ae2d16283e25787",
    "decision-record.schema.json": "498bc325a48ad86f7fd9c7c6dee2a5e376da1cbdee6087fc80aa3862d031c18f",
    "decision-record.template.json": "963baa45cdddd6877b8104b8dd76514a6e09f69883cd2cd0bc916c5e1a79a1e2",
    "deferred-warrant-gaps.jsonl": "60f9f3c79eee4e5552ee925d632e0d40bf7e0b699acac8c76bb9712aa653c7d1",
    "review-state.json": "f08a0f121c6fd994e9263e7ba7dd1a822212ca74ef4003bd72f4057f5b294de9",
    "fault-routing-readback.jsonl": "687f1751d71183c9c343fcdb987fbeb81c03637ece316dbde677f7a6210efc28",
    "resolution-events.jsonl": "87bcbb42000317c4016f5c1213cea662a2280a2819dc897aa3d14ba2bfc37bb8",
}
REVIEW_IDS = {f"REF58-EWARRANT-REV-{number:02d}" for number in range(1, 10)}
EDGE_IDS = {f"REF58-TYPED-EDGE-{number:04d}" for number in range(1, 10)}
DEFERRED_IDS = {f"REF58-NOEDGE-{number:04d}" for number in range(1, 4)}
WARRANT_CLASS_BY_RELATION = {
    "BOUNDED_CONCEPTUAL_PRECEDENT": "BOUNDED_CONCEPTUAL_WARRANT",
    "BOUNDED_ARCHITECTURE_PRECEDENT": "BOUNDED_ARCHITECTURE_WARRANT",
    "BOUNDED_METHOD_SUPPORT": "BOUNDED_METHOD_WARRANT",
    "BOUNDARY_OR_LIMITATION": "BOUNDARY_RELATION_WARRANT",
    "GOVERNANCE_BOUNDARY": "BOUNDARY_RELATION_WARRANT",
}
EXPECTED_CLASS_COUNTS = {
    "BOUNDED_CONCEPTUAL_WARRANT": 1,
    "BOUNDED_ARCHITECTURE_WARRANT": 1,
    "BOUNDED_METHOD_WARRANT": 5,
    "BOUNDARY_RELATION_WARRANT": 2,
}
EXPECTED_CONTRACT_AUTHORITY = {
    "typed_relations_integrated_by_parent": True,
    "human_edge_warrant_review_completed": False,
    "external_source_warrant_granted": False,
    "edge_warrant_granted": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "claim_graph_seed_modified": False,
    "base_array_seed_modified": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
EXPECTED_DECISION_AUTHORITY = {
    key: value
    for key, value in EXPECTED_CONTRACT_AUTHORITY.items()
    if key != "human_edge_warrant_review_completed"
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/critical_band_ref58_edge_warrant_review.py",
    "experiments/scripts/validate_critical_band_ref58_edge_warrant_review.py",
    "experiments/tests/test_critical_band_ref58_edge_warrant_review.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_REVIEW_HASHES},
    f"{PACKAGE_RELATIVE}/review.lock.json",
}
PROHIBITED_PATHS = {
    "decision-record.json",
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
            "ACCEPT_REF58_EDGE_WARRANT_REVIEW",
            "REVISE_REF58_EDGE_WARRANT_REVIEW",
            "REJECT_REF58_EDGE_WARRANT_REVIEW",
        },
        "eligible_for_separate_warrant_integration": status
        == "ACCEPT_REF58_EDGE_WARRANT_REVIEW",
        "external_source_warrant_granted": False,
        "edge_warrant_granted": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "fault_statuses_changed": False,
        "faults_closed": False,
        "claim_graph_seed_modified": False,
        "base_array_seed_modified": False,
        "monograph_edited": False,
        "scientific_result_created": False,
        "action_authority_granted": False,
        "publication_authorized": False,
        "commit_created": False,
        "pushed": False,
    }


def assess_ref58_edge_warrant_review_decision(record: Mapping[str, Any]) -> dict[str, Any]:
    """Assess human review completeness without granting any warrant."""

    if record.get("artifact") != "critical-band-ref58-edge-warrant-review-decision-v0.1":
        return _decision_result("INVALID_REVIEW_RECORD", ["identity_mismatch"])
    if record.get("parent_contract_sha256") != CONTRACT_SHA256:
        return _decision_result("INVALID_REVIEW_RECORD", ["parent_binding_mismatch"])
    if _mapping(record.get("authority_boundary")) != EXPECTED_DECISION_AUTHORITY:
        return _decision_result("INVALID_REVIEW_RECORD", ["review_exceeds_authority"])

    items = [_mapping(item) for item in _sequence(record.get("review_items"))]
    if len(items) != 9 or {str(item.get("id")) for item in items} != REVIEW_IDS:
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
        "REJECT_REF58_EDGE_WARRANT_REVIEW"
        if "REJECT" in dispositions
        else "REVISE_REF58_EDGE_WARRANT_REVIEW"
        if "REVISE" in dispositions
        else "ACCEPT_REF58_EDGE_WARRANT_REVIEW"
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


def validate_ref58_edge_warrant_review_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate the frozen pending review and fail closed on any warrant grant."""

    errors: list[str] = []
    required = set(EXPECTED_REVIEW_HASHES) | {"review.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_REF58_EDGE_WARRANT_REVIEW_PACKAGE", "errors": errors}

    contract = _object(package_dir / "warrant-review-contract.json")
    lock = _object(package_dir / "review.lock.json")
    state = _object(package_dir / "review-state.json")
    schema = _object(package_dir / "decision-record.schema.json")
    template = _object(package_dir / "decision-record.template.json")
    manifest = _object(package_dir / "manifest.json")
    register = _jsonl(package_dir / "warrant-review-register.jsonl")
    deferred = _jsonl(package_dir / "deferred-warrant-gaps.jsonl")
    faults = _jsonl(package_dir / "fault-routing-readback.jsonl")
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
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_review_file_hash_mismatch:{name}")
    _error(errors, _mapping(lock.get("review_files_sha256")) == EXPECTED_REVIEW_HASHES, "lock_review_hash_roster_mismatch")

    parent_bindings = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("parent_bindings"))
    }
    _error(errors, parent_bindings == EXPECTED_PARENT_BINDINGS, "parent_binding_roster_mismatch")
    for relative, expected in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{relative}")

    integration_result = validate_ref58_typed_edge_integration_package(
        repo_root / INTEGRATION_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        integration_result.get("valid") is True
        and integration_result.get("typed_edge_count") == 9
        and integration_result.get("edge_warrant_count") == 0,
        "typed_edge_integration_parent_invalid",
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
        assess_ref58_edge_warrant_review_decision(template).get("status") == "PENDING_REVIEW",
        "decision_template_not_pristine_pending",
    )

    parent_edges = {
        str(item.get("edge_id")): item
        for item in _jsonl(repo_root / INTEGRATION_PACKAGE_RELATIVE / "typed-source-edges.jsonl")
    }
    review_ids = {str(item.get("warrant_review_id")) for item in register}
    edge_ids = {str(item.get("edge_id")) for item in register}
    _error(
        errors,
        len(register) == 9 and review_ids == REVIEW_IDS and edge_ids == EDGE_IDS,
        "warrant_review_identity_roster_mismatch",
    )
    parent_fields = (
        "proposal_id",
        "proposal_revision_id",
        "claim_fragment_id",
        "node_id",
        "exact_internal_claim",
        "internal_anchor_ids",
        "external_source_id",
        "source_excerpt_id",
        "source_locator",
        "relation_type",
        "polarity",
        "scope_statement",
        "limitation",
        "prohibited_inferences",
        "rejection_conditions",
    )
    for item in register:
        review_id = str(item.get("warrant_review_id"))
        edge = _mapping(parent_edges.get(str(item.get("edge_id"))))
        _error(errors, bool(edge), f"missing_typed_edge_binding:{review_id}")
        _error(
            errors,
            all(item.get(field) == edge.get(field) for field in parent_fields),
            f"typed_edge_relation_binding_mismatch:{review_id}",
        )
        expected_class = WARRANT_CLASS_BY_RELATION.get(str(edge.get("relation_type")))
        expected_positive = expected_class != "BOUNDARY_RELATION_WARRANT"
        _error(
            errors,
            item.get("proposed_warrant_class") == expected_class
            and item.get("positive_support_counting") is expected_positive
            and bool(item.get("warrant_scope"))
            and item.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("review_status") == "PENDING"
            and item.get("external_source_warrant_granted") is False
            and item.get("edge_warrant_granted") is False
            and item.get("node_warrant_changed") is False
            and item.get("brittleness_recalculated") is False,
            f"warrant_review_authority_mismatch:{review_id}",
        )

    class_counts = {
        warrant_class: sum(item.get("proposed_warrant_class") == warrant_class for item in register)
        for warrant_class in EXPECTED_CLASS_COUNTS
    }
    _error(errors, class_counts == EXPECTED_CLASS_COUNTS, "warrant_class_count_mismatch")
    _error(errors, _mapping(contract.get("proposed_outcome_counts")) == EXPECTED_CLASS_COUNTS, "contract_warrant_count_mismatch")
    boundary_items = [item for item in register if item.get("proposed_warrant_class") == "BOUNDARY_RELATION_WARRANT"]
    _error(
        errors,
        len(boundary_items) == 2 and all(item.get("positive_support_counting") is False for item in boundary_items),
        "boundary_warrant_positive_support_promotion",
    )
    item_two = next((item for item in register if item.get("warrant_review_id") == "REF58-EWARRANT-REV-02"), {})
    _error(
        errors,
        item_two.get("proposal_revision_id") == "REF58-EDGE-PROP-0002-R1"
        and item_two.get("exact_internal_claim")
        == "A desired reference command is not necessarily admissible under the declared state and control constraints."
        and item_two.get("proposed_warrant_class") == "BOUNDARY_RELATION_WARRANT"
        and item_two.get("positive_support_counting") is False
        and "Feasibility and safety remain separate questions"
        in str(item_two.get("limitation")),
        "item_02_constraint_admissibility_narrowing_lost",
    )

    parent_deferred = {
        str(item.get("deferred_id")): item
        for item in _jsonl(repo_root / INTEGRATION_PACKAGE_RELATIVE / "deferred-no-edge-readback.jsonl")
    }
    _error(
        errors,
        len(deferred) == 3 and {str(item.get("deferred_id")) for item in deferred} == DEFERRED_IDS,
        "deferred_warrant_roster_mismatch",
    )
    for item in deferred:
        deferred_id = str(item.get("deferred_id"))
        parent = _mapping(parent_deferred.get(deferred_id))
        _error(
            errors,
            all(
                item.get(field) == parent.get(field)
                for field in ("review_item_id", "node_id", "external_source_id", "intake_id")
                if field in item or field in parent
            )
            and item.get("status") == "DEFERRED_NO_EDGE"
            and item.get("warrant_review_eligible") is False
            and item.get("external_source_warrant_granted") is False
            and item.get("edge_warrant_granted") is False
            and item.get("node_warrant_changed") is False,
            f"deferred_warrant_promotion:{deferred_id}",
        )

    _error(errors, _mapping(contract.get("authority_boundary")) == EXPECTED_CONTRACT_AUTHORITY, "contract_authority_boundary_mismatch")
    current_state = _mapping(contract.get("current_state"))
    _error(
        errors,
        current_state.get("warrant_review_item_count") == 9
        and current_state.get("pending_warrant_review_item_count") == 9
        and current_state.get("recommended_accept_proposed_count") == 9
        and current_state.get("proposed_bounded_conceptual_warrant_count") == 1
        and current_state.get("proposed_bounded_architecture_warrant_count") == 1
        and current_state.get("proposed_bounded_method_warrant_count") == 5
        and current_state.get("proposed_boundary_relation_warrant_count") == 2
        and current_state.get("proposed_positive_support_count") == 7
        and current_state.get("proposed_non_positive_boundary_count") == 2
        and current_state.get("deferred_ineligible_count") == 3
        and current_state.get("edge_warrant_count") == 0
        and current_state.get("node_warrant_change_count") == 0
        and current_state.get("brittleness_recalculated") is False
        and current_state.get("overall_disposition") == "PENDING",
        "contract_current_state_mismatch",
    )
    _error(
        errors,
        state.get("warrant_review_item_count") == 9
        and state.get("pending_warrant_review_item_count") == 9
        and state.get("recommended_accept_proposed_count") == 9
        and state.get("proposed_bounded_conceptual_warrant_count") == 1
        and state.get("proposed_bounded_architecture_warrant_count") == 1
        and state.get("proposed_bounded_method_warrant_count") == 5
        and state.get("proposed_boundary_relation_warrant_count") == 2
        and state.get("proposed_positive_support_count") == 7
        and state.get("proposed_non_positive_boundary_count") == 2
        and state.get("deferred_ineligible_count") == 3
        and state.get("external_source_warrant_count") == 0
        and state.get("edge_warrant_count") == 0
        and state.get("node_warrant_change_count") == 0
        and state.get("overall_disposition") == "PENDING"
        and state.get("human_edge_warrant_review_completed") is False
        and state.get("brittleness_recalculated") is False
        and state.get("fault_statuses_changed") is False
        and state.get("faults_closed") is False
        and state.get("claim_graph_seed_modified") is False
        and state.get("base_array_seed_modified") is False
        and state.get("monograph_edited") is False
        and state.get("scientific_result_created") is False
        and state.get("action_authority_granted") is False
        and state.get("publication_authorized") is False
        and state.get("commit_created") is False
        and state.get("pushed") is False
        and _mapping(state.get("fault_statuses")) == {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"}
        and state.get("next_gate") == NEXT_GATE,
        "review_state_boundary_mismatch",
    )
    _error(
        errors,
        lock.get("parent_contract_sha256") == CONTRACT_SHA256
        and lock.get("warrant_review_item_count") == 9
        and lock.get("pending_warrant_review_item_count") == 9
        and lock.get("recommended_accept_proposed_count") == 9
        and lock.get("proposed_bounded_conceptual_warrant_count") == 1
        and lock.get("proposed_bounded_architecture_warrant_count") == 1
        and lock.get("proposed_bounded_method_warrant_count") == 5
        and lock.get("proposed_boundary_relation_warrant_count") == 2
        and lock.get("proposed_positive_support_count") == 7
        and lock.get("proposed_non_positive_boundary_count") == 2
        and lock.get("deferred_ineligible_count") == 3
        and lock.get("external_source_warrant_count") == 0
        and lock.get("edge_warrant_count") == 0
        and lock.get("node_warrant_change_count") == 0
        and lock.get("overall_disposition") == "PENDING"
        and lock.get("human_edge_warrant_review_completed") is False
        and lock.get("brittleness_recalculated") is False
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
        "review_lock_boundary_mismatch",
    )

    fault_by_id = {str(item.get("fault_id")): item for item in faults}
    _error(errors, len(faults) == 3 and set(fault_by_id) == {"F04", "F18", "F33"}, "fault_roster_mismatch")
    for fault_id, expected_status in {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"}.items():
        item = _mapping(fault_by_id.get(fault_id))
        _error(
            errors,
            item.get("observed_status") == expected_status
            and item.get("status_change_authorized") is False
            and item.get("fault_closed") is False
            and item.get("warrant_effect") == "NONE",
            f"fault_state_changed:{fault_id}",
        )
    _error(
        errors,
        len(events) == 1
        and events[0].get("review_completed") is False
        and events[0].get("external_source_warrant_granted") is False
        and events[0].get("edge_warrant_granted") is False
        and events[0].get("node_warrant_changed") is False
        and events[0].get("brittleness_recalculated") is False
        and events[0].get("fault_statuses_changed") is False
        and events[0].get("faults_closed") is False
        and events[0].get("next_gate") == NEXT_GATE,
        "resolution_event_mismatch",
    )

    _error(errors, manifest.get("status") == REVIEW_STATUS and manifest.get("next_gate") == NEXT_GATE, "manifest_gate_mismatch")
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
        gate_result.get("warrant_review_item_count") == 9
        and gate_result.get("pending_warrant_review_item_count") == 9
        and gate_result.get("proposed_positive_support_count") == 7
        and gate_result.get("proposed_non_positive_boundary_count") == 2
        and gate_result.get("deferred_ineligible_count") == 3
        and gate_result.get("external_source_warrant_count") == 0
        and gate_result.get("edge_warrant_count") == 0
        and gate_result.get("node_warrant_change_count") == 0
        and gate_result.get("brittleness_recalculated") is False
        and gate_result.get("fault_status_changes") == 0
        and gate_result.get("fault_closures") == 0
        and gate_result.get("next_gate") == NEXT_GATE,
        "manifest_gate_result_mismatch",
    )
    _error(errors, _mapping(manifest.get("authority_boundary")) == EXPECTED_CONTRACT_AUTHORITY, "manifest_authority_boundary_mismatch")

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": REVIEW_STATUS if not errors else "INVALID_REF58_EDGE_WARRANT_REVIEW_PACKAGE",
        "errors": sorted(set(errors)),
        "warrant_review_item_count": len(register),
        "pending_warrant_review_item_count": sum(item.get("review_status") == "PENDING" for item in register),
        "proposed_bounded_conceptual_warrant_count": class_counts["BOUNDED_CONCEPTUAL_WARRANT"],
        "proposed_bounded_architecture_warrant_count": class_counts["BOUNDED_ARCHITECTURE_WARRANT"],
        "proposed_bounded_method_warrant_count": class_counts["BOUNDED_METHOD_WARRANT"],
        "proposed_boundary_relation_warrant_count": class_counts["BOUNDARY_RELATION_WARRANT"],
        "proposed_positive_support_count": sum(item.get("positive_support_counting") is True for item in register),
        "proposed_non_positive_boundary_count": len(boundary_items),
        "deferred_ineligible_count": len(deferred),
        "external_source_warrant_count": 0,
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status_changes": 0,
        "fault_closures": 0,
        "next_gate": NEXT_GATE,
    }


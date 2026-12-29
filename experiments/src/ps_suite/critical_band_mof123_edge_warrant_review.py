"""Validate the pending MOF-family typed-edge warrant-review package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_mof123_typed_edge_integration import (
    PACKAGE_RELATIVE as INTEGRATION_PACKAGE_RELATIVE,
    validate_critical_band_mof123_typed_edge_integration,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1"
)
STATUS = "READY_FOR_HUMAN_MOF123_EDGE_WARRANT_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_WARRANT_REVIEW_DECISION"

EXPECTED_PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "5afcec8db781f9d98532f9a7976d5fb5e3b9a1400399d3db96006efb15baffde",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/integration.lock.json":
        "a49426a44897b8711ad63b3b67e490aac78b248240d1a599384f9ddadcad18d8",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/typed-source-edges.jsonl":
        "c58bb12e6a3cbe8304ac37a5fa51578bab4e8c75bce96da734ff751489a95339",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/deferred-no-edge-readback.jsonl":
        "5187de54afe640c4f254df85982737519b2582f243815b2948dee0d403127023",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/claim-edge-summary.jsonl":
        "a7a34b87baa6ef4c21338c161fafd411fc953522ca91b2e553cf1542b5e6bfb2",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/fault-routing-readback.jsonl":
        "e8cbf89dadd185adf2e038c27aafcc0f43d7b7c4e7e388e5585df2e2f08f77c5",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/typed-source-edge.schema.json":
        "1b702ae4955202ba34361f767fdd93ed2457468401a1991e5fb72e10bfa01b88",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/integration-state.json":
        "94590533e2461eed63ffcf65b03e7f0b2192e26b9c6968ee83a79ccfeb1a3457",
}

EXPECTED_CONTENT_HASHES = {
    "README.md": "6c586361ce8da8c7e5daf214b5a6b432e857717d5fc8284ccd86617a6163e22d",
    "warrant-review-contract.json": "b90c5ab6f7539cde855e2f14cc5b6ddf5ab8e166f1a18f27fb209b6847e42cc9",
    "warrant-review-register.jsonl": "f6cdbc7a60741b9ac2f14e153833c8a73582886097130a7f91ca6fa8ae782893",
    "deferred-warrant-gaps.jsonl": "cf290c3f6915129f4d0918ae94d5245ed817f2a4d5c2c74164699dd428a8f795",
    "decision-record.schema.json": "ede6c5d7f84d5bb1d08168949183b64d627a5fa88f3c3edaca12c58fbd5d579d",
    "decision-record.template.json": "90119530fb07ad5ffab473ab615182df0e2d60d7ef2f07285b3875caf3cc54e9",
    "review-brief.md": "7adb63b7c3e6b0da19ed0c6434e72966ca26206339e44c7ba4123a2de066c36d",
    "review-checklist.md": "6ef029164c84de95409ddb7bfdfa9d9c8a8c8330e422164fbbf66f6f30544628",
    "review-state.json": "3bd6fc3924add12497990593914b121e881c0893aa48a93de7aeaa9f48ba448b",
    "fault-routing-readback.jsonl": "1e9e3b0cf481c677a94092de7d5555e3657e8454c0e59a6791e133ed6471e65d",
    "resolution-events.jsonl": "ab10b1ac571802990e39edf3c2c9b23bb739c30b316551d39c9978ff2e1113fd",
}

EXPECTED_COUNTS = {
    "warrant_review_items": 11,
    "pending_warrant_review_items": 11,
    "recommended_accept_proposed": 11,
    "proposed_bounded_architecture_warrants": 2,
    "proposed_bounded_conceptual_warrants": 1,
    "proposed_bounded_method_warrants": 3,
    "proposed_bounded_empirical_warrants": 3,
    "proposed_boundary_relation_warrants": 2,
    "proposed_positive_support_relations": 9,
    "proposed_non_positive_boundary_relations": 2,
    "deferred_ineligible_sources": 3,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "node_status_changes": 0,
    "graph_mutations": 0,
    "score_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}

EXPECTED_NODE_STATUSES = {
    "MOF-1": "E0_DEFINITION_FULL_TYPED_RELATION_UNSUPPORTED",
    "MOF-2": "E0_MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT",
    "MOF-3": "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED",
}

EXPECTED_AUTHORITY = {
    "typed_relations_integrated_by_parent": True,
    "human_edge_warrant_review_completed": False,
    "external_source_warrants_granted": False,
    "edge_warrants_granted": False,
    "full_node_claim_supported": False,
    "node_warrants_changed": False,
    "node_statuses_changed": False,
    "claim_graph_modified": False,
    "scores_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
EXPECTED_DECISION_AUTHORITY = {
    key: value
    for key, value in EXPECTED_AUTHORITY.items()
    if key != "human_edge_warrant_review_completed"
}

WARRANT_CLASS_BY_RELATION = {
    "BOUNDED_ARCHITECTURE_PRECEDENT": "BOUNDED_ARCHITECTURE_WARRANT",
    "BOUNDED_CONCEPTUAL_PRECEDENT": "BOUNDED_CONCEPTUAL_WARRANT",
    "BOUNDED_METHOD_SUPPORT": "BOUNDED_METHOD_WARRANT",
    "BOUNDED_EMPIRICAL_PRECEDENT": "BOUNDED_EMPIRICAL_WARRANT",
    "BOUNDARY_OR_LIMITATION": "BOUNDARY_RELATION_WARRANT",
}
EXPECTED_WARRANT_CLASS_COUNTS = {
    "BOUNDED_ARCHITECTURE_WARRANT": 2,
    "BOUNDED_CONCEPTUAL_WARRANT": 1,
    "BOUNDED_METHOD_WARRANT": 3,
    "BOUNDED_EMPIRICAL_WARRANT": 3,
    "BOUNDARY_RELATION_WARRANT": 2,
}
POSITIVE_WARRANT_CLASSES = {
    "BOUNDED_ARCHITECTURE_WARRANT",
    "BOUNDED_CONCEPTUAL_WARRANT",
    "BOUNDED_METHOD_WARRANT",
    "BOUNDED_EMPIRICAL_WARRANT",
}
EXPECTED_REVIEW_IDS = {f"MOF123-EWARRANT-REV-{index:02d}" for index in range(1, 12)}
EXPECTED_EDGE_IDS = {f"MOF123-TYPED-EDGE-{index:04d}" for index in range(1, 12)}
EXPECTED_DEFERRED_IDS = {f"MOF123-NOEDGE-{index:04d}" for index in range(1, 4)}
PROHIBITED_PATHS = {
    "decision-record.json", "edge-warrants.jsonl", "external-source-warrants.jsonl",
    "node-warrants.jsonl", "node-status-changes.jsonl", "claim-graph-mutation.json",
    "score-changes.jsonl", "brittleness-recalculation.json", "fault-status-changes.jsonl",
    "fault-closures.jsonl", "monograph-patch.md", "publication-package.json",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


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


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_critical_band_mof123_edge_warrant_review(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate recommendations while requiring all decisions and grants to remain pending."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "review.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    actual = {path.name for path in package_dir.iterdir() if path.is_file()} if package_dir.is_dir() else set()
    _error(errors, actual == required, "package_file_roster_mismatch")
    if any(error.startswith("missing_file:") for error in errors):
        return {"valid": False, "status": "INVALID_MOF123_EDGE_WARRANT_REVIEW", "errors": errors}

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "review.lock.json")
    state = _object(package_dir / "review-state.json")
    contract = _object(package_dir / "warrant-review-contract.json")
    schema = _object(package_dir / "decision-record.schema.json")
    template = _object(package_dir / "decision-record.template.json")
    register = _jsonl(package_dir / "warrant-review-register.jsonl")
    gaps = _jsonl(package_dir / "deferred-warrant-gaps.jsonl")
    faults = _jsonl(package_dir / "fault-routing-readback.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    for name, obj in (("manifest", manifest), ("lock", lock), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("node_statuses"))) == EXPECTED_NODE_STATUSES, f"node_status_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    _error(errors, state.get("overall_disposition") == "PENDING", "review_not_pending")
    _error(errors, state.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "fault_binding_inflation")
    _error(errors, lock.get("locked") is True, "review_not_locked")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "manifest_hash_mismatch")
    _error(errors, lock.get("contract_sha256") == sha256_file(package_dir / "warrant-review-contract.json"), "contract_hash_mismatch")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    _error(errors, dict(_mapping(lock.get("review_files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_file_roster_mismatch")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_review_hash_mismatch:{name}")

    for name, obj in (("manifest", manifest), ("lock", lock)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    _error(errors, dict(_mapping(contract.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, "contract_parent_roster_mismatch")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    integration_result = validate_critical_band_mof123_typed_edge_integration(
        repo_root / INTEGRATION_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        integration_result.get("valid") is True
        and integration_result.get("typed_edge_count") == 11
        and integration_result.get("deferred_no_edge_count") == 3
        and integration_result.get("edge_warrant_count") == 0,
        "parent_integration_invalid",
    )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    decision_validator = Draft202012Validator(schema, format_checker=FormatChecker())
    _error(errors, not list(decision_validator.iter_errors(template)), "decision_template_schema_invalid")
    _error(errors, template.get("record_status") == "DRAFT_REVIEW_RECORD", "decision_template_not_draft")
    _error(errors, template.get("parent_contract_sha256") == sha256_file(package_dir / "warrant-review-contract.json"), "decision_template_contract_mismatch")
    _error(errors, template.get("overall_disposition") == "PENDING", "decision_template_disposition_not_pending")
    reviewer = _mapping(template.get("reviewer"))
    _error(errors, reviewer.get("reviewer_id") is None and reviewer.get("reviewed_at") is None, "decision_template_reviewer_populated")
    template_items = template.get("review_items", []) if isinstance(template.get("review_items"), list) else []
    _error(errors, len(template_items) == 11, "decision_template_item_count_mismatch")
    _error(errors, {item.get("id") for item in template_items if isinstance(item, Mapping)} == EXPECTED_REVIEW_IDS, "decision_template_review_roster_mismatch")
    _error(errors, {item.get("edge_id") for item in template_items if isinstance(item, Mapping)} == EXPECTED_EDGE_IDS, "decision_template_edge_roster_mismatch")
    _error(errors, all(item.get("disposition") == "PENDING" for item in template_items if isinstance(item, Mapping)), "decision_template_item_not_pending")
    _error(errors, all(value is False for key, value in _mapping(template.get("attestation")).items() if key != "reviewer_signature"), "decision_template_attestation_inflated")
    _error(errors, _mapping(template.get("attestation")).get("reviewer_signature") is None, "decision_template_signature_present")
    _error(errors, dict(_mapping(template.get("authority_boundary"))) == EXPECTED_DECISION_AUTHORITY, "decision_template_authority_mismatch")

    integration_root = repo_root / INTEGRATION_PACKAGE_RELATIVE
    edges = {item["edge_id"]: item for item in _jsonl(integration_root / "typed-source-edges.jsonl")}
    deferred = {item["deferred_id"]: item for item in _jsonl(integration_root / "deferred-no-edge-readback.jsonl")}
    review_ids = {str(item.get("warrant_review_id")) for item in register}
    edge_ids = {str(item.get("edge_id")) for item in register}
    _error(errors, len(register) == 11 and review_ids == EXPECTED_REVIEW_IDS, "review_register_identity_mismatch")
    _error(errors, edge_ids == EXPECTED_EDGE_IDS, "review_register_edge_roster_mismatch")
    class_counts: dict[str, int] = {}
    for item in register:
        review_id = str(item.get("warrant_review_id"))
        edge = edges.get(str(item.get("edge_id")), {})
        expected_class = WARRANT_CLASS_BY_RELATION.get(str(edge.get("relation_type")))
        expected_positive = expected_class in POSITIVE_WARRANT_CLASSES
        expected_fields = {
            "proposal_id": edge.get("proposal_id"),
            "claim_fragment_id": edge.get("claim_fragment_id"),
            "node_id": edge.get("node_id"),
            "exact_internal_claim": edge.get("claim_fragment_text"),
            "excluded_scope": edge.get("excluded_scope"),
            "internal_anchor_ids": edge.get("internal_anchor_ids"),
            "external_source_id": edge.get("external_source_id"),
            "source_excerpt_id": edge.get("source_excerpt_id"),
            "source_locator": edge.get("source_locator"),
            "relation_type": edge.get("relation_type"),
            "polarity": edge.get("polarity"),
            "scope_statement": edge.get("scope_statement"),
            "limitation": edge.get("limitation"),
            "prohibited_inferences": edge.get("prohibited_inferences"),
            "rejection_conditions": edge.get("rejection_conditions"),
        }
        _error(errors, bool(edge), f"missing_edge_binding:{review_id}")
        for key, expected in expected_fields.items():
            _error(errors, item.get(key) == expected, f"edge_field_mismatch:{review_id}:{key}")
        _error(errors, item.get("proposed_warrant_class") == expected_class, f"warrant_class_mismatch:{review_id}")
        _error(errors, item.get("positive_support_counting") is expected_positive, f"positive_counting_mismatch:{review_id}")
        _error(errors, str(edge.get("claim_fragment_text")) in str(item.get("warrant_scope")), f"warrant_scope_mismatch:{review_id}")
        _error(errors, bool(item.get("source_citation")), f"missing_source_citation:{review_id}")
        _error(errors, item.get("recommended_human_disposition") == "ACCEPT_PROPOSED", f"recommendation_mismatch:{review_id}")
        _error(errors, item.get("review_status") == "PENDING", f"review_status_not_pending:{review_id}")
        for key in (
            "external_source_warrant_granted", "edge_warrant_granted", "full_node_claim_supported",
            "node_warrant_changed", "node_status_changed", "brittleness_recalculated",
        ):
            _error(errors, item.get(key) is False, f"review_grant_inflation:{review_id}:{key}")
        if expected_class:
            class_counts[expected_class] = class_counts.get(expected_class, 0) + 1
    _error(errors, class_counts == EXPECTED_WARRANT_CLASS_COUNTS, "warrant_class_count_mismatch")

    _error(errors, contract.get("status") == STATUS and contract.get("next_gate") == NEXT_GATE, "contract_gate_mismatch")
    _error(errors, dict(_mapping(contract.get("proposed_outcome_counts"))) == EXPECTED_WARRANT_CLASS_COUNTS, "contract_outcome_count_mismatch")
    current_state = dict(_mapping(contract.get("current_state")))
    _error(errors, current_state == {**EXPECTED_COUNTS, "overall_disposition": "PENDING"}, "contract_current_state_mismatch")
    _error(errors, dict(_mapping(contract.get("node_statuses"))) == EXPECTED_NODE_STATUSES, "contract_node_status_mismatch")
    _error(errors, contract.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "contract_fault_binding_inflation")
    _error(errors, dict(_mapping(contract.get("authority"))) == EXPECTED_AUTHORITY, "contract_authority_mismatch")
    class_definitions = _mapping(contract.get("warrant_classes"))
    for warrant_class, expected_count in EXPECTED_WARRANT_CLASS_COUNTS.items():
        definition = _mapping(class_definitions.get(warrant_class))
        expected_positive = warrant_class in POSITIVE_WARRANT_CLASSES
        _error(errors, expected_count > 0 and definition.get("positive_support") is expected_positive, f"warrant_definition_polarity_mismatch:{warrant_class}")
        for key in (
            "may_warrant_full_node_claim", "may_change_node_warrant",
            "may_change_node_status", "may_trigger_brittleness_recalculation_in_this_review",
        ):
            _error(errors, definition.get(key) is False, f"warrant_definition_authority_inflation:{warrant_class}:{key}")

    _error(errors, len(gaps) == 3 and {gap.get("deferred_id") for gap in gaps} == EXPECTED_DEFERRED_IDS, "deferred_gap_roster_mismatch")
    review_source_ids = {str(item.get("external_source_id")) for item in register}
    for gap in gaps:
        deferred_id = str(gap.get("deferred_id"))
        parent = deferred.get(deferred_id, {})
        for key, expected in parent.items():
            _error(errors, gap.get(key) == expected, f"deferred_parent_field_mismatch:{deferred_id}:{key}")
        _error(errors, gap.get("warrant_review_eligible") is False, f"deferred_warrant_eligible:{deferred_id}")
        _error(errors, gap.get("external_source_id") not in review_source_ids, f"deferred_source_promoted:{deferred_id}")
        for key in ("external_source_warrant_granted", "edge_warrant_granted", "node_warrant_changed", "node_status_changed"):
            _error(errors, gap.get(key) is False, f"deferred_grant_inflation:{deferred_id}:{key}")

    _error(errors, len(faults) == 1, "fault_readback_roster_mismatch")
    if faults:
        fault = faults[0]
        _error(errors, fault.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "direct_fault_binding_inferred")
        _error(errors, {item.get("fault_id") for item in fault.get("nearest_related_faults_not_bound", [])} == {"F06", "F10", "F28", "F29"}, "adjacent_fault_roster_mismatch")
        _error(errors, fault.get("warrant_effect") == "NONE", "fault_warrant_effect_inflated")
        _error(errors, fault.get("status_change_authorized") is False and fault.get("fault_status_changed") is False and fault.get("fault_closed") is False, "fault_state_changed")

    _error(errors, len(events) == 1, "resolution_event_roster_mismatch")
    if events:
        event = events[0]
        _error(errors, event.get("warrant_review_item_count") == 11 and event.get("pending_warrant_review_item_count") == 11, "resolution_event_count_mismatch")
        for key in ("edge_warrant_granted", "node_warrant_changed", "node_status_changed", "brittleness_recalculated", "fault_status_changed", "claim_graph_modified"):
            _error(errors, event.get(key) is False, f"resolution_event_authority_inflation:{key}")

    checklist = (package_dir / "review-checklist.md").read_text(encoding="utf-8")
    brief = (package_dir / "review-brief.md").read_text(encoding="utf-8")
    _error(errors, checklist.count("- [ ] Accept `") == 11, "checklist_item_count_mismatch")
    _error(errors, "Kocák, TarMAC, and RSA remain no-edge and warrant-ineligible" in checklist, "checklist_no_edge_boundary_missing")
    _error(errors, "The MOF-2 distance constructions remain unproven as equivalent" in checklist, "checklist_mof2_boundary_missing")
    _error(errors, brief.count("Recommendation: `ACCEPT_PROPOSED`") == 11, "brief_recommendation_count_mismatch")
    _error(errors, "ACCEPT_MOF123_EDGE_WARRANT_REVIEW" in brief, "brief_overall_recommendation_missing")

    _error(errors, set(lock.get("warrant_review_ids", [])) == EXPECTED_REVIEW_IDS, "lock_review_roster_mismatch")
    _error(errors, set(lock.get("edge_ids", [])) == EXPECTED_EDGE_IDS, "lock_edge_roster_mismatch")
    _error(errors, set(lock.get("deferred_ineligible_ids", [])) == EXPECTED_DEFERRED_IDS, "lock_deferred_roster_mismatch")
    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_MOF123_EDGE_WARRANT_REVIEW",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "counts": EXPECTED_COUNTS,
        "node_statuses": EXPECTED_NODE_STATUSES,
        "warrant_review_item_count": len(register),
        "pending_warrant_review_item_count": sum(item.get("review_status") == "PENDING" for item in register),
        "recommended_accept_proposed_count": sum(item.get("recommended_human_disposition") == "ACCEPT_PROPOSED" for item in register),
        "proposed_positive_support_count": sum(item.get("positive_support_counting") is True for item in register),
        "proposed_non_positive_boundary_count": sum(item.get("positive_support_counting") is False for item in register),
        "deferred_ineligible_count": len(gaps),
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "node_status_change_count": 0,
        "claim_graph_modified": False,
        "brittleness_recalculated": False,
        "fault_status_change_count": 0,
    }

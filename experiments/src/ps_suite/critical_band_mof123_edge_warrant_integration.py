"""Fail-closed validation for MOF-family edge-warrant integration."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_mof123_edge_warrant_review_decision import (
    validate_critical_band_mof123_edge_warrant_review_decision,
)
from ps_suite.critical_band_mof123_typed_edge_integration import (
    validate_critical_band_mof123_typed_edge_integration,
)
from ps_suite.critical_band_mof123_edge_warrant_review import sha256_file


STATUS = "MOF123_EDGE_WARRANTS_INTEGRATED_NODE_AND_BRITTLENESS_UNCHANGED"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW_PACKAGE"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-integration-mof-1-mof-2-mof-3-v0.1"
)
TYPED_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1"
)
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-decision-mof-1-mof-2-mof-3-v0.1"
)
EXPECTED_PARENT_HASHES = {
    f"{TYPED_PACKAGE_RELATIVE}/manifest.json": "5afcec8db781f9d98532f9a7976d5fb5e3b9a1400399d3db96006efb15baffde",
    f"{TYPED_PACKAGE_RELATIVE}/integration.lock.json": "a49426a44897b8711ad63b3b67e490aac78b248240d1a599384f9ddadcad18d8",
    f"{TYPED_PACKAGE_RELATIVE}/typed-source-edges.jsonl": "c58bb12e6a3cbe8304ac37a5fa51578bab4e8c75bce96da734ff751489a95339",
    f"{TYPED_PACKAGE_RELATIVE}/deferred-no-edge-readback.jsonl": "5187de54afe640c4f254df85982737519b2582f243815b2948dee0d403127023",
    f"{TYPED_PACKAGE_RELATIVE}/claim-edge-summary.jsonl": "a7a34b87baa6ef4c21338c161fafd411fc953522ca91b2e553cf1542b5e6bfb2",
    f"{TYPED_PACKAGE_RELATIVE}/fault-routing-readback.jsonl": "e8cbf89dadd185adf2e038c27aafcc0f43d7b7c4e7e388e5585df2e2f08f77c5",
    f"{REVIEW_PACKAGE_RELATIVE}/manifest.json": "2e979b4831e81aa55878086b5f9a70c9f8006aa3c53cad3385a308077ad52de7",
    f"{REVIEW_PACKAGE_RELATIVE}/review.lock.json": "2d90c30c1c5fcf7d65f727ef3225ec54e7a19dc4fdb3d16ff812c4fcf1c511a6",
    f"{REVIEW_PACKAGE_RELATIVE}/warrant-review-register.jsonl": "f6cdbc7a60741b9ac2f14e153833c8a73582886097130a7f91ca6fa8ae782893",
    f"{REVIEW_PACKAGE_RELATIVE}/deferred-warrant-gaps.jsonl": "cf290c3f6915129f4d0918ae94d5245ed817f2a4d5c2c74164699dd428a8f795",
    f"{DECISION_PACKAGE_RELATIVE}/manifest.json": "2e77afb4c4c20d8f1e3910592b948ef91c48fe5a902f411b2dd561959e35f9d9",
    f"{DECISION_PACKAGE_RELATIVE}/decision.lock.json": "a863e942aa2a7cb25708c26db78e4b02fe6bb0b09dbcdfd444ca980264fac740",
    f"{DECISION_PACKAGE_RELATIVE}/decision-record.json": "4e6ffdddcdc24da5100a038f1b0c6a46586c5570d1d5822a16dc13a4446a5983",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "91cdce47355cee7e43f47397ec70070d50e28da0ab16868e05c309afe9ce553a",
    "integration-contract.json": "9c40330ad2ad6cecb2a3203f4ff68de144679fb02884390c09ec5443a50166ea",
    "edge-warrant.schema.json": "af7c0d0037ae963357b5adcd4aa7465b418fec4bafa36fee669218990bd4a762",
    "edge-warrants.jsonl": "e378af0143e1f8a682220099ebf26b4a5ff9258564e081bd81a3ab1d3d973f4a",
    "deferred-no-edge-readback.jsonl": "67d0e711b542062edfbadd046ea8987deb492baa5fbcb088ee98fef38554eb2a",
    "claim-edge-warrant-summary.jsonl": "c2d7f3b08f0f0a7762d0e5c8b258cc56ac932a36b16361a0bf68cb9c1b557973",
    "fault-routing-readback.jsonl": "3910de83cecec1d14cc8d96f57d2a21975ccc22281f47a72386ebf6c6ba3682d",
    "integration-state.json": "c060b9599a53acadd1672825a30e2d5df6d8e6dff6f17bd5ab286115a244c64c",
    "resolution-events.jsonl": "d34ebae9cac5f8dea07301b92ececca65c3abdf3476d0dd8f729c8bde4404172",
}
MANIFEST_SHA256 = "dba202da1bf7105916a742f19b525dba86257b8a8f52f4c5a3d2c800be6c73cb"
LOCK_SHA256 = "031883b3d38eb6cb910b8c278e7ddd656031fcc9c27cee57fa5dd6cbf7214f4a"
EXPECTED_EDGE_IDS = {f"MOF123-TYPED-EDGE-{value:04d}" for value in range(1, 12)}
EXPECTED_WARRANT_IDS = {f"MOF123-EDGE-WARRANT-{value:04d}" for value in range(1, 12)}
EXPECTED_REVIEW_IDS = {f"MOF123-EWARRANT-REV-{value:02d}" for value in range(1, 12)}
EXPECTED_FRAGMENT_IDS = {
    *(f"MOF1-FRAGMENT-{value:02d}" for value in range(1, 3)),
    *(f"MOF2-FRAGMENT-{value:02d}" for value in range(1, 5)),
    *(f"MOF3-FRAGMENT-{value:02d}" for value in range(1, 6)),
}
EXPECTED_DEFERRED_IDS = {f"MOF123-NOEDGE-{value:04d}" for value in range(1, 4)}
EXPECTED_CLASS_COUNTS = {
    "BOUNDED_ARCHITECTURE_WARRANT": 2,
    "BOUNDED_CONCEPTUAL_WARRANT": 1,
    "BOUNDED_METHOD_WARRANT": 3,
    "BOUNDED_EMPIRICAL_WARRANT": 3,
    "BOUNDARY_RELATION_WARRANT": 2,
}
RELATION_CLASS = {
    "BOUNDED_ARCHITECTURE_PRECEDENT": "BOUNDED_ARCHITECTURE_WARRANT",
    "BOUNDED_CONCEPTUAL_PRECEDENT": "BOUNDED_CONCEPTUAL_WARRANT",
    "BOUNDED_METHOD_SUPPORT": "BOUNDED_METHOD_WARRANT",
    "BOUNDED_EMPIRICAL_PRECEDENT": "BOUNDED_EMPIRICAL_WARRANT",
    "BOUNDARY_OR_LIMITATION": "BOUNDARY_RELATION_WARRANT",
}
EXPECTED_COUNTS = {
    "selected_nodes": 3,
    "claim_fragments": 11,
    "distinct_active_external_sources": 9,
    "edge_warrants": 11,
    "bounded_architecture_warrants": 2,
    "bounded_conceptual_warrants": 1,
    "bounded_method_warrants": 3,
    "bounded_empirical_warrants": 3,
    "boundary_relation_warrants": 2,
    "positive_support_edge_warrants": 9,
    "non_positive_boundary_warrants": 2,
    "deferred_ineligible_sources": 3,
    "external_source_warrants": 0,
    "standalone_claim_warrants": 0,
    "full_node_claim_warrants": 0,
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
    "human_edge_warrant_review_completed_by_parent": True,
    "edge_warrants_integrated": True,
    "external_source_warrants_granted": False,
    "standalone_claim_warrants_granted": False,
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
PROHIBITED_PATHS = {
    "external-source-warrants.jsonl",
    "standalone-claim-warrants.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "node-status-changes.jsonl",
    "claim-graph-mutation.json",
    "score-changes.jsonl",
    "brittleness-recalculation.json",
    "fault-status-changes.jsonl",
    "fault-closures.jsonl",
    "monograph-patch.md",
    "publication-package.json",
    "commit-receipt.json",
    "push-receipt.json",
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


def _edge_authority(positive: bool) -> dict[str, bool]:
    return {
        "typed_edge_already_present": True,
        "edge_warrant_granted": True,
        "positive_support_allowed": positive,
        "external_source_warrant_granted": False,
        "standalone_claim_warrant_granted": False,
        "full_node_claim_supported": False,
        "node_warrant_changed": False,
        "node_status_changed": False,
        "claim_graph_modified": False,
        "score_changed": False,
        "brittleness_recalculated": False,
        "fault_status_changed": False,
        "fault_closed": False,
        "monograph_edited": False,
        "scientific_result_created": False,
        "publication_authorized": False,
    }


def validate_critical_band_mof123_edge_warrant_integration(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate exact relation warrants and fail closed on any broader promotion."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "integration.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    actual = {path.name for path in package_dir.iterdir() if path.is_file()} if package_dir.is_dir() else set()
    _error(errors, actual == required, "package_file_roster_mismatch")
    if any(error.startswith("missing_file:") for error in errors):
        return {
            "valid": False,
            "status": "INVALID_MOF123_EDGE_WARRANT_INTEGRATION",
            "errors": sorted(set(errors)),
        }

    typed_package = repo_root / TYPED_PACKAGE_RELATIVE
    review_package = repo_root / REVIEW_PACKAGE_RELATIVE
    decision_package = repo_root / DECISION_PACKAGE_RELATIVE
    typed_result = validate_critical_band_mof123_typed_edge_integration(typed_package, repo_root)
    decision_result = validate_critical_band_mof123_edge_warrant_review_decision(decision_package, repo_root)
    _error(
        errors,
        typed_result.get("valid") is True
        and typed_result.get("typed_edge_count") == 11
        and typed_result.get("edge_warrant_count") == 0,
        "parent_typed_edge_integration_invalid",
    )
    _error(
        errors,
        decision_result.get("valid") is True
        and decision_result.get("accepted_item_count") == 11
        and decision_result.get("eligible_for_separate_warrant_integration") is True
        and decision_result.get("edge_warrant_count") == 0,
        "parent_warrant_review_decision_invalid",
    )

    contract = _object(package_dir / "integration-contract.json")
    schema = _object(package_dir / "edge-warrant.schema.json")
    state = _object(package_dir / "integration-state.json")
    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "integration.lock.json")
    warrants = _jsonl(package_dir / "edge-warrants.jsonl")
    deferred = _jsonl(package_dir / "deferred-no-edge-readback.jsonl")
    summaries = _jsonl(package_dir / "claim-edge-warrant-summary.jsonl")
    faults = _jsonl(package_dir / "fault-routing-readback.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_integration_hash_mismatch:{name}")
    _error(errors, sha256_file(package_dir / "manifest.json") == MANIFEST_SHA256, "unexpected_manifest_hash")
    _error(errors, sha256_file(package_dir / "integration.lock.json") == LOCK_SHA256, "unexpected_integration_lock_hash")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_content_hash_roster_mismatch")
    _error(errors, dict(_mapping(lock.get("integration_files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_content_hash_roster_mismatch")
    _error(errors, lock.get("manifest_sha256") == MANIFEST_SHA256, "lock_manifest_hash_mismatch")
    for name, obj in (("contract", contract), ("manifest", manifest), ("lock", lock)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_edge_warrant_schema")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for warrant in warrants:
        _error(errors, not list(validator.iter_errors(warrant)), f"edge_warrant_schema_invalid:{warrant.get('warrant_id')}")

    typed_edges = {str(row.get("edge_id")): row for row in _jsonl(typed_package / "typed-source-edges.jsonl")}
    proposals = {str(row.get("warrant_review_id")): row for row in _jsonl(review_package / "warrant-review-register.jsonl")}
    decisions = {
        str(_mapping(row).get("id")): _mapping(row)
        for row in _sequence(_object(decision_package / "decision-record.json").get("review_items"))
    }
    warrants_by_edge = {str(row.get("edge_id")): row for row in warrants}
    _error(
        errors,
        len(warrants) == 11
        and {str(row.get("warrant_id")) for row in warrants} == EXPECTED_WARRANT_IDS
        and set(warrants_by_edge) == set(typed_edges) == EXPECTED_EDGE_IDS
        and set(proposals) == set(decisions) == EXPECTED_REVIEW_IDS,
        "edge_warrant_identity_roster_mismatch",
    )
    matching_fields = (
        "proposal_id", "claim_fragment_id", "node_id", "external_source_id",
        "source_excerpt_id", "source_locator", "relation_type", "polarity",
        "scope_statement", "limitation", "prohibited_inferences", "rejection_conditions",
        "internal_anchor_ids", "excluded_scope",
    )
    for edge_id in sorted(EXPECTED_EDGE_IDS):
        typed = _mapping(typed_edges.get(edge_id))
        warrant = _mapping(warrants_by_edge.get(edge_id))
        review_id = str(warrant.get("warrant_review_id"))
        proposal = _mapping(proposals.get(review_id))
        decision = _mapping(decisions.get(review_id))
        expected_class = RELATION_CLASS.get(str(typed.get("relation_type")))
        expected_positive = expected_class != "BOUNDARY_RELATION_WARRANT"
        expected_status = (
            "GRANTED_FOR_BOUNDED_POSITIVE_RELATION_ONLY"
            if expected_positive
            else "GRANTED_AS_NON_POSITIVE_BOUNDARY_ONLY"
        )
        _error(
            errors,
            all(warrant.get(field) == typed.get(field) for field in matching_fields)
            and warrant.get("exact_internal_claim") == typed.get("claim_fragment_text") == proposal.get("exact_internal_claim")
            and warrant.get("source_citation") == proposal.get("source_citation"),
            f"edge_relation_binding_mismatch:{edge_id}",
        )
        _error(
            errors,
            warrant.get("warrant_class") == proposal.get("proposed_warrant_class") == expected_class
            and warrant.get("positive_support_counting") is proposal.get("positive_support_counting") is expected_positive
            and warrant.get("warrant_scope") == proposal.get("warrant_scope")
            and warrant.get("warrant_status") == expected_status,
            f"edge_warrant_scope_class_or_polarity_mismatch:{edge_id}",
        )
        _error(
            errors,
            _mapping(warrant.get("typed_edge_binding"))
            == {
                "path": f"{TYPED_PACKAGE_RELATIVE}/typed-source-edges.jsonl",
                "sha256": EXPECTED_PARENT_HASHES[f"{TYPED_PACKAGE_RELATIVE}/typed-source-edges.jsonl"],
                "edge_id": edge_id,
            }
            and _mapping(warrant.get("review_decision_binding"))
            == {
                "path": f"{DECISION_PACKAGE_RELATIVE}/decision-record.json",
                "sha256": EXPECTED_PARENT_HASHES[f"{DECISION_PACKAGE_RELATIVE}/decision-record.json"],
                "warrant_review_id": review_id,
                "disposition": "ACCEPT_PROPOSED",
            }
            and decision.get("disposition") == "ACCEPT_PROPOSED",
            f"edge_warrant_decision_binding_mismatch:{edge_id}",
        )
        _error(errors, dict(_mapping(warrant.get("authority_boundary"))) == _edge_authority(expected_positive), f"edge_warrant_authority_mismatch:{edge_id}")

    class_counts = {
        warrant_class: sum(row.get("warrant_class") == warrant_class for row in warrants)
        for warrant_class in EXPECTED_CLASS_COUNTS
    }
    positive = [row for row in warrants if row.get("positive_support_counting") is True]
    boundary = [row for row in warrants if row.get("positive_support_counting") is False]
    _error(errors, class_counts == EXPECTED_CLASS_COUNTS, "warrant_class_count_mismatch")
    _error(errors, len(positive) == 9, "positive_support_edge_count_mismatch")
    _error(
        errors,
        len(boundary) == 2
        and {row.get("edge_id") for row in boundary}
        == {"MOF123-TYPED-EDGE-0006", "MOF123-TYPED-EDGE-0009"}
        and all(row.get("warrant_class") == "BOUNDARY_RELATION_WARRANT" for row in boundary)
        and all(_mapping(row.get("authority_boundary")).get("positive_support_allowed") is False for row in boundary),
        "boundary_warrant_count_or_polarity_mismatch",
    )

    typed_deferred = {str(row.get("deferred_id")): row for row in _jsonl(typed_package / "deferred-no-edge-readback.jsonl")}
    review_deferred = {str(row.get("deferred_id")): row for row in _jsonl(review_package / "deferred-warrant-gaps.jsonl")}
    deferred_by_id = {str(row.get("deferred_id")): row for row in deferred}
    _error(
        errors,
        len(deferred) == 3
        and set(deferred_by_id) == set(typed_deferred) == set(review_deferred) == EXPECTED_DEFERRED_IDS,
        "deferred_ineligible_identity_roster_mismatch",
    )
    for deferred_id, item in deferred_by_id.items():
        typed = _mapping(typed_deferred.get(deferred_id))
        review = _mapping(review_deferred.get(deferred_id))
        _error(
            errors,
            item.get("review_item_id") == typed.get("review_item_id") == review.get("review_item_id")
            and item.get("node_id") == typed.get("node_id") == review.get("node_id")
            and item.get("external_source_id") == typed.get("external_source_id") == review.get("external_source_id")
            and item.get("reason") == review.get("reason")
            and item.get("future_activation_condition") == typed.get("future_activation_condition")
            and item.get("status") == "DEFERRED_INELIGIBLE_NO_TYPED_EDGE_NO_WARRANT"
            and item.get("warrant_review_eligible") is False
            and all(item.get(key) is False for key in (
                "positive_support", "full_node_claim_supported", "typed_edge_created",
                "external_source_warrant_granted", "edge_warrant_granted",
                "standalone_claim_warrant_granted", "node_warrant_changed",
                "node_status_changed", "brittleness_recalculated", "fault_statuses_changed",
                "fault_closed",
            )),
            f"deferred_ineligible_binding_mismatch:{deferred_id}",
        )
        _error(
            errors,
            _mapping(item.get("typed_edge_readback_binding"))
            == {
                "path": f"{TYPED_PACKAGE_RELATIVE}/deferred-no-edge-readback.jsonl",
                "sha256": EXPECTED_PARENT_HASHES[f"{TYPED_PACKAGE_RELATIVE}/deferred-no-edge-readback.jsonl"],
                "deferred_id": deferred_id,
            }
            and _mapping(item.get("warrant_review_binding"))
            == {
                "path": f"{REVIEW_PACKAGE_RELATIVE}/deferred-warrant-gaps.jsonl",
                "sha256": EXPECTED_PARENT_HASHES[f"{REVIEW_PACKAGE_RELATIVE}/deferred-warrant-gaps.jsonl"],
                "deferred_id": deferred_id,
            },
            f"deferred_parent_binding_mismatch:{deferred_id}",
        )

    summaries_by_fragment = {str(row.get("claim_fragment_id")): row for row in summaries}
    _error(
        errors,
        len(summaries) == 11 and set(summaries_by_fragment) == EXPECTED_FRAGMENT_IDS,
        "claim_summary_identity_roster_mismatch",
    )
    for fragment_id, summary in summaries_by_fragment.items():
        fragment_warrants = [row for row in warrants if row.get("claim_fragment_id") == fragment_id]
        _error(
            errors,
            len(fragment_warrants) == 1
            and summary.get("edge_warrant_ids") == [fragment_warrants[0].get("warrant_id")]
            and summary.get("warrant_classes") == [fragment_warrants[0].get("warrant_class")]
            and summary.get("positive_support_edge_count") == int(fragment_warrants[0].get("positive_support_counting") is True)
            and summary.get("non_positive_boundary_count") == int(fragment_warrants[0].get("positive_support_counting") is False)
            and summary.get("external_source_warrant_status") == "NO_SOURCE_WIDE_WARRANT"
            and summary.get("standalone_claim_warrant_status") == "NO_STANDALONE_CLAIM_WARRANT_EDGE_SCOPE_ONLY"
            and summary.get("full_node_claim_supported") is False
            and bool(summary.get("remaining_gap"))
            and all(summary.get(key) is False for key in (
                "node_warrant_changed", "node_status_changed", "claim_graph_modified",
                "scores_changed", "brittleness_recalculated",
            )),
            f"claim_summary_count_or_authority_mismatch:{fragment_id}",
        )

    for name, obj in (("contract", contract), ("state", state), ("manifest", manifest), ("lock", lock)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("node_statuses"))) == EXPECTED_NODE_STATUSES, f"node_status_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    _error(errors, contract.get("fault_mapping_status") == state.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "fault_binding_inflation")
    _error(
        errors,
        lock.get("locked") is True
        and set(lock.get("warrant_ids", [])) == EXPECTED_WARRANT_IDS
        and set(lock.get("edge_ids", [])) == EXPECTED_EDGE_IDS
        and set(lock.get("deferred_ineligible_ids", [])) == EXPECTED_DEFERRED_IDS,
        "integration_lock_roster_mismatch",
    )

    _error(
        errors,
        len(faults) == 1
        and faults[0].get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED"
        and faults[0].get("edge_warrants_created") == 11
        and faults[0].get("positive_support_edge_warrants_created") == 9
        and faults[0].get("non_positive_boundary_warrants_created") == 2
        and faults[0].get("external_source_warrants_created") == 0
        and faults[0].get("standalone_claim_warrants_created") == 0
        and faults[0].get("node_warrant_changed") is False
        and faults[0].get("node_status_changed") is False
        and faults[0].get("brittleness_recalculated") is False
        and faults[0].get("status_change_authorized") is False
        and faults[0].get("fault_status_changed") is False
        and faults[0].get("fault_closed") is False
        and faults[0].get("next_gate") == NEXT_GATE,
        "fault_readback_boundary_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("edge_warrant_count_after") == 11
        and events[0].get("positive_support_edge_count_after") == 9
        and events[0].get("non_positive_boundary_count_after") == 2
        and events[0].get("deferred_ineligible_count_after") == 3
        and events[0].get("external_source_warrant_count_after") == 0
        and events[0].get("standalone_claim_warrant_count_after") == 0
        and events[0].get("full_node_claim_warrant_count_after") == 0
        and all(events[0].get(key) is False for key in (
            "node_warrant_changed", "node_status_changed", "claim_graph_modified",
            "scores_changed", "brittleness_recalculated", "fault_statuses_changed",
            "fault_closed", "monograph_edited", "scientific_result_created",
            "publication_authorized", "commit_created", "pushed",
        )),
        "resolution_event_mismatch",
    )
    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_MOF123_EDGE_WARRANT_INTEGRATION",
        "errors": sorted(set(errors)),
        "edge_warrant_count": len(warrants),
        "bounded_architecture_warrant_count": class_counts.get("BOUNDED_ARCHITECTURE_WARRANT", 0),
        "bounded_conceptual_warrant_count": class_counts.get("BOUNDED_CONCEPTUAL_WARRANT", 0),
        "bounded_method_warrant_count": class_counts.get("BOUNDED_METHOD_WARRANT", 0),
        "bounded_empirical_warrant_count": class_counts.get("BOUNDED_EMPIRICAL_WARRANT", 0),
        "boundary_relation_warrant_count": class_counts.get("BOUNDARY_RELATION_WARRANT", 0),
        "positive_support_edge_count": len(positive),
        "non_positive_boundary_count": len(boundary),
        "deferred_ineligible_count": len(deferred),
        "external_source_warrant_count": 0,
        "standalone_claim_warrant_count": 0,
        "full_node_claim_warrant_count": 0,
        "node_warrant_change_count": 0,
        "node_status_change_count": 0,
        "claim_graph_modified": False,
        "score_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status_change_count": 0,
        "fault_closure_count": 0,
        "monograph_edited": False,
        "next_gate": NEXT_GATE,
    }


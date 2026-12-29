"""Validate the accepted MOF-family edge-warrant review decision."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_mof123_edge_warrant_review import (
    EXPECTED_EDGE_IDS,
    EXPECTED_REVIEW_IDS,
    EXPECTED_WARRANT_CLASS_COUNTS,
    sha256_file,
    validate_critical_band_mof123_edge_warrant_review,
)


STATUS = "MOF123_EDGE_WARRANT_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_WARRANT_INTEGRATION_ARTIFACT"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-decision-mof-1-mof-2-mof-3-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1"
)

EXPECTED_PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/warrant-review-contract.json":
        "b90c5ab6f7539cde855e2f14cc5b6ddf5ab8e166f1a18f27fb209b6847e42cc9",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/review.lock.json":
        "2d90c30c1c5fcf7d65f727ef3225ec54e7a19dc4fdb3d16ff812c4fcf1c511a6",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "2e979b4831e81aa55878086b5f9a70c9f8006aa3c53cad3385a308077ad52de7",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/decision-record.schema.json":
        "ede6c5d7f84d5bb1d08168949183b64d627a5fa88f3c3edaca12c58fbd5d579d",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/decision-record.template.json":
        "90119530fb07ad5ffab473ab615182df0e2d60d7ef2f07285b3875caf3cc54e9",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/warrant-review-register.jsonl":
        "f6cdbc7a60741b9ac2f14e153833c8a73582886097130a7f91ca6fa8ae782893",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/review-checklist.md":
        "6ef029164c84de95409ddb7bfdfa9d9c8a8c8330e422164fbbf66f6f30544628",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/deferred-warrant-gaps.jsonl":
        "cf290c3f6915129f4d0918ae94d5245ed817f2a4d5c2c74164699dd428a8f795",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/review-state.json":
        "3bd6fc3924add12497990593914b121e881c0893aa48a93de7aeaa9f48ba448b",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/fault-routing-readback.jsonl":
        "1e9e3b0cf481c677a94092de7d5555e3657e8454c0e59a6791e133ed6471e65d",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "938be7b9600e41402ab888d4aedaebfd7affab89a4d087c7da80e00ab65d132b",
    "reviewer-instruction.md": "120a69df4a3228a5e525839b953a5b72dd5830dfb96cf9704c486ed07f7b7930",
    "decision-record.json": "4e6ffdddcdc24da5100a038f1b0c6a46586c5570d1d5822a16dc13a4446a5983",
    "decision-state.json": "bb55c7827ed7829d65c3335db00ab438638062541c4e90ea421054d1762a2893",
    "decision-summary.md": "7a063e4829c0f7698cddf5dd7677019a1fe2b6166ad1e6b7ffb628067d250ef4",
}
MANIFEST_SHA256 = "2e77afb4c4c20d8f1e3910592b948ef91c48fe5a902f411b2dd561959e35f9d9"
LOCK_SHA256 = "a863e942aa2a7cb25708c26db78e4b02fe6bb0b09dbcdfd444ca980264fac740"
REVIEWED_AT = "2026-08-28T04:35:54-05:00"
EXPECTED_COUNTS = {
    "review_items": 11,
    "accepted_items": 11,
    "accepted_bounded_architecture_warrants": 2,
    "accepted_bounded_conceptual_warrants": 1,
    "accepted_bounded_method_warrants": 3,
    "accepted_bounded_empirical_warrants": 3,
    "accepted_boundary_relation_warrants": 2,
    "accepted_positive_support_relations": 9,
    "accepted_non_positive_boundary_relations": 2,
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
    "human_edge_warrant_review_completed": True,
    "all_review_items_accepted_as_proposed": True,
    "eligible_for_separate_warrant_integration": True,
    "warrant_integration_executed": False,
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
    if key
    not in {
        "human_edge_warrant_review_completed",
        "all_review_items_accepted_as_proposed",
        "eligible_for_separate_warrant_integration",
        "warrant_integration_executed",
    }
}
PROHIBITED_PATHS = {
    "external-source-warrants.jsonl",
    "edge-warrants.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "node-status-changes.jsonl",
    "claim-graph-mutation.json",
    "score-changes.jsonl",
    "brittleness-recalculation.json",
    "fault-status-changes.jsonl",
    "fault-closures.jsonl",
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


def validate_critical_band_mof123_edge_warrant_review_decision(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate review completion while proving that warrant integration did not occur."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "decision.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    actual = {path.name for path in package_dir.iterdir() if path.is_file()} if package_dir.is_dir() else set()
    _error(errors, actual == required, "package_file_roster_mismatch")
    if any(error.startswith("missing_file:") for error in errors):
        return {
            "valid": False,
            "status": "INVALID_MOF123_EDGE_WARRANT_REVIEW_DECISION",
            "errors": sorted(set(errors)),
        }

    review_package = repo_root / REVIEW_PACKAGE_RELATIVE
    parent_result = validate_critical_band_mof123_edge_warrant_review(review_package, repo_root)
    _error(
        errors,
        parent_result.get("valid") is True
        and parent_result.get("warrant_review_item_count") == 11
        and parent_result.get("pending_warrant_review_item_count") == 11
        and parent_result.get("edge_warrant_count") == 0,
        "parent_edge_warrant_review_invalid",
    )
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    decision = _object(package_dir / "decision-record.json")
    state = _object(package_dir / "decision-state.json")
    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "decision.lock.json")
    schema = _object(review_package / "decision-record.schema.json")
    register = _jsonl(review_package / "warrant-review-register.jsonl")
    deferred = _jsonl(review_package / "deferred-warrant-gaps.jsonl")

    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_decision_file_hash_mismatch:{name}")
    _error(errors, sha256_file(package_dir / "manifest.json") == MANIFEST_SHA256, "unexpected_manifest_hash")
    _error(errors, sha256_file(package_dir / "decision.lock.json") == LOCK_SHA256, "unexpected_decision_lock_hash")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_content_hash_roster_mismatch")
    _error(errors, dict(_mapping(lock.get("files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_content_hash_roster_mismatch")
    _error(errors, lock.get("manifest_sha256") == MANIFEST_SHA256, "lock_manifest_hash_mismatch")
    _error(errors, dict(_mapping(manifest.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, "manifest_parent_roster_mismatch")
    _error(errors, dict(_mapping(lock.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, "lock_parent_roster_mismatch")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    schema_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(decision))
    _error(errors, not schema_errors, "decision_record_schema_invalid")

    reviewer = _mapping(decision.get("reviewer"))
    attestation = _mapping(decision.get("attestation"))
    _error(
        errors,
        decision.get("record_status") == "REVIEW_COMPLETE"
        and decision.get("overall_disposition") == "ACCEPT_MOF123_EDGE_WARRANT_REVIEW"
        and reviewer == {"reviewer_id": "zac-nickens", "reviewed_at": REVIEWED_AT}
        and "all eleven recommendations exactly as proposed" in str(decision.get("overall_rationale")),
        "decision_identity_or_disposition_mismatch",
    )
    _error(
        errors,
        all(attestation.get(key) is True for key in (
            "all_eleven_items_reviewed",
            "positive_and_boundary_classes_kept_separate",
            "all_three_no_edge_sources_remain_ineligible",
            "mof1_full_typed_relation_withheld",
            "mof2_formula_equivalence_remains_unproven",
            "mof3_general_claim_and_proxy_gap_remain_unresolved",
            "downstream_gates_remain_closed",
        ))
        and "replying 'accepted'" in str(attestation.get("reviewer_signature")),
        "decision_attestation_mismatch",
    )
    _error(errors, dict(_mapping(decision.get("authority_boundary"))) == EXPECTED_DECISION_AUTHORITY, "decision_authority_boundary_mismatch")

    decisions = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in _sequence(decision.get("review_items"))
    }
    proposals = {str(item.get("warrant_review_id")): item for item in register}
    _error(
        errors,
        len(decisions) == 11
        and set(decisions) == EXPECTED_REVIEW_IDS
        and set(proposals) == EXPECTED_REVIEW_IDS,
        "review_item_identity_roster_mismatch",
    )
    _error(
        errors,
        {str(item.get("edge_id")) for item in decisions.values()} == EXPECTED_EDGE_IDS,
        "decision_edge_roster_mismatch",
    )
    for review_id in sorted(EXPECTED_REVIEW_IDS):
        proposal = _mapping(proposals.get(review_id))
        item = _mapping(decisions.get(review_id))
        proposed_class = str(proposal.get("proposed_warrant_class"))
        _error(
            errors,
            proposal.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("edge_id") == proposal.get("edge_id")
            and item.get("disposition") == "ACCEPT_PROPOSED"
            and proposed_class in str(item.get("notes"))
            and not item.get("change_requests"),
            f"accepted_review_item_mismatch:{review_id}",
        )

    class_counts = {
        warrant_class: sum(item.get("proposed_warrant_class") == warrant_class for item in register)
        for warrant_class in EXPECTED_WARRANT_CLASS_COUNTS
    }
    boundary = [item for item in register if item.get("proposed_warrant_class") == "BOUNDARY_RELATION_WARRANT"]
    _error(errors, class_counts == EXPECTED_WARRANT_CLASS_COUNTS, "accepted_warrant_class_count_mismatch")
    _error(
        errors,
        {item.get("warrant_review_id") for item in boundary}
        == {"MOF123-EWARRANT-REV-06", "MOF123-EWARRANT-REV-09"}
        and all(item.get("positive_support_counting") is False for item in boundary)
        and all("zero-positive-support boundary relation" in str(decisions[str(item["warrant_review_id"])].get("notes")) for item in boundary),
        "accepted_boundary_relation_count_or_polarity_mismatch",
    )
    _error(
        errors,
        len(deferred) == 3
        and {item.get("external_source_id") for item in deferred}
        == {"EXT-MOF1-KOCAK-2016", "EXT-MOF1-DAS-2019", "EXT-MOF2-KRIEGESKORTE-2008"}
        and all(item.get("warrant_review_eligible") is False for item in deferred)
        and all(item.get("edge_warrant_granted") is False for item in deferred),
        "deferred_ineligible_set_mismatch",
    )

    for name, obj in (("state", state), ("manifest", manifest), ("lock", lock)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("node_statuses"))) == EXPECTED_NODE_STATUSES, f"node_status_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    _error(errors, state.get("overall_disposition") == "ACCEPT_MOF123_EDGE_WARRANT_REVIEW", "state_disposition_mismatch")
    _error(errors, state.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "fault_binding_inflation")
    _error(errors, lock.get("overall_disposition") == "ACCEPT_MOF123_EDGE_WARRANT_REVIEW" and lock.get("locked") is True, "decision_lock_state_mismatch")

    evidence = _mapping(lock.get("review_evidence"))
    _error(
        errors,
        evidence
        == {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": "accepted",
            "interpreted_scope": "all eleven MOF edge-warrant review recommendations exactly as proposed",
            "reviewed_at": REVIEWED_AT,
            "all_eleven_items_reviewed": True,
        },
        "review_evidence_mismatch",
    )
    instruction = (package_dir / "reviewer-instruction.md").read_text(encoding="utf-8")
    summary = (package_dir / "decision-summary.md").read_text(encoding="utf-8")
    _error(errors, "> accepted" in instruction and "all eleven pending recommendations exactly as written" in instruction, "verbatim_instruction_or_scope_missing")
    _error(errors, "Nine recommendations remain narrowly positive" in summary, "positive_relation_summary_missing")
    _error(errors, "Two Grebe recommendations remain non-positive boundary warrants" in summary, "boundary_summary_missing")
    _error(errors, "Warrant integration remains a separate unexecuted gate" in summary, "integration_boundary_summary_missing")

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_MOF123_EDGE_WARRANT_REVIEW_DECISION",
        "errors": sorted(set(errors)),
        "review_item_count": len(decisions),
        "accepted_item_count": sum(item.get("disposition") == "ACCEPT_PROPOSED" for item in decisions.values()),
        "accepted_bounded_architecture_warrant_count": class_counts.get("BOUNDED_ARCHITECTURE_WARRANT", 0),
        "accepted_bounded_conceptual_warrant_count": class_counts.get("BOUNDED_CONCEPTUAL_WARRANT", 0),
        "accepted_bounded_method_warrant_count": class_counts.get("BOUNDED_METHOD_WARRANT", 0),
        "accepted_bounded_empirical_warrant_count": class_counts.get("BOUNDED_EMPIRICAL_WARRANT", 0),
        "accepted_boundary_relation_warrant_count": class_counts.get("BOUNDARY_RELATION_WARRANT", 0),
        "accepted_positive_support_count": sum(item.get("positive_support_counting") is True for item in register),
        "accepted_non_positive_boundary_count": len(boundary),
        "deferred_ineligible_count": len(deferred),
        "review_completed": True,
        "eligible_for_separate_warrant_integration": True,
        "warrant_integration_executed": False,
        "external_source_warrant_count": 0,
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "node_status_change_count": 0,
        "claim_graph_modified": False,
        "score_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status_change_count": 0,
        "fault_closure_count": 0,
        "monograph_edited": False,
        "commit_created": False,
        "pushed": False,
        "next_gate": NEXT_GATE,
    }

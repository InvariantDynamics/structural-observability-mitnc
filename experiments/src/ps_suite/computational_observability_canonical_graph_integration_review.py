"""Validate the pending COMPOBS-1 canonical graph-integration review."""

from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.computational_observability_node_warrant_brittleness_integration import (
    validate_computational_observability_node_warrant_brittleness_integration,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-review-v0.1"
)
INTEGRATION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-integration-v0.1"
)
ADJUDICATION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-adjudication-v0.1"
)
APPRAISAL_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-external-appraisal-v0.1"
)
TYPED_EDGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-integration-v0.1"
)
EDGE_WARRANT_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-integration-v0.1"
)
ARRAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
STATUS = "READY_FOR_HUMAN_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW_DECISION"
EXPECTED_OUTCOMES = [
    "ACCEPT_COMPOBS_1_CANONICAL_IDENTITY",
    "ADMIT_COMPOBS_1_AS_CONSTRAINED_T1_K1_RESEARCH_NODE_WITH_NO_NODE_WARRANT",
    "ADOPT_EXACT_RELATIONAL_BUDGET_INDEXED_DEFINITION_AND_NINE_BOUNDARIES",
    "IMPORT_SIXTEEN_INTERNAL_DECISION_ANCHORS_AS_LINEAGE_NOT_EXTERNAL_SUPPORT",
    "IMPORT_THIRTEEN_TYPED_EDGES_AND_EDGE_WARRANTS_WITH_SEVEN_POSITIVE_AND_SIX_NON_POSITIVE",
    "IMPORT_FOUR_BOUNDED_CLAIM_WARRANTS_AND_NINE_WITHHOLDINGS_RETAIN_NO_NODE_WARRANT",
    "CREATE_INITIAL_COMPOBS_1_BRITTLENESS_BASELINE_0_LOW_NO_PRIOR_DELTA",
    "REBUILD_AS_V0_5_ONLY_AFTER_ACCEPTANCE_KEEP_V0_4_FROZEN_NO_FAULT_MAPPING",
]
REVIEW_IDS = {f"COMPOBS-GRAPH-REV-{index:02d}" for index in range(1, 9)}
EXPECTED_PARENT_HASHES = {
    f"{INTEGRATION_RELATIVE}/manifest.json": "c188f2042aa847a52891b7ab253cd8772c1fbc19b0ee8a1a0639efbfabcb02e0",
    f"{INTEGRATION_RELATIVE}/integration.lock.json": "7ae6fc463721069b1463cadffb62f0c43d09ab0c667910720bf70012ac0c287a",
    f"{INTEGRATION_RELATIVE}/claim-warrant-status.jsonl": "8046045e8838cd381f37db21187be964b46e9c7c94bbe2dd4b476fdc7cf7e690",
    f"{INTEGRATION_RELATIVE}/node-warrant-status.jsonl": "5667dde8ecad883ae41874d4e98f5dca297c74937fe2db270cb31720e6b0d230",
    f"{INTEGRATION_RELATIVE}/brittleness-eligibility-state.json": "ff7ddb1a7fbc37d8e8ea19c613f5819fb248d3cad4ee8f9048fcf38f320c13d0",
    f"{INTEGRATION_RELATIVE}/non-positive-boundary-status.jsonl": "5ab4dd0e42f05d83e20549f36cf8c38144a2472d354acc86a3bd59254fd93167",
    f"{INTEGRATION_RELATIVE}/fault-routing-readback.json": "24060154ec369813b5fff553c567f9fc4416fa8170c42820837cdedac2fe1029",
    f"{ADJUDICATION_RELATIVE}/proposed-node.json": "bd3e710131b656830b39663f99384135fccc629392258680c0bc5c1f261df66c",
    f"{ADJUDICATION_RELATIVE}/exact-anchor-selection.jsonl": "b53424018d8ed531e6e39b53eaacbdf8b7caee4d3cb22de000860a31dfaaa991",
    f"{ADJUDICATION_RELATIVE}/claim-boundaries.jsonl": "ea5c22f4d1f41d65fb76d7d54d3592edc2bd8b581010b59fb2690dee60084338",
    f"{APPRAISAL_RELATIVE}/appraisal-state.json": "39a60bfa8d38f09c4e25f5dea1ec9cef7267c471abce8c7bd90d987bad3d0dac",
    f"{APPRAISAL_RELATIVE}/full-text-source-appraisals.jsonl": "874c936b524c25dbc58a53be366deced59150204975decdaf3f050bbb25beb40",
    f"{APPRAISAL_RELATIVE}/inherited-candidate-appraisals.jsonl": "0629ec55b5272c45c457b08d350ce05b0ce69a6cd21b79bc8d9ab38f8a2ab5d0",
    f"{APPRAISAL_RELATIVE}/role-coverage.jsonl": "e91d07972a48c53b1cc6f0ea716d5aa92f596faa19280a4190118be8bb6dce3b",
    f"{TYPED_EDGE_RELATIVE}/typed-source-edges.jsonl": "ce08e3a564a3584c7db2c9fda07660b3a7ef40159418bd95efbbe027d2db62dc",
    f"{EDGE_WARRANT_RELATIVE}/edge-warrants.jsonl": "3c8ead9e2e6cf7ecc8e7f6f2c34075e372b372a846e8a7fac66f25918bcee114",
    f"{ARRAY_RELATIVE}/manifest-v0.4.json": "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    f"{ARRAY_RELATIVE}/seed.lock.json": "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "3808cb358589588bf163c311ccebbeca8f6a47186b84a88174dd59495d4b33f1",
    f"{ARRAY_RELATIVE}/node-warrant-status.jsonl": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    f"{ARRAY_RELATIVE}/claim-warrant-status.jsonl": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "c3f1d2ef0637439c25a3248e326d9caf124d975368a8c39db6b055cd6e1bf57f",
    "review-contract.json": "6be28fef84f7888acc30b75bbc906ed69e755385566e9fb0fb45c8d4923e9bf8",
    "proposed-node.json": "db363f73f3d0aa8d3fa26056c367f2124f228aa5aa7e2be55e0c0e791e0cb635",
    "proposed-brittleness-baseline.json": "aa9f5c83c7ee9266dca9ca75a30fbba685ae85fdc6c58fa8eea1a898e044ad3d",
    "overlay-import-plan.json": "b5d64b18ccb1e147beb2cf756000cd96907eb91ad83c43f03d27c5b0d0eed07e",
    "boundary-preservation-readback.jsonl": "1a9474118177ed418270ed36abd48966417221dcb1f10525b5ebb437592ea2bd",
    "fault-routing-readback.json": "6b0653bb3352f2181b405b10d0728929c7e18314ed5e90dd3af2395de8189791",
    "graph-integration-proposals.jsonl": "5e0f4a370320690cc044e335e747d474b23b5c84a9a6aa9444b3f5ea902e2d9d",
    "decision-record.schema.json": "61f00d5853c0ed87be7e28e6a849aaeae464da08a3b843f4598a188bd57e877c",
    "decision-record.template.json": "5ebf5bc9398901dd6bda3c287ba4272701f0d2f2789b308aa7c4341b7c04137f",
    "review-checklist.md": "53590d3007398df19398f0c65d84d214e1d8513a170557cf5a1b3676a66f046a",
    "review-brief.md": "181ff08617df985ed71c77b7106103546809c3c9bf05c2ffd2ec323ba3840b4f",
    "review-state.json": "d33930a4f53147592c8d94ca3f4f9a275ba8155b66a1e3ff69df8b592fb09eb5",
    "resolution-events.jsonl": "2bff8593456add569d88b6e2bc332dd7629404815957ce8409ce2673cb955a56",
}
EXPECTED_MANIFEST_SHA256 = "1860d01379673c0da076315fd02ccda02ef3a5a370dabd802ebd7ddcb6be4c13"
EXPECTED_LOCK_SHA256 = "c649cd14979db62d3351dc93bd76e1ff6581e9de9209b48a1fe6338f769c091b"
EXPECTED_COUNTS = {
    "review_item_count": 8,
    "pending_review_item_count": 8,
    "recommended_accept_proposed_count": 8,
    "proposed_node_admission_count": 1,
    "proposed_internal_anchor_import_count": 16,
    "appraised_external_source_count": 25,
    "proposed_typed_edge_import_count": 13,
    "proposed_edge_warrant_import_count": 13,
    "proposed_bounded_claim_warrant_import_count": 4,
    "proposed_claim_warrant_withhold_import_count": 9,
    "proposed_node_warrant_grant_count": 0,
    "proposed_initial_brittleness_baseline_count": 1,
    "preserved_boundary_count": 9,
    "mapped_fault_count": 0,
    "graph_mutation_count": 0,
    "score_change_count": 0,
}
EXPECTED_AUTHORITY = {
    "parent_claim_warrant_integration_complete": True,
    "graph_integration_review_prepared": True,
    "human_graph_integration_review_completed": False,
    "canonical_node_admitted": False,
    "canonical_node_id_changed": False,
    "internal_anchors_imported": False,
    "typed_edges_imported": False,
    "edge_warrants_imported": False,
    "claim_warrant_overlay_imported": False,
    "node_warrant_changed": False,
    "brittleness_baseline_created": False,
    "score_changed": False,
    "claim_graph_modified": False,
    "base_array_seed_modified": False,
    "fault_mapping_created": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
PROHIBITED_PATHS = {
    "decision-record.json",
    "canonical-node.json",
    "claim-graph-spine-data.json",
    "node-brittleness.jsonl",
    "node-warrant-status.jsonl",
    "claim-warrant-status.jsonl",
    "epistemic-array-import-v0.5.jsonl",
    "epistemic-array-evidence-seed-v0.5.xlsx",
    "fault-status-changes.jsonl",
    "fault-closures.jsonl",
    "monograph-patch.md",
    "publication-package.json",
    "commit-receipt.json",
    "push-receipt.json",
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


def validate_computational_observability_canonical_graph_integration_review(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate the pending review while proving no graph admission occurred."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "review.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW", "errors": errors}

    parent = validate_computational_observability_node_warrant_brittleness_integration(
        repo_root / INTEGRATION_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        parent.get("valid") is True
        and parent.get("bounded_standalone_claim_warrant_grant_count") == 4
        and parent.get("standalone_claim_warrant_withhold_count") == 9
        and parent.get("node_warrant_withhold_count") == 1
        and parent.get("brittleness_deferral_count") == 1
        and parent.get("claim_graph_modified") is False,
        "parent_integration_invalid",
    )

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "review.lock.json")
    contract = _object(package_dir / "review-contract.json")
    state = _object(package_dir / "review-state.json")
    node = _object(package_dir / "proposed-node.json")
    baseline = _object(package_dir / "proposed-brittleness-baseline.json")
    overlay = _object(package_dir / "overlay-import-plan.json")
    boundaries = _jsonl(package_dir / "boundary-preservation-readback.jsonl")
    fault = _object(package_dir / "fault-routing-readback.json")
    proposals = _jsonl(package_dir / "graph-integration-proposals.jsonl")
    schema = _object(package_dir / "decision-record.schema.json")
    template = _object(package_dir / "decision-record.template.json")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(errors, sha256_file(package_dir / "manifest.json") == EXPECTED_MANIFEST_SHA256, "unexpected_manifest_hash")
    _error(errors, sha256_file(package_dir / "review.lock.json") == EXPECTED_LOCK_SHA256, "unexpected_review_lock_hash")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_review_hash_mismatch:{name}")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    _error(errors, dict(_mapping(lock.get("review_files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_file_roster_mismatch")
    _error(errors, lock.get("manifest_sha256") == EXPECTED_MANIFEST_SHA256, "lock_manifest_hash_mismatch")
    _error(errors, lock.get("locked") is True, "review_not_locked")

    for name, obj in (("manifest", manifest), ("contract", contract), ("state", state), ("lock", lock)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
    for name, obj, counts_key, authority_key in (
        ("manifest", manifest, "counts", "authority"),
        ("contract", contract, "review_counts", "authority_boundary"),
        ("state", state, "review_counts", "authority"),
        ("lock", lock, "counts", "authority"),
    ):
        _error(errors, dict(_mapping(obj.get(counts_key))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get(authority_key))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    for name, obj in (("manifest", manifest), ("contract", contract), ("lock", lock)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    decision_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(template))
    _error(errors, not decision_errors, "decision_template_schema_invalid")
    decision_items = template.get("review_items", [])
    _error(
        errors,
        template.get("record_status") == "PENDING_REVIEW"
        and template.get("reviewer") == {"reviewer_id": None, "reviewed_at": None}
        and template.get("overall_disposition") == "PENDING"
        and len(decision_items) == 8
        and {item.get("id") for item in decision_items} == REVIEW_IDS
        and all(item.get("disposition") == "PENDING" for item in decision_items)
        and all(value is False or value is None for value in _mapping(template.get("attestation")).values()),
        "decision_template_not_pending",
    )

    proposals_by_id = {str(item.get("review_item_id")): item for item in proposals}
    _error(errors, len(proposals) == 8 and set(proposals_by_id) == REVIEW_IDS, "proposal_roster_mismatch")
    ordered_outcomes = [proposals_by_id[f"COMPOBS-GRAPH-REV-{index:02d}"].get("proposed_outcome") for index in range(1, 9)]
    _error(errors, ordered_outcomes == EXPECTED_OUTCOMES, "proposal_outcome_roster_mismatch")
    _error(
        errors,
        all(
            item.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("review_status") == "PENDING"
            and item.get("graph_integration_applied") is False
            and item.get("score_changed") is False
            and item.get("fault_status_changed") is False
            for item in proposals
        ),
        "proposal_pending_boundary_mismatch",
    )
    _error(errors, lock.get("review_item_ids") == [f"COMPOBS-GRAPH-REV-{index:02d}" for index in range(1, 9)], "lock_review_roster_mismatch")
    _error(errors, lock.get("proposed_outcomes") == EXPECTED_OUTCOMES, "lock_outcome_roster_mismatch")

    source_node = _object(repo_root / ADJUDICATION_RELATIVE / "proposed-node.json")
    base_graph = _object(repo_root / ARRAY_RELATIVE / "claim-graph-spine-data.json")
    base_node_ids = {str(item.get("node_id")) for item in base_graph.get("nodes", [])}
    node_row = _mapping(node.get("canonical_node_row"))
    _error(
        errors,
        node.get("proposal_status") == "PENDING_HUMAN_CANONICAL_GRAPH_INTEGRATION_REVIEW"
        and node.get("source_node_id") == source_node.get("node_id") == "PROPOSED-COMPOBS-1"
        and node.get("canonical_node_id") == node_row.get("node_id") == "COMPOBS-1"
        and "PROPOSED-COMPOBS-1" not in base_node_ids
        and "COMPOBS-1" not in base_node_ids
        and node_row.get("title") == source_node.get("title")
        and node_row.get("claim_type") == source_node.get("claim_type")
        and node_row.get("family") == source_node.get("family") == "COMPOBS"
        and node_row.get("priority_tier") == "T1 - kill-gate support"
        and node_row.get("review_stream") == "K1 - recoverability"
        and node.get("exact_claim") == source_node.get("exact_claim")
        and node.get("formal_signature") == source_node.get("formal_signature")
        and node.get("negative_rule") == source_node.get("negative_rule")
        and node.get("node_warrant_status") == "NO_NODE_WARRANT"
        and node.get("claim_graph_modified") is False,
        "proposed_node_binding_mismatch",
    )

    anchors = _jsonl(repo_root / ADJUDICATION_RELATIVE / "exact-anchor-selection.jsonl")
    appraisals = _jsonl(repo_root / APPRAISAL_RELATIVE / "full-text-source-appraisals.jsonl")
    inherited = _jsonl(repo_root / APPRAISAL_RELATIVE / "inherited-candidate-appraisals.jsonl")
    roles = _jsonl(repo_root / APPRAISAL_RELATIVE / "role-coverage.jsonl")
    typed_edges = _jsonl(repo_root / TYPED_EDGE_RELATIVE / "typed-source-edges.jsonl")
    warrants = _jsonl(repo_root / EDGE_WARRANT_RELATIVE / "edge-warrants.jsonl")
    claims = _jsonl(repo_root / INTEGRATION_RELATIVE / "claim-warrant-status.jsonl")
    inputs = _mapping(baseline.get("calculation_inputs"))
    components = _mapping(baseline.get("proposed_initial_components"))
    _error(
        errors,
        baseline.get("proposal_status") == "PENDING_HUMAN_REVIEW_NOT_APPLIED"
        and baseline.get("source_node_id") == "PROPOSED-COMPOBS-1"
        and baseline.get("canonical_node_id") == "COMPOBS-1"
        and baseline.get("node_present_in_base_seed") is False
        and baseline.get("prior_score") is None
        and baseline.get("prior_band") is None
        and set(components) == {
            "internal_grounding_gap", "citation_resolution_gap", "direct_external_gap",
            "method_gap", "rival_gap", "role_diversity_gap", "candidate_volume_gap",
            "inherited_provenance_gap",
        }
        and all(value == 0 for value in components.values())
        and sum(components.values()) == baseline.get("proposed_initial_score") == 0
        and baseline.get("proposed_initial_band") == "Low"
        and baseline.get("score_change") is None
        and baseline.get("node_warrant_granted") is False
        and baseline.get("brittleness_baseline_created") is False
        and "does not mean" in str(baseline.get("interpretation_boundary")),
        "proposed_baseline_boundary_mismatch",
    )
    _error(
        errors,
        inputs
        == {
            "selected_exact_internal_anchor_count": len(anchors),
            "distinct_internal_source_count": len({item.get("source_id") for item in anchors}),
            "verified_inherited_citation_identity_count": sum(item.get("identity_status") == "PRIMARY_IDENTITY_VERIFIED" for item in inherited),
            "appraised_external_source_count": len(appraisals),
            "appraisal_role_count": len(roles),
            "typed_edge_count": len(typed_edges),
            "edge_warrant_count": len(warrants),
            "positive_edge_warrant_count": sum(item.get("positive_support_counting") is True for item in warrants),
            "bounded_method_warrant_count": sum(item.get("warrant_class") == "BOUNDED_METHOD_WARRANT" for item in warrants),
            "non_positive_boundary_warrant_count": sum(item.get("positive_support_counting") is False for item in warrants),
        },
        "baseline_input_count_mismatch",
    )
    _error(errors, Counter(item.get("claim_warrant_granted") for item in claims) == Counter({False: 9, True: 4}), "claim_warrant_input_mismatch")

    imports = _mapping(overlay.get("imports"))
    preserved = _mapping(overlay.get("preserved_counts"))
    frozen = _mapping(overlay.get("frozen_base"))
    _error(
        errors,
        overlay.get("plan_status") == "PENDING_HUMAN_REVIEW_NOT_APPLIED"
        and overlay.get("base_seed_version") == "v0.4"
        and overlay.get("proposed_seed_version") == "v0.5"
        and overlay.get("canonical_node_id") == "COMPOBS-1"
        and imports
        == {
            "canonical_node_rows": 1,
            "internal_decision_anchors": 16,
            "appraised_external_sources": 25,
            "typed_external_edges": 13,
            "external_edge_warrants": 13,
            "bounded_standalone_claim_warrants": 4,
            "standalone_claim_warrant_withholdings": 9,
            "node_warrant_withholdings": 1,
            "initial_brittleness_baselines": 1,
            "boundary_records": 9,
            "fault_bindings": 0,
        }
        and preserved == {"positive_edge_warrants": 7, "non_positive_boundary_warrants": 6, "node_warrant_grants": 0, "fault_status_changes": 0, "fault_closures": 0}
        and frozen == {"v0_4_node_count": 174, "v0_4_edge_count": 496, "v0_4_modified_by_review": False},
        "overlay_import_plan_mismatch",
    )

    source_boundaries = {item["boundary_id"]: item for item in _jsonl(repo_root / ADJUDICATION_RELATIVE / "claim-boundaries.jsonl")}
    review_boundaries = {str(item.get("boundary_id")): item for item in boundaries}
    _error(errors, len(boundaries) == 9 and set(review_boundaries) == set(source_boundaries), "boundary_roster_mismatch")
    for boundary_id, source in source_boundaries.items():
        review = _mapping(review_boundaries.get(boundary_id))
        _error(
            errors,
            all(review.get(key) == value for key, value in source.items())
            and review.get("canonical_node_id_if_admitted") == "COMPOBS-1"
            and review.get("review_recommendation") == "PRESERVE_EXACTLY"
            and review.get("review_status") == "PENDING"
            and review.get("graph_integration_applied") is False,
            f"boundary_binding_mismatch:{boundary_id}",
        )
    _error(
        errors,
        fault.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED"
        and fault.get("mapped_fault_ids") == []
        and fault.get("mapped_fault_count") == 0
        and fault.get("fault_status_change_count") == 0
        and fault.get("fault_closure_count") == 0
        and fault.get("review_status") == "PENDING",
        "fault_boundary_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("pending_review_item_count") == 8
        and events[0].get("canonical_node_admitted") is False
        and events[0].get("brittleness_baseline_created") is False
        and events[0].get("claim_graph_modified") is False
        and events[0].get("base_array_seed_modified") is False
        and events[0].get("fault_status_change_count") == 0,
        "review_event_mismatch",
    )

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "review_item_count": len(proposals),
        "pending_review_item_count": sum(item.get("review_status") == "PENDING" for item in proposals),
        "proposed_canonical_node_id": node.get("canonical_node_id"),
        "proposed_node_admission_count": 1,
        "proposed_initial_brittleness_score": baseline.get("proposed_initial_score"),
        "proposed_initial_brittleness_band": baseline.get("proposed_initial_band"),
        "proposed_node_warrant_grant_count": 0,
        "proposed_bounded_claim_warrant_import_count": 4,
        "proposed_claim_warrant_withhold_import_count": 9,
        "preserved_non_positive_boundary_count": 6,
        "mapped_fault_count": 0,
        "claim_graph_modified": False,
        "base_array_seed_modified": False,
        "score_changed": False,
    }

#!/usr/bin/env python3
"""Build the accepted COMPOBS-1 v0.5 canonical integration overlay."""

from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = ROOT / "projects" / "structural-observability-theory" / "research-monograph"
DECISION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-review-decision-v0.1"
)
REVIEW_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-review-v0.1"
)
ADJUDICATION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-adjudication-v0.1"
)
RECOVERY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-reducibility-equivalence-internal-source-recovery-v0.1"
)
APPRAISAL_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-external-appraisal-v0.1"
)
TYPED_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-integration-v0.1"
)
EDGE_WARRANT_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-integration-v0.1"
)
CLAIM_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-integration-v0.1"
)
ARRAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-v0.1"
)
PACKAGE = ROOT / PACKAGE_RELATIVE

PACKAGE_ID = "computational-observability-canonical-graph-integration-v0.1"
STATUS = "COMPOBS_1_V0_5_CANONICAL_INTEGRATION_OVERLAY_BUILT_SEED_NOT_REBUILT"
NEXT_GATE = "BUILD_EPISTEMIC_ARRAY_EVIDENCE_SEED_V0_5"
INTEGRATED_AT = "2026-08-27T16:01:15-05:00"
PARENT_HASHES = {
    f"{DECISION_RELATIVE}/manifest.json": "2f5efbeacfe04eb5d561619fb9735dca5fc6f66a5f58ccbf1fb70368ee867862",
    f"{DECISION_RELATIVE}/decision.lock.json": "393f56c0e837c156d76d7a6c424ee63963eb0039c1b12608dc04311c1597ed09",
    f"{DECISION_RELATIVE}/decision-record.json": "bf4f10dd87cb516fd7dd38a7d59b21c1ec9d56f00e746e75502d1252a5eeceb3",
    f"{REVIEW_RELATIVE}/proposed-node.json": "db363f73f3d0aa8d3fa26056c367f2124f228aa5aa7e2be55e0c0e791e0cb635",
    f"{REVIEW_RELATIVE}/proposed-brittleness-baseline.json": "aa9f5c83c7ee9266dca9ca75a30fbba685ae85fdc6c58fa8eea1a898e044ad3d",
    f"{REVIEW_RELATIVE}/overlay-import-plan.json": "b5d64b18ccb1e147beb2cf756000cd96907eb91ad83c43f03d27c5b0d0eed07e",
    f"{REVIEW_RELATIVE}/boundary-preservation-readback.jsonl": "1a9474118177ed418270ed36abd48966417221dcb1f10525b5ebb437592ea2bd",
    f"{REVIEW_RELATIVE}/fault-routing-readback.json": "6b0653bb3352f2181b405b10d0728929c7e18314ed5e90dd3af2395de8189791",
    f"{ADJUDICATION_RELATIVE}/exact-anchor-selection.jsonl": "b53424018d8ed531e6e39b53eaacbdf8b7caee4d3cb22de000860a31dfaaa991",
    f"{RECOVERY_RELATIVE}/source-bindings.jsonl": "a72a99358c70a4b5f9c3b94d877771adb6f89759e50377dda6d80d49ecd103af",
    f"{APPRAISAL_RELATIVE}/source-registry.jsonl": "00fe5699139667b4371debe9d29d629561c16732bb02c5d8d6ed9fc48d54b5c2",
    f"{APPRAISAL_RELATIVE}/full-text-source-appraisals.jsonl": "874c936b524c25dbc58a53be366deced59150204975decdaf3f050bbb25beb40",
    f"{APPRAISAL_RELATIVE}/inherited-candidate-appraisals.jsonl": "0629ec55b5272c45c457b08d350ce05b0ce69a6cd21b79bc8d9ab38f8a2ab5d0",
    f"{APPRAISAL_RELATIVE}/role-coverage.jsonl": "e91d07972a48c53b1cc6f0ea716d5aa92f596faa19280a4190118be8bb6dce3b",
    f"{APPRAISAL_RELATIVE}/source-excerpts.jsonl": "2044b08619b0ceb58ad715750461c08a288422641933627f1c0bd43c053d24fb",
    f"{TYPED_RELATIVE}/typed-source-edges.jsonl": "ce08e3a564a3584c7db2c9fda07660b3a7ef40159418bd95efbbe027d2db62dc",
    f"{EDGE_WARRANT_RELATIVE}/edge-warrants.jsonl": "3c8ead9e2e6cf7ecc8e7f6f2c34075e372b372a846e8a7fac66f25918bcee114",
    f"{CLAIM_RELATIVE}/claim-warrant-status.jsonl": "8046045e8838cd381f37db21187be964b46e9c7c94bbe2dd4b476fdc7cf7e690",
    f"{CLAIM_RELATIVE}/node-warrant-status.jsonl": "5667dde8ecad883ae41874d4e98f5dca297c74937fe2db270cb31720e6b0d230",
    f"{ARRAY_RELATIVE}/manifest-v0.4.json": "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    f"{ARRAY_RELATIVE}/seed.lock.json": "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "3808cb358589588bf163c311ccebbeca8f6a47186b84a88174dd59495d4b33f1",
    f"{ARRAY_RELATIVE}/node-external-coverage.jsonl": "c3015ce7756fda2147bf19db90404d9d923d123c6f9eefe192a8e1f8d8e889a3",
    f"{ARRAY_RELATIVE}/epistemic-array-import-v0.4.jsonl": "7789796619283240947a3d1ce356b335c69784be870224d9b7e5a9036f9b7e87",
}
COUNTS = {
    "accepted_review_item_count": 8,
    "canonical_node_row_count": 1,
    "internal_source_binding_count": 8,
    "internal_decision_anchor_count": 16,
    "external_source_count": 25,
    "external_source_appraisal_count": 25,
    "inherited_citation_provenance_count": 20,
    "appraisal_role_count": 8,
    "source_excerpt_count": 15,
    "typed_edge_count": 13,
    "edge_warrant_count": 13,
    "positive_edge_warrant_count": 7,
    "non_positive_boundary_warrant_count": 6,
    "claim_warrant_status_count": 13,
    "bounded_claim_warrant_grant_count": 4,
    "claim_warrant_withholding_count": 9,
    "node_warrant_status_count": 1,
    "node_warrant_grant_count": 0,
    "initial_brittleness_baseline_count": 1,
    "semantic_boundary_count": 9,
    "fault_binding_count": 0,
    "base_v0_4_node_count": 174,
    "base_v0_4_edge_count": 496,
    "base_v0_4_mutation_count": 0,
    "claim_graph_mutation_count": 0,
    "score_change_count": 0,
    "fault_status_change_count": 0,
    "fault_closure_count": 0,
}
AUTHORITY = {
    "human_review_completed_by_parent": True,
    "canonical_integration_overlay_built": True,
    "eligible_for_v0_5_seed_rebuild": True,
    "overlay_integration_executed": True,
    "canonical_node_row_materialized": True,
    "internal_lineage_imported": True,
    "external_appraisals_imported": True,
    "typed_edges_imported": True,
    "edge_warrants_imported": True,
    "claim_warrant_overlay_imported": True,
    "node_warrant_withheld": True,
    "initial_brittleness_baseline_materialized": True,
    "canonical_node_admitted_in_released_seed": False,
    "v0_5_seed_built": False,
    "node_warrant_changed": False,
    "score_changed": False,
    "claim_graph_modified": False,
    "base_v0_4_seed_modified": False,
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


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise RuntimeError(f"expected object: {path}")
    return value


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise RuntimeError(f"expected object line: {path}")
            rows.append(value)
    return rows


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )


def canonicalize_node_row(row: dict[str, Any]) -> dict[str, Any]:
    result = dict(row)
    result.update(
        {
            "disposition": "Accepted constrained admission pending v0.5 seed rebuild",
            "review_status": "Human graph-integration review accepted",
            "array_status": "Materialized in accepted v0.5 integration overlay; absent from frozen v0.4 seed",
        }
    )
    return result


def canonicalize_row(row: dict[str, Any], status: str) -> dict[str, Any]:
    result = dict(row)
    if result.get("node_id") == "PROPOSED-COMPOBS-1":
        result["source_node_id"] = result["node_id"]
        result["node_id"] = "COMPOBS-1"
    else:
        result["canonical_node_id"] = "COMPOBS-1"
        result["source_node_id"] = "PROPOSED-COMPOBS-1"
    result["canonical_integration_status"] = status
    return result


def brittleness_schema() -> dict[str, Any]:
    components = {
        name: {"const": 0}
        for name in (
            "internal_grounding_gap",
            "citation_resolution_gap",
            "direct_external_gap",
            "method_gap",
            "rival_gap",
            "role_diversity_gap",
            "candidate_volume_gap",
            "inherited_provenance_gap",
        )
    }
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:computational-observability:v0.5-brittleness-overlay:v0.1",
        "type": "object",
        "additionalProperties": False,
        "required": [
            "overlay_id", "record_version", "node_id", "source_node_id", "base_seed_version",
            "target_seed_version", "base_node_present", "prior_score", "prior_band",
            "initial_components", "initial_score", "initial_band", "score_change",
            "calculation_inputs", "calculation_assumption", "residual_gaps_outside_score",
            "node_warrant_granted", "interpretation_boundary", "baseline_materialized_in_overlay",
            "present_in_released_v0_5_seed", "score_changed",
        ],
        "properties": {
            "overlay_id": {"const": "COMPOBS-V05-BRITTLE-BASELINE-0001"},
            "record_version": {"const": "computational-observability-v0.5-brittleness-overlay.v0.1"},
            "node_id": {"const": "COMPOBS-1"},
            "source_node_id": {"const": "PROPOSED-COMPOBS-1"},
            "base_seed_version": {"const": "v0.4"},
            "target_seed_version": {"const": "v0.5"},
            "base_node_present": {"const": False},
            "prior_score": {"type": "null"},
            "prior_band": {"type": "null"},
            "initial_components": {
                "type": "object", "additionalProperties": False,
                "required": list(components), "properties": components,
            },
            "initial_score": {"const": 0},
            "initial_band": {"const": "Low"},
            "score_change": {"type": "null"},
            "calculation_inputs": {"type": "object"},
            "calculation_assumption": {"type": "string", "minLength": 1},
            "residual_gaps_outside_score": {"type": "array", "minItems": 5, "items": {"type": "string"}},
            "node_warrant_granted": {"const": False},
            "interpretation_boundary": {"type": "string", "minLength": 1},
            "baseline_materialized_in_overlay": {"const": True},
            "present_in_released_v0_5_seed": {"const": False},
            "score_changed": {"const": False},
        },
    }


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    decision = read_json(ROOT / DECISION_RELATIVE / "decision-record.json")
    if decision.get("overall_disposition") != "ACCEPT_COMPOBS_1_GRAPH_INTEGRATION_REVIEW":
        raise RuntimeError("graph-integration review is not accepted")
    if any(item.get("disposition") != "ACCEPT_PROPOSED" for item in decision.get("review_items", [])):
        raise RuntimeError("not all graph-integration review items were accepted")

    proposal = read_json(ROOT / REVIEW_RELATIVE / "proposed-node.json")
    baseline_source = read_json(ROOT / REVIEW_RELATIVE / "proposed-brittleness-baseline.json")
    base_graph = read_json(ROOT / ARRAY_RELATIVE / "claim-graph-spine-data.json")
    if len(base_graph["nodes"]) != 174 or len(base_graph["edges"]) != 496:
        raise RuntimeError("unexpected frozen v0.4 graph shape")
    if any(row.get("node_id") == "COMPOBS-1" for row in base_graph["nodes"]):
        raise RuntimeError("COMPOBS-1 unexpectedly present in frozen v0.4")

    canonical_node = {
        "record_version": "computational-observability-canonical-node-overlay.v0.1",
        "source_node_id": proposal["source_node_id"],
        "canonical_node_id": proposal["canonical_node_id"],
        "node_row": canonicalize_node_row(proposal["canonical_node_row"]),
        "exact_claim": proposal["exact_claim"],
        "formal_signature": proposal["formal_signature"],
        "positive_candidate_rule": proposal["positive_candidate_rule"],
        "negative_rule": proposal["negative_rule"],
        "nearest_existing_node_ids": proposal["nearest_existing_node_ids"],
        "context_only_node_ids": proposal["context_only_node_ids"],
        "not_claimed": proposal["not_claimed"],
        "node_warrant_status": "NO_NODE_WARRANT",
        "integration_status": "CANONICAL_NODE_ROW_MATERIALIZED_FOR_V0_5_SEED_REBUILD",
        "present_in_frozen_v0_4": False,
        "present_in_released_v0_5": False,
        "claim_graph_modified": False,
    }

    source_anchors = read_jsonl(ROOT / ADJUDICATION_RELATIVE / "exact-anchor-selection.jsonl")
    anchors = [
        canonicalize_row(row, "IMPORTED_AS_INTERNAL_LINEAGE_NOT_EXTERNAL_SUPPORT")
        for row in source_anchors
    ]
    selected_source_ids = {row["source_id"] for row in source_anchors}
    internal_sources = [
        {**row, "canonical_node_id": "COMPOBS-1", "integration_status": "BOUND_TO_IMPORTED_INTERNAL_LINEAGE"}
        for row in read_jsonl(ROOT / RECOVERY_RELATIVE / "source-bindings.jsonl")
        if row.get("source_id") in selected_source_ids
    ]
    internal_sources.sort(key=lambda row: row["source_id"])

    external_sources = [
        canonicalize_row(row, "IMPORTED_AS_APPRAISED_EXTERNAL_CANDIDATE")
        for row in read_jsonl(ROOT / APPRAISAL_RELATIVE / "source-registry.jsonl")
    ]
    external_appraisals = [
        canonicalize_row(row, "IMPORTED_FULL_TEXT_APPRAISAL")
        for row in read_jsonl(ROOT / APPRAISAL_RELATIVE / "full-text-source-appraisals.jsonl")
    ]
    inherited = [
        canonicalize_row(row, "IMPORTED_AS_INHERITED_IDENTITY_PROVENANCE")
        for row in read_jsonl(ROOT / APPRAISAL_RELATIVE / "inherited-candidate-appraisals.jsonl")
    ]
    roles = [
        canonicalize_row(row, "IMPORTED_AS_APPRAISAL_ROLE_COVERAGE")
        for row in read_jsonl(ROOT / APPRAISAL_RELATIVE / "role-coverage.jsonl")
    ]
    excerpts = [
        canonicalize_row(row, "IMPORTED_AS_LOCATOR_ANCHOR_NOT_STANDALONE_SUPPORT")
        for row in read_jsonl(ROOT / APPRAISAL_RELATIVE / "source-excerpts.jsonl")
    ]
    edges = [
        canonicalize_row(row, "IMPORTED_TYPED_EDGE_WITH_EXISTING_WARRANT_SCOPE")
        for row in read_jsonl(ROOT / TYPED_RELATIVE / "typed-source-edges.jsonl")
    ]
    warrants = [
        canonicalize_row(row, "IMPORTED_EXACT_RELATION_WARRANT")
        for row in read_jsonl(ROOT / EDGE_WARRANT_RELATIVE / "edge-warrants.jsonl")
    ]
    claims = [
        canonicalize_row(row, "IMPORTED_CLAIM_WARRANT_STATUS_WITH_V0_4_HISTORY_PRESERVED")
        for row in read_jsonl(ROOT / CLAIM_RELATIVE / "claim-warrant-status.jsonl")
    ]
    node_status_rows = read_jsonl(ROOT / CLAIM_RELATIVE / "node-warrant-status.jsonl")
    node_status = canonicalize_row(
        node_status_rows[0],
        "IMPORTED_NODE_WARRANT_WITHHOLDING_FOR_CANONICAL_NODE",
    )
    node_status.update(
        {
            "canonical_overlay_materialized": True,
            "present_in_released_v0_5_seed": False,
        }
    )
    boundaries = []
    for row in read_jsonl(ROOT / REVIEW_RELATIVE / "boundary-preservation-readback.jsonl"):
        item = dict(row)
        item.update(
            {
                "node_id": "COMPOBS-1",
                "source_node_id": "PROPOSED-COMPOBS-1",
                "integration_status": "IMPORTED_EXACTLY_INTO_V0_5_OVERLAY",
                "present_in_released_v0_5_seed": False,
            }
        )
        boundaries.append(item)

    brittleness = {
        "overlay_id": "COMPOBS-V05-BRITTLE-BASELINE-0001",
        "record_version": "computational-observability-v0.5-brittleness-overlay.v0.1",
        "node_id": "COMPOBS-1",
        "source_node_id": "PROPOSED-COMPOBS-1",
        "base_seed_version": "v0.4",
        "target_seed_version": "v0.5",
        "base_node_present": False,
        "prior_score": None,
        "prior_band": None,
        "initial_components": baseline_source["proposed_initial_components"],
        "initial_score": baseline_source["proposed_initial_score"],
        "initial_band": baseline_source["proposed_initial_band"],
        "score_change": None,
        "calculation_inputs": baseline_source["calculation_inputs"],
        "calculation_assumption": baseline_source["calculation_assumption"],
        "residual_gaps_outside_score": baseline_source["residual_gaps_outside_score"],
        "node_warrant_granted": False,
        "interpretation_boundary": baseline_source["interpretation_boundary"],
        "baseline_materialized_in_overlay": True,
        "present_in_released_v0_5_seed": False,
        "score_changed": False,
    }

    actual_counts = {
        "accepted_review_item_count": len(decision["review_items"]),
        "canonical_node_row_count": 1,
        "internal_source_binding_count": len(internal_sources),
        "internal_decision_anchor_count": len(anchors),
        "external_source_count": len(external_sources),
        "external_source_appraisal_count": len(external_appraisals),
        "inherited_citation_provenance_count": len(inherited),
        "appraisal_role_count": len(roles),
        "source_excerpt_count": len(excerpts),
        "typed_edge_count": len(edges),
        "edge_warrant_count": len(warrants),
        "positive_edge_warrant_count": sum(row["positive_support_counting"] is True for row in warrants),
        "non_positive_boundary_warrant_count": sum(row["positive_support_counting"] is False for row in warrants),
        "claim_warrant_status_count": len(claims),
        "bounded_claim_warrant_grant_count": sum(row["claim_warrant_granted"] is True for row in claims),
        "claim_warrant_withholding_count": sum(row["claim_warrant_granted"] is False for row in claims),
        "node_warrant_status_count": 1,
        "node_warrant_grant_count": int(node_status["node_warrant_granted"]),
        "initial_brittleness_baseline_count": 1,
        "semantic_boundary_count": len(boundaries),
        "fault_binding_count": 0,
        "base_v0_4_node_count": len(base_graph["nodes"]),
        "base_v0_4_edge_count": len(base_graph["edges"]),
        "base_v0_4_mutation_count": 0,
        "claim_graph_mutation_count": 0,
        "score_change_count": 0,
        "fault_status_change_count": 0,
        "fault_closure_count": 0,
    }
    if actual_counts != COUNTS:
        raise RuntimeError(f"integration count mismatch: {actual_counts}")
    if Counter(row["warrant_class"] for row in warrants)["BOUNDED_METHOD_WARRANT"] != 2:
        raise RuntimeError("method warrant count mismatch")

    fault = read_json(ROOT / REVIEW_RELATIVE / "fault-routing-readback.json")
    fault.update(
        {
            "review_status": "ACCEPTED_AS_PROPOSED",
            "integration_status": "PRESERVED_NO_DIRECT_FAULT_BINDING",
            "canonical_node_id": "COMPOBS-1",
            "fault_status_change_count": 0,
            "fault_closure_count": 0,
        }
    )
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "integrated_at": INTEGRATED_AT,
        "base_seed_version": "v0.4",
        "target_seed_version": "v0.5",
        "canonical_node_id": "COMPOBS-1",
        "counts": COUNTS,
        "brittleness_baseline": {
            "score": 0,
            "band": "Low",
            "prior_score": None,
            "score_change": None,
            "node_warrant_granted": False,
        },
        "base_v0_4": {
            "node_count": 174,
            "edge_count": 496,
            "modified": False,
        },
        "authority": AUTHORITY,
    }
    contract = {
        "artifact": f"{PACKAGE_ID}-contract",
        "integrated_at": INTEGRATED_AT,
        "status": STATUS,
        "objective": "Materialize the eight accepted COMPOBS-1 recommendations as an import-ready v0.5 sidecar while preserving the frozen v0.4 seed and every claim, warrant, score, fault, scientific, publication, action, commit, and push boundary.",
        "parent_hashes": PARENT_HASHES,
        "integration_rules": [
            "Use COMPOBS-1 as the future canonical identity and retain PROPOSED-COMPOBS-1 as immutable source lineage.",
            "Materialize one constrained T1/K1 research node without granting a node warrant.",
            "Preserve the exact relational and budget-indexed definition and all nine semantic boundaries.",
            "Import sixteen internal anchors only as internal lineage, not external support.",
            "Preserve thirteen typed relations and relation warrants with seven positive and six non-positive polarities unchanged.",
            "Preserve four bounded claim warrants, nine claim withholdings, and the composite-node withholding.",
            "Materialize an initial zero Low evidence-chain-completeness baseline with no prior delta; do not interpret it as truth or validity.",
            "Do not rewrite v0.4 or create the full v0.5 seed, workbook, release archive, graph, fault mapping, monograph patch, scientific result, authority, commit, or push.",
        ],
        "counts": COUNTS,
        "authority_boundary": AUTHORITY,
        "next_gate": NEXT_GATE,
    }

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "canonical-node.json", canonical_node)
    write_jsonl(PACKAGE / "internal-source-bindings.jsonl", internal_sources)
    write_jsonl(PACKAGE / "internal-decision-anchors.jsonl", anchors)
    write_jsonl(PACKAGE / "external-source-registry.jsonl", external_sources)
    write_jsonl(PACKAGE / "external-source-appraisals.jsonl", external_appraisals)
    write_jsonl(PACKAGE / "inherited-citation-provenance.jsonl", inherited)
    write_jsonl(PACKAGE / "appraisal-role-coverage.jsonl", roles)
    write_jsonl(PACKAGE / "source-excerpts.jsonl", excerpts)
    write_jsonl(PACKAGE / "typed-source-edges.jsonl", edges)
    write_jsonl(PACKAGE / "edge-warrants.jsonl", warrants)
    write_jsonl(PACKAGE / "claim-warrant-status.jsonl", claims)
    write_jsonl(PACKAGE / "node-warrant-status.jsonl", [node_status])
    write_json(PACKAGE / "node-brittleness-overlay.schema.json", brittleness_schema())
    write_jsonl(PACKAGE / "node-brittleness-overlay.jsonl", [brittleness])
    write_jsonl(PACKAGE / "semantic-boundaries.jsonl", boundaries)
    write_json(PACKAGE / "fault-routing-readback.json", fault)
    write_json(PACKAGE / "array-overlay-state.json", state)
    write_json(PACKAGE / "integration-contract.json", contract)

    import_records: list[dict[str, Any]] = []
    additions = [
        ("combops_canonical_node", [canonical_node], "canonical_node_id"),
        ("combops_internal_source", internal_sources, "source_id"),
        ("combops_internal_anchor", anchors, "anchor_id"),
        ("combops_external_source", external_sources, "source_id"),
        ("combops_external_source_appraisal", external_appraisals, "source_id"),
        ("combops_inherited_citation_provenance", inherited, "appraisal_id"),
        ("combops_appraisal_role", roles, "review_role_id"),
        ("combops_source_excerpt", excerpts, "excerpt_id"),
        ("combops_typed_external_edge", edges, "edge_id"),
        ("combops_external_edge_warrant", warrants, "warrant_id"),
        ("combops_claim_warrant_status", claims, "claim_id"),
        ("combops_node_warrant_status", [node_status], "node_id"),
        ("combops_initial_brittleness_baseline", [brittleness], "overlay_id"),
        ("combops_semantic_boundary", boundaries, "boundary_id"),
    ]
    for record_type, rows, key in additions:
        for row in rows:
            import_records.append({"record_type": record_type, "record_id": row[key], "payload": row})
    import_records.append(
        {
            "record_type": "protocol",
            "record_id": "COMPOBS-V05-INTEGRATION-PROTOCOL",
            "payload": {
                "base_seed_version": "v0.4",
                "target_seed_version": "v0.5",
                "canonical_node_id": "COMPOBS-1",
                "claim_boundary": "The overlay is import-ready but the full v0.5 seed is not built. NO_NODE_WARRANT remains.",
                "score_boundary": "Zero Low measures populated evidence-chain buckets, not truth or validity.",
                "next_gate": NEXT_GATE,
            },
        }
    )
    write_jsonl(PACKAGE / "epistemic-array-overlay-import-v0.5.jsonl", import_records)
    event = {
        "event_id": "COMPOBS-V05-INTEGRATION-EVENT-0001",
        "event_type": "ACCEPTED_CANONICAL_GRAPH_REVIEW_MATERIALIZED_AS_V0_5_OVERLAY",
        "occurred_at": INTEGRATED_AT,
        "canonical_node_id": "COMPOBS-1",
        "import_record_count": len(import_records),
        "node_warrant_granted": False,
        "initial_brittleness_score": 0,
        "initial_brittleness_band": "Low",
        "v0_5_seed_built": False,
        "claim_graph_modified": False,
        "base_v0_4_seed_modified": False,
        "fault_status_change_count": 0,
        "next_gate": NEXT_GATE,
    }
    write_jsonl(PACKAGE / "resolution-events.jsonl", [event])

    readme = f"""# COMPOBS-1 Canonical Graph Integration v0.1

This package materializes the eight accepted COMPOBS-1 graph-integration recommendations as a deterministic, import-ready overlay for a future Epistemic Array v0.5 rebuild.

It contains one canonical `COMPOBS-1` node row, sixteen internal lineage anchors, twenty-five appraised external sources, thirteen typed relations and exact relation warrants, four bounded claim warrants, nine claim-warrant withholdings, one node-warrant withholding, nine semantic boundaries, and an initial `0 / Low` evidence-chain-completeness baseline.

The score is not a truth or validity judgment, and the claim and relation warrants do not compose into a node warrant. `NO_NODE_WARRANT` remains.

The frozen v0.4 seed and claim graph are unchanged. This package does not build the v0.5 workbook or release archive, change a fault, edit the monograph, create a scientific result, grant authority, authorize publication, create a commit, or push anything.

The next gate is `{NEXT_GATE}`.
"""
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    content_names = [
        "README.md",
        "integration-contract.json",
        "canonical-node.json",
        "internal-source-bindings.jsonl",
        "internal-decision-anchors.jsonl",
        "external-source-registry.jsonl",
        "external-source-appraisals.jsonl",
        "inherited-citation-provenance.jsonl",
        "appraisal-role-coverage.jsonl",
        "source-excerpts.jsonl",
        "typed-source-edges.jsonl",
        "edge-warrants.jsonl",
        "claim-warrant-status.jsonl",
        "node-warrant-status.jsonl",
        "node-brittleness-overlay.schema.json",
        "node-brittleness-overlay.jsonl",
        "semantic-boundaries.jsonl",
        "fault-routing-readback.json",
        "array-overlay-state.json",
        "epistemic-array-overlay-import-v0.5.jsonl",
        "resolution-events.jsonl",
    ]
    content_hashes = {name: sha256(PACKAGE / name) for name in content_names}
    manifest = {
        "package_id": PACKAGE_ID,
        "generated_at": INTEGRATED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "files": content_hashes,
        "counts": {**COUNTS, "overlay_import_record_count": len(import_records)},
        "authority": AUTHORITY,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "package_id": PACKAGE_ID,
        "locked_at": INTEGRATED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "parent_hashes": PARENT_HASHES,
        "integration_files_sha256": content_hashes,
        "counts": manifest["counts"],
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "integration.lock.json", lock)


if __name__ == "__main__":
    build()

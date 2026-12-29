#!/usr/bin/env python3
"""Build the accepted MOF claim, node-status, and brittleness overlay."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = Path("projects/structural-observability-theory/research-monograph")
PACKAGE_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-integration-mof-1-mof-2-mof-3-v0.1"
DECISION_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-review-decision-mof-1-mof-2-mof-3-v0.1"
REVIEW_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-review-mof-1-mof-2-mof-3-v0.1"
EDGE_RELATIVE = MONOGRAPH / "critical-band-typed-source-edge-warrant-integration-mof-1-mof-2-mof-3-v0.1"
ARRAY_RELATIVE = MONOGRAPH / "epistemic-array-evidence-seed-v0.5/artifacts"
PACKAGE = ROOT / PACKAGE_RELATIVE
DECISION = ROOT / DECISION_RELATIVE
REVIEW = ROOT / REVIEW_RELATIVE
EDGE = ROOT / EDGE_RELATIVE
ARRAY = ROOT / ARRAY_RELATIVE

PACKAGE_ID = "critical-band-node-warrant-brittleness-integration-mof-1-mof-2-mof-3-v0.1"
STATUS = "MOF_1_MOF_2_MOF_3_BOUNDED_CLAIM_WARRANTS_AND_BRITTLENESS_OVERLAY_INTEGRATED_NODES_WITHHELD"
NEXT_GATE = "REBUILD_EPISTEMIC_ARRAY_SEED_V0_6_FROM_APPROVED_MOF123_OVERLAY"
INTEGRATED_AT = "2026-08-28T10:12:50-05:00"
NODE_IDS = ("MOF-1", "MOF-2", "MOF-3")
GRANTED_FRAGMENT_IDS = {
    "MOF1-FRAGMENT-01", "MOF1-FRAGMENT-02",
    "MOF2-FRAGMENT-01", "MOF2-FRAGMENT-02", "MOF2-FRAGMENT-03",
    "MOF3-FRAGMENT-01", "MOF3-FRAGMENT-02", "MOF3-FRAGMENT-04", "MOF3-FRAGMENT-05",
}
BOUNDARY_FRAGMENT_IDS = {"MOF2-FRAGMENT-04", "MOF3-FRAGMENT-03"}
CLAIM_WARRANT_IDS = {fragment_id: f"MOF123-CLAIM-WARRANT-{index:04d}" for index, fragment_id in enumerate(sorted(GRANTED_FRAGMENT_IDS), start=1)}
PARENT_HASHES = {
    f"{DECISION_RELATIVE}/manifest.json": "cc6780411f43b5007cf209f87523b13f9b70ab5943a1866f397ca38f6b4fcb57",
    f"{DECISION_RELATIVE}/decision.lock.json": "32272c07fce89c4d43f912cd841d769be9dcacf7e3d6886f1ef39ce779c0bb78",
    f"{DECISION_RELATIVE}/decision-record.json": "5f2d043054eada28577b75f0c03574db0caf8b8e261ccf6eb3c37cb3d3a8d622",
    f"{DECISION_RELATIVE}/decision-state.json": "90928ca1886ccdae20693470454a5042ad8753b628931855789fec8b200c0404",
    f"{REVIEW_RELATIVE}/node-warrant-review-register.jsonl": "6b5d26043f90f3f23e81793c9301909c89ba8ab7cf8cf257fce9d0d62cfe353a",
    f"{REVIEW_RELATIVE}/brittleness-recalculation-proposals.jsonl": "88089b715252b7503eccf369404d99f5582c0e757c4e2c0fe762db3ddb67e7b8",
    f"{REVIEW_RELATIVE}/fault-routing-readback.jsonl": "5a961afef5fd640937414a48bb9593877664420df8b88200d2a1ba4cd7869b91",
    f"{EDGE_RELATIVE}/edge-warrants.jsonl": "e378af0143e1f8a682220099ebf26b4a5ff9258564e081bd81a3ab1d3d973f4a",
    f"{EDGE_RELATIVE}/deferred-no-edge-readback.jsonl": "67d0e711b542062edfbadd046ea8987deb492baa5fbcb088ee98fef38554eb2a",
    f"{ARRAY_RELATIVE}/manifest-v0.5.json": "d064b2b8337d4416d7d3d28f423853b5f138c48c0192060a3bd9b12e75e9c84c",
    f"{ARRAY_RELATIVE}/seed.lock.json": "fe7a8affb53e8509cf5e381960c06cca87e5f7e054dcea0b766ecc67b57fcfad",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "cb004f64bb50b737154d5240dd8baee24dbe01feecc4c71be83870d413511dfc",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "36ff848ede25389d5be5d548e6886c8a983c5feec4b8343d9de093a1e2f4d7fb",
    f"{ARRAY_RELATIVE}/claim-warrant-status.jsonl": "588435501be05d432f6624ef48061652cb84d1c20772202f9d37f6bea17b1d45",
    f"{ARRAY_RELATIVE}/node-warrant-status.jsonl": "06471bc14d016ccd94bfab4c6ffe9cad2dac2ff1a24f8cb694037caad61071a1",
}
COUNTS = {
    "review_item_count": 17, "claim_fragment_count": 11,
    "bounded_standalone_claim_warrant_grant_count": 9,
    "standalone_claim_warrant_withhold_count": 2,
    "node_warrant_withhold_count": 3,
    "edge_warrant_preserved_count": 11,
    "positive_edge_warrant_preserved_count": 9,
    "non_positive_boundary_preserved_count": 2,
    "deferred_no_edge_source_preserved_count": 3,
    "brittleness_recalculation_count": 3,
    "score_overlay_change_count": 3,
    "fault_status_change_count": 0, "fault_closure_count": 0,
}
AUTHORITY = {
    "human_review_completed_by_parent": True,
    "claim_warrant_overlay_integrated": True,
    "nine_bounded_standalone_claim_warrants_granted": True,
    "two_non_positive_claim_warrants_withheld": True,
    "three_node_warrants_withheld": True,
    "brittleness_overlay_integrated": True,
    "three_brittleness_scores_recalculated_in_overlay": True,
    "edge_warrants_preserved": True,
    "non_positive_boundaries_preserved": True,
    "deferred_no_edge_sources_preserved": True,
    "external_source_warrant_changed": False,
    "node_warrant_granted": False,
    "claim_graph_modified": False,
    "base_array_seed_modified": False,
    "base_claim_warrant_register_modified": False,
    "base_node_warrant_register_modified": False,
    "base_brittleness_register_modified": False,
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
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows), encoding="utf-8")


def claim_schema() -> dict[str, Any]:
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:mof123:claim-warrant-status:v0.1",
        "type": "object", "additionalProperties": False,
        "required": ["record_version", "claim_id", "claim_warrant_id", "node_id", "exact_claim", "status", "decision_item_id", "decision_disposition", "edge_warrant_ids", "warrant_classes", "positive_edge_warrant_count", "boundary_edge_warrant_count", "claim_warrant_granted", "warrant_scope", "source_assumptions_binding", "source_bindings", "remaining_gap", "prohibited_inferences", "rejection_conditions", "brittleness_effect", "node_warrant_changed", "claim_graph_modified"],
        "properties": {
            "record_version": {"const": "mof123-claim-warrant-status.v0.1"},
            "claim_id": {"type": "string", "pattern": "^MOF[123]-FRAGMENT-[0-9]{2}$"},
            "claim_warrant_id": {"type": ["string", "null"], "pattern": "^MOF123-CLAIM-WARRANT-[0-9]{4}$"},
            "node_id": {"enum": list(NODE_IDS)}, "exact_claim": {"type": "string", "minLength": 1},
            "status": {"enum": ["GRANT_BOUNDED_STANDALONE_CLAIM_WARRANT_RETAIN_SOURCE_LIMITS", "WITHHOLD_STANDALONE_CLAIM_WARRANT_RETAIN_NON_POSITIVE_BOUNDARY"]},
            "decision_item_id": {"type": "string", "pattern": "^MOF123-NWB-REV-[0-9]{2}$"},
            "decision_disposition": {"const": "ACCEPT_PROPOSED"},
            "edge_warrant_ids": {"type": "array", "minItems": 1, "uniqueItems": True, "items": {"type": "string", "pattern": "^MOF123-EDGE-WARRANT-[0-9]{4}$"}},
            "warrant_classes": {"type": "array", "minItems": 1, "uniqueItems": True, "items": {"type": "string"}},
            "positive_edge_warrant_count": {"type": "integer", "minimum": 0}, "boundary_edge_warrant_count": {"type": "integer", "minimum": 0},
            "claim_warrant_granted": {"type": "boolean"}, "warrant_scope": {"type": ["string", "null"]}, "source_assumptions_binding": {"type": "boolean"},
            "source_bindings": {"type": "array", "minItems": 1, "items": {"type": "object"}},
            "remaining_gap": {"type": "string", "minLength": 1},
            "prohibited_inferences": {"type": "array", "minItems": 1, "items": {"type": "string"}},
            "rejection_conditions": {"type": "array", "minItems": 1, "items": {"type": "string"}},
            "brittleness_effect": {"type": "string"}, "node_warrant_changed": {"const": False}, "claim_graph_modified": {"const": False},
        },
    }


def brittleness_schema() -> dict[str, Any]:
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:mof123:node-brittleness-overlay:v0.1",
        "type": "object", "additionalProperties": False,
        "required": ["overlay_id", "node_id", "base_seed_version", "base_score", "base_band", "base_components", "recalculated_score", "recalculated_band", "recalculated_components", "score_change", "decision_item_id", "decision_binding", "evidence_inputs", "exact_primary_internal_anchor_ids", "recalculation_assumption", "brittleness_recalculated", "node_warrant_granted", "base_brittleness_register_modified", "interpretation_boundary"],
        "properties": {
            "overlay_id": {"type": "string"}, "node_id": {"enum": list(NODE_IDS)},
            "base_seed_version": {"const": "v0.5"}, "base_score": {"type": "integer"}, "base_band": {"type": "string"}, "base_components": {"type": "object"},
            "recalculated_score": {"type": "integer"}, "recalculated_band": {"type": "string"}, "recalculated_components": {"type": "object"}, "score_change": {"type": "integer"},
            "decision_item_id": {"type": "string"}, "decision_binding": {"type": "object"}, "evidence_inputs": {"type": "object"},
            "exact_primary_internal_anchor_ids": {"type": "array", "minItems": 1, "items": {"type": "string"}}, "recalculation_assumption": {"type": "string"},
            "anchor_status": {"type": "string", "minLength": 1},
            "brittleness_recalculated": {"const": True}, "node_warrant_granted": {"const": False}, "base_brittleness_register_modified": {"const": False},
            "interpretation_boundary": {"type": "string"},
        },
    }


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    decisions = {row["id"]: row for row in read_json(DECISION / "decision-record.json")["review_items"]}
    review_rows = read_jsonl(REVIEW / "node-warrant-review-register.jsonl")
    proposals = {row["node_id"]: row for row in read_jsonl(REVIEW / "brittleness-recalculation-proposals.jsonl")}
    edges = {row["warrant_id"]: row for row in read_jsonl(EDGE / "edge-warrants.jsonl")}
    deferred = read_jsonl(EDGE / "deferred-no-edge-readback.jsonl")
    if len(decisions) != 17 or len(review_rows) != 14 or len(proposals) != 3 or len(edges) != 11 or len(deferred) != 3:
        raise RuntimeError("unexpected MOF integration parent roster")

    claim_reviews = [row for row in review_rows if row["review_item_type"] == "STANDALONE_CLAIM_WARRANT"]
    node_reviews = [row for row in review_rows if row["review_item_type"] == "NODE_WARRANT"]
    claim_rows: list[dict[str, Any]] = []
    for review in claim_reviews:
        claim_id = review["claim_fragment_id"]
        grant = claim_id in GRANTED_FRAGMENT_IDS
        if grant != bool(review["bounded_standalone_claim_warrant_proposed"]):
            raise RuntimeError(f"claim grant roster mismatch: {claim_id}")
        bound_edges = [edges[warrant_id] for warrant_id in review["edge_warrant_ids"]]
        claim_rows.append({
            "record_version": "mof123-claim-warrant-status.v0.1", "claim_id": claim_id,
            "claim_warrant_id": CLAIM_WARRANT_IDS.get(claim_id), "node_id": review["node_id"], "exact_claim": review["exact_claim"],
            "status": review["proposed_outcome"], "decision_item_id": review["review_item_id"],
            "decision_disposition": decisions[review["review_item_id"]]["disposition"],
            "edge_warrant_ids": review["edge_warrant_ids"], "warrant_classes": review["warrant_classes"],
            "positive_edge_warrant_count": review["positive_edge_warrant_count"], "boundary_edge_warrant_count": review["boundary_edge_warrant_count"],
            "claim_warrant_granted": grant, "warrant_scope": review["exact_claim"] if grant else None, "source_assumptions_binding": grant,
            "source_bindings": [{"edge_warrant_id": edge["warrant_id"], "external_source_id": edge["external_source_id"], "source_excerpt_id": edge["source_excerpt_id"], "source_locator": edge["source_locator"], "source_citation": edge["source_citation"], "scope_statement": edge["scope_statement"], "limitation": edge["limitation"]} for edge in bound_edges],
            "remaining_gap": review["remaining_gap"],
            "prohibited_inferences": sorted({item for edge in bound_edges for item in edge["prohibited_inferences"]}),
            "rejection_conditions": sorted({item for edge in bound_edges for item in edge["rejection_conditions"]}),
            "brittleness_effect": "CONTRIBUTES_TO_INTEGRATED_NODE_EVIDENCE_CHAIN_AND_STANDALONE_WARRANT" if grant else "LIMITATION_COVERAGE_ONLY_ZERO_POSITIVE_SUPPORT",
            "node_warrant_changed": False, "claim_graph_modified": False,
        })
    claim_rows.sort(key=lambda row: row["claim_id"])

    node_rows: list[dict[str, Any]] = []
    for review in node_reviews:
        node_id = review["node_id"]
        node_claims = [row for row in claim_rows if row["node_id"] == node_id]
        evidence_stage = {"MOF-1": "E0; partial E1/E2 remains bounded-system implementation only", "MOF-2": "E0; multiple constructions remain ununified", "MOF-3": "General claim E0; task-specific method and empirical precedents only"}[node_id]
        node_rows.append({
            "node_id": node_id, "node_title": review["node_title"], "exact_node_claim": review["exact_node_claim"],
            "status": review["proposed_outcome"], "decision_item_id": review["review_item_id"], "decision_disposition": decisions[review["review_item_id"]]["disposition"],
            "claim_ids": review["claim_fragment_ids"], "edge_warrant_ids": review["edge_warrant_ids"],
            "edge_warrant_count": review["edge_warrant_count"], "positive_edge_warrant_count": review["positive_edge_warrant_count"], "boundary_edge_warrant_count": review["boundary_edge_warrant_count"],
            "standalone_claim_warrant_count": sum(row["claim_warrant_granted"] for row in node_claims),
            "standalone_claim_warrant_withheld_count": sum(not row["claim_warrant_granted"] for row in node_claims),
            "node_warrant_granted": False,
            "noncomposition_boundary": f"{sum(row['claim_warrant_granted'] for row in node_claims)} bounded standalone claim warrants do not compose into authority for the complete {node_id} node.",
            "evidence_stage_after": evidence_stage, "exact_primary_internal_anchor_ids": review["exact_primary_internal_anchor_ids"],
            "remaining_gap": review["remaining_gap"], "brittleness_overlay_id": f"MOF123-BRITTLE-OVERLAY-{node_id}",
            "fault_routes": [], "claim_graph_modified": False,
        })
    node_rows.sort(key=lambda row: row["node_id"])

    overlay_rows: list[dict[str, Any]] = []
    for node_id in NODE_IDS:
        proposal = proposals[node_id]
        overlay_rows.append({
            "overlay_id": f"MOF123-BRITTLE-OVERLAY-{node_id}", "node_id": node_id, "base_seed_version": "v0.5",
            "base_score": proposal["raw_score"], "base_band": proposal["raw_band"], "base_components": proposal["raw_components"],
            "recalculated_score": proposal["proposed_score"], "recalculated_band": proposal["proposed_band"], "recalculated_components": proposal["proposed_components"], "score_change": proposal["score_change"],
            "decision_item_id": proposal["review_item_id"],
            "decision_binding": {"path": f"{DECISION_RELATIVE}/decision-record.json", "sha256": PARENT_HASHES[f"{DECISION_RELATIVE}/decision-record.json"], "disposition": decisions[proposal["review_item_id"]]["disposition"]},
            "evidence_inputs": proposal["new_evidence_inputs"],
            "exact_primary_internal_anchor_ids": next(row["exact_primary_internal_anchor_ids"] for row in node_rows if row["node_id"] == node_id),
            "anchor_status": "EXACT_PRIMARY_INTERNAL_GROUNDING_ACCEPTED_CITATION_UNRESOLVED",
            "recalculation_assumption": proposal["recalculation_assumption"],
            "brittleness_recalculated": True, "node_warrant_granted": False, "base_brittleness_register_modified": False,
            "interpretation_boundary": proposal["interpretation_boundary"],
        })

    boundary_rows = [{
        "boundary_status_id": f"MOF123-NONPOS-{index:04d}", "claim_id": row["claim_id"], "node_id": row["node_id"], "edge_warrant_id": row["edge_warrant_ids"][0],
        "status": "PRESERVED_NON_POSITIVE_BOUNDARY_ZERO_POSITIVE_SUPPORT", "positive_support_counting": False,
        "claim_warrant_granted": False, "node_warrant_granted": False, "claim_graph_modified": False,
    } for index, row in enumerate((row for row in claim_rows if row["claim_id"] in BOUNDARY_FRAGMENT_IDS), start=1)]

    fault_rows = read_jsonl(REVIEW / "fault-routing-readback.jsonl")
    fault_rows[0] = {**fault_rows[0], "integration_overlay_effect": "Nine bounded claim warrants and three brittleness recalculations are integrated in a sidecar, while no direct fault binding, status change, or closure is created.", "brittleness_overlay_integrated": True, "fault_status_changed": False, "fault_closed": False, "base_seed_effect": "UNCHANGED_V0_5", "next_gate": NEXT_GATE}
    event = {
        "event_id": "MOF123-NWB-INTEGRATION-EVENT-0001", "occurred_at": INTEGRATED_AT,
        "event_type": "ACCEPTED_CLAIM_NODE_STATUS_AND_BRITTLENESS_OVERLAY_INTEGRATED",
        "bounded_standalone_claim_warrant_grant_count_after": 9, "standalone_claim_warrant_withhold_count_after": 2,
        "node_warrant_grant_count_after": 0, "brittleness_recalculation_count_after": 3,
        "base_array_seed_modified": False, "claim_graph_modified": False, "fault_status_change_count": 0,
        "scientific_result_created": False,
    }

    contract = {
        "artifact": f"{PACKAGE_ID}-contract", "integrated_at": INTEGRATED_AT, "status": STATUS, "next_gate": NEXT_GATE,
        "objective": "Integrate nine accepted bounded standalone claim warrants, two non-positive claim withholdings, three node-warrant withholdings, and three evidence-chain brittleness recalculations as a separate overlay without rewriting the frozen v0.5 seed.",
        "parent_hashes": PARENT_HASHES,
        "integration_rules": [
            "Only the nine accepted positive source-specific fragments receive standalone claim warrants.",
            "Every claim warrant retains its exact source scope, assumptions, limitation, prohibited inferences, and rejection conditions.",
            "MOF2-FRAGMENT-04 and MOF3-FRAGMENT-03 remain non-positive boundaries with zero positive support and no claim warrant.",
            "All three whole-node warrants remain withheld; bounded claim warrants do not compose into node authority.",
            "The three recalculated scores exist only in this overlay; the frozen v0.5 brittleness register remains byte-identical.",
            "Lower brittleness records more complete evidence chains and does not establish truth, construct validity, scientific validation, readiness, safety, authority, or fault closure.",
            "The complete MOF-1 typing and measurement gaps, MOF-2 construction-equivalence gap, and MOF-3 operationalization and E2-proxy gaps remain open.",
            "The three no-edge sources remain reading-list-only and warrant-ineligible.",
            "No graph, base array, fault, monograph, publication, commit, or push mutation is created.",
        ],
        "integrated_counts": COUNTS, "authority_boundary": AUTHORITY,
    }
    state = {
        "package_id": PACKAGE_ID, "generated_at": INTEGRATED_AT, "status": STATUS, "next_gate": NEXT_GATE,
        "base_array_seed_version": "v0.5", "overlay_version": "v0.1",
        "granted_claim_warrant_ids": [CLAIM_WARRANT_IDS[key] for key in sorted(GRANTED_FRAGMENT_IDS)],
        "granted_claim_fragment_ids": sorted(GRANTED_FRAGMENT_IDS),
        "withheld_boundary_fragment_ids": sorted(BOUNDARY_FRAGMENT_IDS),
        "node_warrant_statuses": {row["node_id"]: row["status"] for row in node_rows},
        "recalculated_scores": {row["node_id"]: {"score": row["recalculated_score"], "band": row["recalculated_band"]} for row in overlay_rows},
        "counts": COUNTS, "authority": AUTHORITY,
    }
    readme = f"""# MOF-1 / MOF-2 / MOF-3 Claim, Node-Status, and Brittleness Integration v0.1

This package integrates the seventeen accepted review decisions as a versioned sidecar overlay.

- Nine exact source-bounded standalone claim warrants are granted.
- Two non-positive boundaries remain zero-positive-support and unwarranted as standalone claims.
- The MOF-1, MOF-2, and MOF-3 whole-node warrants remain withheld.
- MOF-1 evidence-chain brittleness is recalculated from 90 Critical to 50 High.
- MOF-2 evidence-chain brittleness is recalculated from 75 Critical to 25 Medium.
- MOF-3 evidence-chain brittleness is recalculated from 97 Critical to 25 Medium.
- Three no-edge sources remain reading-list-only and warrant-ineligible.

The frozen v0.5 claim graph, claim-warrant register, node-warrant register, and brittleness register are not rewritten. This overlay is the approved input for a later v0.6 rebuild.

A lower brittleness score means fewer generic missing links in the evidence chain. It does not establish truth, construct validity, a whole-node warrant, scientific validation, operational readiness, safety, action authority, fault closure, or publication authority.

The next gate is `{NEXT_GATE}`.
"""

    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    write_json(PACKAGE / "integration-contract.json", contract)
    write_json(PACKAGE / "claim-warrant.schema.json", claim_schema())
    write_jsonl(PACKAGE / "claim-warrant-status.jsonl", claim_rows)
    write_jsonl(PACKAGE / "non-positive-boundary-status.jsonl", boundary_rows)
    write_jsonl(PACKAGE / "node-warrant-status.jsonl", node_rows)
    write_json(PACKAGE / "node-brittleness-overlay.schema.json", brittleness_schema())
    write_jsonl(PACKAGE / "node-brittleness-overlay.jsonl", overlay_rows)
    write_json(PACKAGE / "array-overlay-state.json", state)
    write_jsonl(PACKAGE / "fault-routing-readback.jsonl", fault_rows)
    write_jsonl(PACKAGE / "resolution-events.jsonl", [event])

    content_names = ["README.md", "integration-contract.json", "claim-warrant.schema.json", "claim-warrant-status.jsonl", "non-positive-boundary-status.jsonl", "node-warrant-status.jsonl", "node-brittleness-overlay.schema.json", "node-brittleness-overlay.jsonl", "array-overlay-state.json", "fault-routing-readback.jsonl", "resolution-events.jsonl"]
    hashes = {name: sha256(PACKAGE / name) for name in content_names}
    manifest = {"package_id": PACKAGE_ID, "generated_at": INTEGRATED_AT, "status": STATUS, "next_gate": NEXT_GATE, "scope": "Accepted MOF claim, node-status, boundary, and brittleness sidecar integration with frozen v0.5 base and no fault, graph, monograph, publication, commit, or push mutation.", "parent_hashes": PARENT_HASHES, "files": hashes, "counts": COUNTS, "authority": AUTHORITY}
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {"package_id": PACKAGE_ID, "locked_at": INTEGRATED_AT, "status": STATUS, "next_gate": NEXT_GATE, "manifest_sha256": sha256(PACKAGE / "manifest.json"), "parent_hashes": PARENT_HASHES, "integration_files_sha256": hashes, "granted_claim_warrant_ids": [CLAIM_WARRANT_IDS[key] for key in sorted(GRANTED_FRAGMENT_IDS)], "granted_claim_fragment_ids": sorted(GRANTED_FRAGMENT_IDS), "withheld_boundary_fragment_ids": sorted(BOUNDARY_FRAGMENT_IDS), "node_ids": list(NODE_IDS), "counts": COUNTS, "authority": AUTHORITY, "locked": True}
    write_json(PACKAGE / "integration.lock.json", lock)


if __name__ == "__main__":
    build()

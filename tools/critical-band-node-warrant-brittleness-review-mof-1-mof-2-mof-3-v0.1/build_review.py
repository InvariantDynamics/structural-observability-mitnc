#!/usr/bin/env python3
"""Build the pending MOF-1/MOF-2/MOF-3 node-warrant and brittleness review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = Path("projects/structural-observability-theory/research-monograph")
EDGE_RELATIVE = MONOGRAPH / "critical-band-typed-source-edge-warrant-integration-mof-1-mof-2-mof-3-v0.1"
ADJUDICATION_RELATIVE = MONOGRAPH / "critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1"
ARRAY_RELATIVE = MONOGRAPH / "epistemic-array-evidence-seed-v0.5/artifacts"
PACKAGE_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-review-mof-1-mof-2-mof-3-v0.1"
EDGE = ROOT / EDGE_RELATIVE
ADJUDICATION = ROOT / ADJUDICATION_RELATIVE
ARRAY = ROOT / ARRAY_RELATIVE
PACKAGE = ROOT / PACKAGE_RELATIVE

PACKAGE_ID = "critical-band-node-warrant-brittleness-review-mof-1-mof-2-mof-3-v0.1"
STATUS = "READY_FOR_HUMAN_MOF_1_MOF_2_MOF_3_NODE_WARRANT_AND_BRITTLENESS_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_MOF_1_MOF_2_MOF_3_NODE_WARRANT_AND_BRITTLENESS_REVIEW_DECISION"
CREATED_AT = "2026-08-28T07:22:10-05:00"
NODE_IDS = ("MOF-1", "MOF-2", "MOF-3")
GRANT_FRAGMENT_IDS = {
    "MOF1-FRAGMENT-01", "MOF1-FRAGMENT-02",
    "MOF2-FRAGMENT-01", "MOF2-FRAGMENT-02", "MOF2-FRAGMENT-03",
    "MOF3-FRAGMENT-01", "MOF3-FRAGMENT-02", "MOF3-FRAGMENT-04", "MOF3-FRAGMENT-05",
}
BOUNDARY_FRAGMENT_IDS = {"MOF2-FRAGMENT-04", "MOF3-FRAGMENT-03"}

PARENT_HASHES = {
    f"{EDGE_RELATIVE}/manifest.json": "dba202da1bf7105916a742f19b525dba86257b8a8f52f4c5a3d2c800be6c73cb",
    f"{EDGE_RELATIVE}/integration.lock.json": "031883b3d38eb6cb910b8c278e7ddd656031fcc9c27cee57fa5dd6cbf7214f4a",
    f"{EDGE_RELATIVE}/edge-warrants.jsonl": "e378af0143e1f8a682220099ebf26b4a5ff9258564e081bd81a3ab1d3d973f4a",
    f"{EDGE_RELATIVE}/claim-edge-warrant-summary.jsonl": "c2d7f3b08f0f0a7762d0e5c8b258cc56ac932a36b16361a0bf68cb9c1b557973",
    f"{EDGE_RELATIVE}/deferred-no-edge-readback.jsonl": "67d0e711b542062edfbadd046ea8987deb492baa5fbcb088ee98fef38554eb2a",
    f"{ADJUDICATION_RELATIVE}/manifest.json": "dc160c8c344bb666376dc819908aff9a0a74e16ddefaed1eca3841c82cea23cc",
    f"{ADJUDICATION_RELATIVE}/adjudication.lock.json": "decae2dfcb7eff6a59b87ebce2fcbb3d303efdec6b4c09e883f6e055fa750ee2",
    f"{ADJUDICATION_RELATIVE}/selected-internal-anchors.jsonl": "196143ebcafa1d2f8a4e2ca6e587cd90ac89bea6e580b70e9b9ba048a7661562",
    f"{ADJUDICATION_RELATIVE}/citation-and-terminology-gaps.jsonl": "9ca77083f289bbaa9aa26c8018c9c42b713c4a9a007ecb0422dd3f4ecb70daea",
    f"{ADJUDICATION_RELATIVE}/fault-routing-readback.jsonl": "85c38560ee73c7dd247204e0e4b7c2ea2e25aca338cb5a8ea12ff1d405f30e0e",
    f"{ARRAY_RELATIVE}/manifest-v0.5.json": "d064b2b8337d4416d7d3d28f423853b5f138c48c0192060a3bd9b12e75e9c84c",
    f"{ARRAY_RELATIVE}/seed.lock.json": "fe7a8affb53e8509cf5e381960c06cca87e5f7e054dcea0b766ecc67b57fcfad",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "cb004f64bb50b737154d5240dd8baee24dbe01feecc4c71be83870d413511dfc",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "36ff848ede25389d5be5d548e6886c8a983c5feec4b8343d9de093a1e2f4d7fb",
    f"{ARRAY_RELATIVE}/node-warrant-status.jsonl": "06471bc14d016ccd94bfab4c6ffe9cad2dac2ff1a24f8cb694037caad61071a1",
    f"{ARRAY_RELATIVE}/claim-warrant-status.jsonl": "588435501be05d432f6624ef48061652cb84d1c20772202f9d37f6bea17b1d45",
}

COUNTS = {
    "claim_review_count": 11,
    "node_review_count": 3,
    "brittleness_review_count": 3,
    "total_review_item_count": 17,
    "pending_review_item_count": 17,
    "recommended_accept_proposed_count": 17,
    "proposed_bounded_standalone_claim_warrant_grant_count": 9,
    "proposed_standalone_claim_warrant_withhold_count": 2,
    "proposed_node_warrant_grant_count": 0,
    "proposed_numeric_brittleness_change_count": 3,
    "positive_edge_warrant_count": 9,
    "non_positive_boundary_warrant_count": 2,
    "deferred_ineligible_source_count": 3,
    "mapped_fault_count": 0,
}

AUTHORITY = {
    "edge_warrants_integrated_by_parent": True,
    "human_node_warrant_review_completed": False,
    "external_source_warrant_changed": False,
    "standalone_claim_warrant_changed": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "score_changed": False,
    "claim_graph_modified": False,
    "base_array_seed_modified": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}

NODE_DETAILS = {
    "MOF-1": {
        "title": "The MOF Represents Observer Relationships, Not Merely Connectivity",
        "claim": "A Mutual Observability Field describes who can observe whom, directionality, resolution, latency, schema compatibility, intervention capacity, asymmetry, and uncertainty.",
        "fragments": ("MOF1-FRAGMENT-01", "MOF1-FRAGMENT-02"),
        "anchor": "ANCHOR-SUP-MOF-1-02",
        "node_outcome": "WITHHOLD_MOF_1_NODE_WARRANT_RETAIN_BOUNDED_CLAIM_AND_RELATION_WARRANTS",
        "node_gap": "Two linear distributed-observer architecture precedents do not establish the complete typed MOF-formation relation, distinguish MOF-world from MOF-formation in external theory, or validate schema, incentive, authority, intervention, and uncertainty dimensions.",
        "node_rationale": "The two source-specific architecture statements can stand alone under their declared linear-system assumptions, but they do not compose into the richer MOF-1 definition.",
        "raw": (90, "Critical"),
        "proposed": (50, "High"),
        "components": {"internal_grounding_gap": 0, "citation_resolution_gap": 25, "direct_external_gap": 0, "method_gap": 10, "rival_gap": 10, "role_diversity_gap": 5, "candidate_volume_gap": 0, "inherited_provenance_gap": 0},
        "score_basis": "Count the exact primary internal anchor and two warranted direct architecture relations. Preserve the unresolved passage-citation gap, method gap, rival gap, and role-diversity gap because no MOF-formation measurement method or limiting comparison has been warranted. Preserve the existing zero candidate-volume and provenance gaps.",
    },
    "MOF-2": {
        "title": "Observability Distance Is Epistemic Rather Than Merely Spatial",
        "claim": "Observers can be physically close and epistemically distant, or geographically distant and epistemically close; observability distance may depend on latency, compatibility, noise, trust, and recoverability.",
        "fragments": ("MOF2-FRAGMENT-01", "MOF2-FRAGMENT-02", "MOF2-FRAGMENT-03", "MOF2-FRAGMENT-04"),
        "anchor": "ANCHOR-SUP-MOF-2-02",
        "node_outcome": "WITHHOLD_MOF_2_NODE_WARRANT_RETAIN_BOUNDED_CLAIM_RELATION_AND_BOUNDARY_WARRANTS",
        "node_gap": "The source-bounded distance and estimation precedents do not select a canonical MOF distance, prove metric axioms, or establish equivalence among the schematic component function, inferability-derived distance, and negative-log mutual-observability distance.",
        "node_rationale": "Three narrow positive statements can stand alone and one boundary remains non-positive, but the internal construction-selection and equivalence problems still block the composite node.",
        "raw": (75, "Critical"),
        "proposed": (25, "Medium"),
        "components": {"internal_grounding_gap": 0, "citation_resolution_gap": 25, "direct_external_gap": 0, "method_gap": 0, "rival_gap": 0, "role_diversity_gap": 0, "candidate_volume_gap": 0, "inherited_provenance_gap": 0},
        "score_basis": "Count the exact primary internal anchor, three positive direct bindings, two method warrants, and one non-positive comparison boundary. Preserve the unresolved passage-citation gap. The distinct conceptual, method, and boundary roles populate the remaining generic evidence-chain buckets without choosing or validating an internal formula.",
    },
    "MOF-3": {
        "title": "Steep or Inconsistent Regions May Mark Navigational Difficulty",
        "claim": "Rapidly changing or poorly conditioned field relations may correspond to reduced local intelligibility.",
        "fragments": ("MOF3-FRAGMENT-01", "MOF3-FRAGMENT-02", "MOF3-FRAGMENT-03", "MOF3-FRAGMENT-04", "MOF3-FRAGMENT-05"),
        "anchor": "ANCHOR-SUP-MOF-3-02",
        "node_outcome": "WITHHOLD_MOF_3_NODE_WARRANT_RETAIN_TASK_SPECIFIC_CLAIM_RELATION_AND_BOUNDARY_WARRANTS",
        "node_gap": "The method and task-specific empirical precedents do not jointly operationalize field steepness, inconsistency, conditioning, intelligibility, navigation, and difficulty; they do not resolve the claimed E2 proxy lineage or validate the general relationship.",
        "node_rationale": "Four source-specific method or empirical statements can stand alone and one boundary remains non-positive, but none tests the general MOF-3 hypothesis under a frozen operator, outcome, rival set, and replication design.",
        "raw": (97, "Critical"),
        "proposed": (25, "Medium"),
        "components": {"internal_grounding_gap": 0, "citation_resolution_gap": 25, "direct_external_gap": 0, "method_gap": 0, "rival_gap": 0, "role_diversity_gap": 0, "candidate_volume_gap": 0, "inherited_provenance_gap": 0},
        "score_basis": "Count the exact primary internal hypothesis anchor, four positive direct method or empirical bindings, and one non-positive rival boundary. Preserve the unresolved passage-citation gap. These inputs populate generic evidence-chain buckets but do not establish construct validity, the E2 proxy link, causal attribution, or generalization.",
    },
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, values: list[dict[str, Any]]) -> None:
    path.write_text("".join(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n" for value in values), encoding="utf-8")


def decision_schema(contract_hash: str) -> dict[str, Any]:
    ids = [f"MOF123-NWB-REV-{index:02d}" for index in range(1, 18)]
    decision_authority = {key: value for key, value in AUTHORITY.items() if key != "human_node_warrant_review_completed"}
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:mof123:node-warrant-brittleness-review-decision:v0.1",
        "type": "object", "additionalProperties": False,
        "required": ["artifact", "record_status", "parent_contract_sha256", "reviewer", "review_items", "overall_disposition", "overall_rationale", "attestation", "authority_boundary"],
        "properties": {
            "artifact": {"const": "mof123-node-warrant-brittleness-review-decision-v0.1"},
            "record_status": {"enum": ["DRAFT_REVIEW_RECORD", "REVIEW_COMPLETE"]},
            "parent_contract_sha256": {"const": contract_hash},
            "reviewer": {"type": "object", "additionalProperties": False, "required": ["reviewer_id", "reviewed_at"], "properties": {"reviewer_id": {"type": ["string", "null"]}, "reviewed_at": {"type": ["string", "null"], "format": "date-time"}}},
            "review_items": {"type": "array", "minItems": 17, "maxItems": 17, "items": {"type": "object", "additionalProperties": False, "required": ["id", "disposition", "notes", "change_requests"], "properties": {"id": {"enum": ids}, "disposition": {"enum": ["PENDING", "ACCEPT_PROPOSED", "REVISE", "REJECT"]}, "notes": {"type": ["string", "null"]}, "change_requests": {"type": "array", "items": {"type": "string", "minLength": 1}}}}},
            "overall_disposition": {"enum": ["PENDING", "ACCEPT_MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW", "REVISE_MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW", "REJECT_MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW"]},
            "overall_rationale": {"type": ["string", "null"]},
            "attestation": {"type": "object", "additionalProperties": False, "required": ["all_eleven_claim_reviews_completed", "all_three_node_reviews_completed", "all_three_brittleness_reviews_completed", "nine_bounded_claim_grants_acknowledged", "two_boundaries_non_positive_acknowledged", "no_changes_applied", "no_authority_acknowledged", "reviewer_signature"], "properties": {key: ({"type": ["string", "null"]} if key == "reviewer_signature" else {"type": "boolean"}) for key in ["all_eleven_claim_reviews_completed", "all_three_node_reviews_completed", "all_three_brittleness_reviews_completed", "nine_bounded_claim_grants_acknowledged", "two_boundaries_non_positive_acknowledged", "no_changes_applied", "no_authority_acknowledged", "reviewer_signature"]}},
            "authority_boundary": {"type": "object", "additionalProperties": False, "required": list(decision_authority), "properties": {key: {"const": value} for key, value in decision_authority.items()}},
        },
    }


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    warrants = read_jsonl(EDGE / "edge-warrants.jsonl")
    summaries = {row["claim_fragment_id"]: row for row in read_jsonl(EDGE / "claim-edge-warrant-summary.jsonl")}
    deferred = read_jsonl(EDGE / "deferred-no-edge-readback.jsonl")
    raw_rows = {row["node_id"]: row for row in read_jsonl(ARRAY / "node-brittleness.jsonl") if row.get("node_id") in NODE_IDS}
    if len(warrants) != 11 or len(summaries) != 11 or len(deferred) != 3 or set(raw_rows) != set(NODE_IDS):
        raise RuntimeError("unexpected MOF parent roster")
    if {row["claim_fragment_id"] for row in warrants} != GRANT_FRAGMENT_IDS | BOUNDARY_FRAGMENT_IDS:
        raise RuntimeError("unexpected MOF fragment roster")

    PACKAGE.mkdir(parents=True, exist_ok=True)
    claim_reviews: list[dict[str, Any]] = []
    for index, warrant in enumerate(warrants, start=1):
        fragment_id = warrant["claim_fragment_id"]
        positive = bool(warrant["positive_support_counting"])
        grant = fragment_id in GRANT_FRAGMENT_IDS
        if grant != positive:
            raise RuntimeError(f"claim recommendation polarity mismatch: {fragment_id}")
        outcome = "GRANT_BOUNDED_STANDALONE_CLAIM_WARRANT_RETAIN_SOURCE_LIMITS" if grant else "WITHHOLD_STANDALONE_CLAIM_WARRANT_RETAIN_NON_POSITIVE_BOUNDARY"
        remaining_gap = summaries[fragment_id]["remaining_gap"]
        rationale = (
            "The exact statement is fully contained within the accepted positive relation when its declared model, task, measurement, platform, and source limitations remain binding; it can stand alone without promoting the MOF node."
            if grant else
            "This is a non-positive limitation or rival-mechanism boundary. It should remain available to constrain inference but cannot create positive support or a standalone positive claim warrant."
        )
        claim_reviews.append({
            "review_item_id": f"MOF123-NWB-REV-{index:02d}",
            "review_item_type": "STANDALONE_CLAIM_WARRANT",
            "claim_fragment_id": fragment_id,
            "node_id": warrant["node_id"],
            "exact_claim": warrant["exact_internal_claim"],
            "edge_warrant_ids": [warrant["warrant_id"]],
            "warrant_classes": [warrant["warrant_class"]],
            "positive_edge_warrant_count": int(positive),
            "boundary_edge_warrant_count": int(not positive),
            "parent_warrant_binding": {"path": f"{EDGE_RELATIVE}/edge-warrants.jsonl", "sha256": PARENT_HASHES[f"{EDGE_RELATIVE}/edge-warrants.jsonl"], "warrant_id": warrant["warrant_id"]},
            "source_binding": {"external_source_id": warrant["external_source_id"], "source_excerpt_id": warrant["source_excerpt_id"], "source_locator": warrant["source_locator"], "source_citation": warrant["source_citation"], "scope_statement": warrant["scope_statement"], "limitation": warrant["limitation"]},
            "remaining_gap": remaining_gap,
            "recommended_human_disposition": "ACCEPT_PROPOSED",
            "proposed_outcome": outcome,
            "rationale": rationale,
            "review_status": "PENDING",
            "bounded_standalone_claim_warrant_proposed": grant,
            "source_assumptions_binding": grant,
            "external_source_warrant_changed": False,
            "standalone_claim_warrant_changed": False,
            "node_warrant_changed": False,
            "brittleness_recalculated": False,
            "score_changed": False,
        })

    node_reviews: list[dict[str, Any]] = []
    for offset, node_id in enumerate(NODE_IDS, start=12):
        detail = NODE_DETAILS[node_id]
        rows = [row for row in claim_reviews if row["node_id"] == node_id]
        node_reviews.append({
            "review_item_id": f"MOF123-NWB-REV-{offset:02d}", "review_item_type": "NODE_WARRANT",
            "node_id": node_id, "node_title": detail["title"], "exact_node_claim": detail["claim"],
            "claim_fragment_ids": list(detail["fragments"]),
            "edge_warrant_ids": [edge_id for row in rows for edge_id in row["edge_warrant_ids"]],
            "edge_warrant_count": len(rows),
            "positive_edge_warrant_count": sum(row["positive_edge_warrant_count"] for row in rows),
            "boundary_edge_warrant_count": sum(row["boundary_edge_warrant_count"] for row in rows),
            "proposed_bounded_standalone_claim_warrant_count": sum(row["bounded_standalone_claim_warrant_proposed"] for row in rows),
            "exact_primary_internal_anchor_ids": [detail["anchor"]],
            "internal_anchor_binding": {"path": f"{ADJUDICATION_RELATIVE}/selected-internal-anchors.jsonl", "sha256": PARENT_HASHES[f"{ADJUDICATION_RELATIVE}/selected-internal-anchors.jsonl"]},
            "remaining_gap": detail["node_gap"], "recommended_human_disposition": "ACCEPT_PROPOSED",
            "proposed_outcome": detail["node_outcome"], "rationale": detail["node_rationale"], "review_status": "PENDING",
            "external_source_warrant_changed": False, "standalone_claim_warrant_changed": False, "node_warrant_changed": False,
            "brittleness_recalculated": False, "score_changed": False,
        })

    component_keys = ("internal_grounding_gap", "citation_resolution_gap", "direct_external_gap", "method_gap", "rival_gap", "role_diversity_gap", "candidate_volume_gap", "inherited_provenance_gap")
    no_edge_by_node = {node_id: sum(row["node_id"] == node_id for row in deferred) for node_id in NODE_IDS}
    brittleness: list[dict[str, Any]] = []
    for offset, node_id in enumerate(NODE_IDS, start=15):
        detail = NODE_DETAILS[node_id]
        raw = raw_rows[node_id]
        raw_components = {key: raw[key] for key in component_keys}
        proposed_score, proposed_band = detail["proposed"]
        raw_score, raw_band = detail["raw"]
        rows = [row for row in claim_reviews if row["node_id"] == node_id]
        if raw["brittleness_score"] != raw_score or raw["brittleness_band"] != raw_band or sum(detail["components"].values()) != proposed_score:
            raise RuntimeError(f"score input mismatch: {node_id}")
        role_count = len({next(w["warrant_class"] for w in warrants if w["warrant_id"] == row["edge_warrant_ids"][0]) for row in rows})
        brittleness.append({
            "review_item_id": f"MOF123-NWB-REV-{offset:02d}", "review_item_type": "BRITTLENESS_RECALCULATION",
            "node_id": node_id, "node_title": detail["title"], "raw_seed_version": "v0.5",
            "raw_score": raw_score, "raw_band": raw_band, "raw_components": raw_components,
            "proposed_score": proposed_score, "proposed_band": proposed_band, "proposed_components": detail["components"],
            "score_change": proposed_score - raw_score,
            "new_evidence_inputs": {"exact_primary_internal_anchor_count": 1, "warranted_edge_count": len(rows), "positive_edge_warrant_count": sum(row["positive_edge_warrant_count"] for row in rows), "boundary_relation_warrant_count": sum(row["boundary_edge_warrant_count"] for row in rows), "proposed_bounded_standalone_claim_warrant_count": sum(row["bounded_standalone_claim_warrant_proposed"] for row in rows), "distinct_warrant_class_count": role_count, "preserved_no_edge_candidate_count": no_edge_by_node[node_id], "resolved_internal_reference_count": 0},
            "recalculation_assumption": detail["score_basis"], "recommended_human_disposition": "ACCEPT_PROPOSED", "review_status": "PENDING",
            "score_modified": False, "warrant_status_modified": False,
            "interpretation_boundary": "Score measures generic evidence-chain incompleteness, not truth, scientific validity, construct validity, operational readiness, safety, action authority, or node warrant.",
        })

    fault_readback = read_jsonl(EDGE / "fault-routing-readback.jsonl")
    if len(fault_readback) != 1:
        raise RuntimeError("unexpected fault routing roster")
    fault_readback[0] = {**fault_readback[0], "review_package_effect": "Three score recalculations are proposed for human review, but no fault binding, status change, or closure is authorized.", "brittleness_change_proposed": True, "brittleness_recalculated": False, "score_changed": False, "next_gate": NEXT_GATE}

    contract = {
        "artifact": "mof123-node-warrant-brittleness-review-contract-v0.1", "created_at": CREATED_AT,
        "objective": "Prepare human review of eleven standalone claim-warrant recommendations, three node-warrant recommendations, and three evidence-chain brittleness recalculations without applying any recommendation.",
        "status": STATUS, "next_gate": NEXT_GATE, "parent_hashes": PARENT_HASHES,
        "review_rules": [
            "An exact relation warrant does not automatically create a blanket source, standalone claim, or node warrant.",
            "A standalone claim warrant may be proposed only when the exact source-specific statement is fully contained within an accepted positive relation and all source assumptions remain binding.",
            "Non-positive boundary warrants always count as zero positive support and cannot receive a positive standalone claim warrant.",
            "Standalone claim warrants do not automatically compose into a node warrant.",
            "Brittleness measures evidence-chain completeness only; populated buckets do not establish the node, construct validity, truth, scientific validity, readiness, safety, or authority.",
            "The unresolved attached-citation gap remains 25 for every node.",
            "MOF-1 retains method, rival, and role-diversity gaps; MOF-2 and MOF-3 retain their substantive node gaps even where generic evidence-chain buckets are populated.",
            "No fault mapping may be invented from thematic similarity.",
            "No proposal modifies the graph, array seed, fault ledger, monograph, publication state, or repository history.",
        ],
        "review_counts": COUNTS, "proposed_bounded_claim_warrant_fragment_ids": sorted(GRANT_FRAGMENT_IDS),
        "proposed_scores": {node_id: NODE_DETAILS[node_id]["proposed"][0] for node_id in NODE_IDS},
        "authority_boundary": AUTHORITY,
    }
    write_json(PACKAGE / "review-contract.json", contract)
    contract_hash = sha256(PACKAGE / "review-contract.json")
    decision_authority = {key: value for key, value in AUTHORITY.items() if key != "human_node_warrant_review_completed"}
    template = {
        "artifact": "mof123-node-warrant-brittleness-review-decision-v0.1", "record_status": "DRAFT_REVIEW_RECORD",
        "parent_contract_sha256": contract_hash, "reviewer": {"reviewer_id": None, "reviewed_at": None},
        "review_items": [{"id": f"MOF123-NWB-REV-{index:02d}", "disposition": "PENDING", "notes": None, "change_requests": []} for index in range(1, 18)],
        "overall_disposition": "PENDING", "overall_rationale": None,
        "attestation": {"all_eleven_claim_reviews_completed": False, "all_three_node_reviews_completed": False, "all_three_brittleness_reviews_completed": False, "nine_bounded_claim_grants_acknowledged": False, "two_boundaries_non_positive_acknowledged": False, "no_changes_applied": False, "no_authority_acknowledged": False, "reviewer_signature": None},
        "authority_boundary": decision_authority,
    }

    brief = [
        "# MOF-1 / MOF-2 / MOF-3 Node-Warrant and Brittleness Review Brief", "", "## Recommendation", "",
        "Retain all eleven relation warrants. Propose nine source-bounded standalone claim warrants, retain two non-positive boundaries without positive claim warrants, withhold all three node warrants, and review three unapplied evidence-chain score reductions.", "",
        "| Item | Fragment or object | Recommendation |", "|---|---|---|",
    ]
    for row in claim_reviews:
        brief.append(f"| {row['review_item_id']} | {row['claim_fragment_id']} | `{row['proposed_outcome']}` |")
    for row in node_reviews:
        brief.append(f"| {row['review_item_id']} | {row['node_id']} node warrant | `{row['proposed_outcome']}` |")
    for row in brittleness:
        brief.append(f"| {row['review_item_id']} | {row['node_id']} evidence-chain score | {row['raw_score']} {row['raw_band']} to {row['proposed_score']} {row['proposed_band']} |")
    brief.extend([
        "", "## What the nine claim warrants would mean", "",
        "They would warrant only the exact source-specific statements about distributed linear observers, measurement-defined distinguishability, observation-map conditioning, Bayesian Fisher-information criteria, and the three bounded navigation or estimation comparisons. Their model, task, platform, measurement, and simulation limits remain part of each warrant.", "",
        "## Why all three nodes remain unwarranted", "",
        "MOF-1 still lacks external support for its full typed relation. MOF-2 still lacks a selected and validated distance construction or proof that its internal formulas are equivalent. MOF-3 still lacks a frozen operational definition and a direct test of the general steepness-to-difficulty relation or its claimed E2 proxy.", "",
        "## What the score proposals mean", "",
        "The lower scores record that exact internal anchors, appraised external relations, methods, and limitations now exist. They do not say the nodes are true. MOF-1 remains High at 50 because method, rival, and role-diversity gaps remain. MOF-2 and MOF-3 would move to Medium at 25 because their attached-citation gaps remain, while their substantive node-level gaps remain recorded separately.", "",
        "No recommendation is applied by this package.",
    ])

    checklist = ["# MOF-1 / MOF-2 / MOF-3 Human Review Checklist", "", "Mark each item `ACCEPT_PROPOSED`, `REVISE`, or `REJECT` in `decision-record.template.json`.", "", "## Standalone claim warrants", ""]
    checklist.extend(f"- [ ] `{row['review_item_id']}` — `{row['claim_fragment_id']}` — `{row['proposed_outcome']}`" for row in claim_reviews)
    checklist.extend(["", "## Node warrants", ""])
    checklist.extend(f"- [ ] `{row['review_item_id']}` — withhold the `{row['node_id']}` node warrant." for row in node_reviews)
    checklist.extend(["", "## Evidence-chain brittleness", ""])
    checklist.extend(f"- [ ] `{row['review_item_id']}` — review `{row['node_id']}` from {row['raw_score']} {row['raw_band']} to {row['proposed_score']} {row['proposed_band']}." for row in brittleness)
    checklist.extend(["", "## Stop conditions", "", "Stop and revise if any boundary is counted as positive support, a claim warrant exceeds its source scope, fragment warrants are treated as a node warrant, a lower score is treated as scientific validation, any substantive node gap is erased, a fault mapping is inferred, or any recommendation is applied inside this review package."])

    readme = f"""# MOF-1 / MOF-2 / MOF-3 Node-Warrant and Brittleness Review v0.1

This locked package prepares human review of what the eleven accepted relation warrants justify at exact-claim, whole-node, and evidence-chain-score levels.

The recommendation is to propose nine narrow standalone claim warrants, preserve two non-positive boundaries, withhold all three whole-node warrants, and review unapplied score changes of `MOF-1` 90 Critical to 50 High, `MOF-2` 75 Critical to 25 Medium, and `MOF-3` 97 Critical to 25 Medium.

The score proposals measure evidence-chain completeness only. They do not establish node truth, construct validity, scientific validation, operational readiness, safety, authority, or fault closure. The source-specific claim recommendations do not compose automatically into any whole-node warrant.

This is a pending review package. It changes no claim or node warrant, graph, score, brittleness, fault, monograph, publication, commit, or push state.

The next gate is `{NEXT_GATE}`.

Validate from the repository root:

```bash
PYTHONPATH=experiments/src python3 experiments/scripts/validate_critical_band_mof123_node_warrant_brittleness_review.py
```
"""

    state = {"package_id": PACKAGE_ID, "generated_at": CREATED_AT, "status": STATUS, "next_gate": NEXT_GATE, "counts": COUNTS, "proposed_bounded_claim_warrant_fragment_ids": sorted(GRANT_FRAGMENT_IDS), "node_warrant_recommendation": "WITHHOLD_ALL_THREE", "proposed_scores": {node_id: NODE_DETAILS[node_id]["proposed"][0] for node_id in NODE_IDS}, "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "authority": AUTHORITY}
    event = {"event_id": "MOF123-NODE-WARRANT-BRITTLENESS-REVIEW-PREP-0001", "occurred_at": CREATED_AT, "event_type": "HUMAN_REVIEW_PACKAGE_PREPARED", "summary": "Prepared seventeen pending recommendations: nine bounded standalone claim-warrant grants, two boundary-based standalone claim-warrant withholdings, three node-warrant withholdings, and three unapplied evidence-chain score reductions. No recommendation was accepted or applied.", "human_review_completed": False, "pending_review_item_count": 17, "proposed_bounded_standalone_claim_warrant_grant_count": 9, "proposed_node_warrant_grant_count": 0, "proposed_brittleness_change_count": 3, "standalone_claim_warrant_changed": False, "node_warrant_changed": False, "brittleness_recalculated": False, "score_changed": False, "claim_graph_modified": False, "fault_statuses_changed": False, "fault_closed": False, "monograph_edited": False, "publication_authorized": False, "commit_created": False, "pushed": False}

    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    write_jsonl(PACKAGE / "node-warrant-review-register.jsonl", [*claim_reviews, *node_reviews])
    write_jsonl(PACKAGE / "brittleness-recalculation-proposals.jsonl", brittleness)
    write_jsonl(PACKAGE / "fault-routing-readback.jsonl", fault_readback)
    (PACKAGE / "review-brief.md").write_text("\n".join(brief) + "\n", encoding="utf-8")
    (PACKAGE / "review-checklist.md").write_text("\n".join(checklist) + "\n", encoding="utf-8")
    write_json(PACKAGE / "decision-record.schema.json", decision_schema(contract_hash))
    write_json(PACKAGE / "decision-record.template.json", template)
    write_json(PACKAGE / "review-state.json", state)
    write_jsonl(PACKAGE / "resolution-events.jsonl", [event])

    content_names = ["README.md", "review-contract.json", "node-warrant-review-register.jsonl", "brittleness-recalculation-proposals.jsonl", "fault-routing-readback.jsonl", "review-brief.md", "review-checklist.md", "decision-record.schema.json", "decision-record.template.json", "review-state.json", "resolution-events.jsonl"]
    hashes = {name: sha256(PACKAGE / name) for name in content_names}
    manifest = {"package_id": PACKAGE_ID, "generated_at": CREATED_AT, "status": STATUS, "next_gate": NEXT_GATE, "scope": "Seventeen pending recommendations with no applied claim, node, score, brittleness, graph, fault, monograph, publication, commit, or push change.", "parent_hashes": PARENT_HASHES, "files": hashes, "counts": COUNTS, "proposed_bounded_claim_warrant_fragment_ids": sorted(GRANT_FRAGMENT_IDS), "proposed_scores": {node_id: NODE_DETAILS[node_id]["proposed"][0] for node_id in NODE_IDS}, "authority": AUTHORITY}
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {"package_id": PACKAGE_ID, "locked_at": CREATED_AT, "status": STATUS, "next_gate": NEXT_GATE, "manifest_sha256": sha256(PACKAGE / "manifest.json"), "parent_hashes": PARENT_HASHES, "review_files_sha256": hashes, "review_item_ids": [f"MOF123-NWB-REV-{index:02d}" for index in range(1, 18)], "claim_fragment_ids": [row["claim_fragment_id"] for row in claim_reviews], "proposed_bounded_claim_warrant_fragment_ids": sorted(GRANT_FRAGMENT_IDS), "counts": COUNTS, "authority": AUTHORITY, "locked": True}
    write_json(PACKAGE / "review.lock.json", lock)


if __name__ == "__main__":
    build()

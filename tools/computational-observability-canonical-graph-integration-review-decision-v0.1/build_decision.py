#!/usr/bin/env python3
"""Record Zac Nickens's acceptance of all eight COMPOBS-1 graph-review items."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
REVIEW_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-review-v0.1"
)
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-review-decision-v0.1"
)
REVIEW = ROOT / REVIEW_RELATIVE
PACKAGE = ROOT / PACKAGE_RELATIVE

PACKAGE_ID = "computational-observability-canonical-graph-integration-review-decision-v0.1"
STATUS = "COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_V0_5_ARTIFACT"
REVIEWED_AT = "2026-08-27T15:46:40-05:00"
REVIEWER_CONFIRMATION = "I accept all eight COMPOBS-1 recommendations as proposed."
PARENT_HASHES = {
    f"{REVIEW_RELATIVE}/manifest.json": "1860d01379673c0da076315fd02ccda02ef3a5a370dabd802ebd7ddcb6be4c13",
    f"{REVIEW_RELATIVE}/review.lock.json": "c649cd14979db62d3351dc93bd76e1ff6581e9de9209b48a1fe6338f769c091b",
    f"{REVIEW_RELATIVE}/review-contract.json": "6be28fef84f7888acc30b75bbc906ed69e755385566e9fb0fb45c8d4923e9bf8",
    f"{REVIEW_RELATIVE}/decision-record.schema.json": "61f00d5853c0ed87be7e28e6a849aaeae464da08a3b843f4598a188bd57e877c",
    f"{REVIEW_RELATIVE}/decision-record.template.json": "5ebf5bc9398901dd6bda3c287ba4272701f0d2f2789b308aa7c4341b7c04137f",
    f"{REVIEW_RELATIVE}/graph-integration-proposals.jsonl": "5e0f4a370320690cc044e335e747d474b23b5c84a9a6aa9444b3f5ea902e2d9d",
    f"{REVIEW_RELATIVE}/proposed-node.json": "db363f73f3d0aa8d3fa26056c367f2124f228aa5aa7e2be55e0c0e791e0cb635",
    f"{REVIEW_RELATIVE}/proposed-brittleness-baseline.json": "aa9f5c83c7ee9266dca9ca75a30fbba685ae85fdc6c58fa8eea1a898e044ad3d",
    f"{REVIEW_RELATIVE}/overlay-import-plan.json": "b5d64b18ccb1e147beb2cf756000cd96907eb91ad83c43f03d27c5b0d0eed07e",
    f"{REVIEW_RELATIVE}/boundary-preservation-readback.jsonl": "1a9474118177ed418270ed36abd48966417221dcb1f10525b5ebb437592ea2bd",
    f"{REVIEW_RELATIVE}/fault-routing-readback.json": "6b0653bb3352f2181b405b10d0728929c7e18314ed5e90dd3af2395de8189791",
    f"{REVIEW_RELATIVE}/review-state.json": "d33930a4f53147592c8d94ca3f4f9a275ba8155b66a1e3ff69df8b592fb09eb5",
    f"{REVIEW_RELATIVE}/review-checklist.md": "53590d3007398df19398f0c65d84d214e1d8513a170557cf5a1b3676a66f046a",
    f"{REVIEW_RELATIVE}/review-brief.md": "181ff08617df985ed71c77b7106103546809c3c9bf05c2ffd2ec323ba3840b4f",
    f"{REVIEW_RELATIVE}/resolution-events.jsonl": "2bff8593456add569d88b6e2bc332dd7629404815957ce8409ce2673cb955a56",
}
COUNTS = {
    "review_item_count": 8,
    "accepted_item_count": 8,
    "accepted_canonical_identity_recommendation_count": 1,
    "accepted_node_admission_recommendation_count": 1,
    "accepted_semantic_boundary_set_count": 1,
    "accepted_internal_anchor_import_recommendation_count": 16,
    "accepted_typed_edge_import_recommendation_count": 13,
    "accepted_edge_warrant_import_recommendation_count": 13,
    "accepted_bounded_claim_warrant_import_recommendation_count": 4,
    "accepted_claim_warrant_withholding_count": 9,
    "accepted_node_warrant_withholding_count": 1,
    "accepted_initial_brittleness_baseline_recommendation_count": 1,
    "accepted_initial_brittleness_score": 0,
    "accepted_non_positive_boundary_count": 6,
    "graph_mutation_count": 0,
    "score_change_count": 0,
    "fault_status_change_count": 0,
    "fault_closure_count": 0,
}
AUTHORITY = {
    "human_graph_integration_review_completed": True,
    "eligible_for_separate_v0_5_integration": True,
    "integration_executed": False,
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


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    template = read_json(REVIEW / "decision-record.template.json")
    proposals = read_jsonl(REVIEW / "graph-integration-proposals.jsonl")
    recommendations = {item["review_item_id"]: item for item in proposals}
    expected_ids = [f"COMPOBS-GRAPH-REV-{index:02d}" for index in range(1, 9)]
    if sorted(recommendations) != expected_ids:
        raise RuntimeError("unexpected graph-review recommendation roster")

    decision = template
    decision["record_status"] = "REVIEW_COMPLETE"
    decision["reviewer"] = {
        "reviewer_id": "zac-nickens",
        "reviewed_at": REVIEWED_AT,
    }
    for item in decision["review_items"]:
        review_id = item["id"]
        recommendation = recommendations[review_id]
        item["disposition"] = "ACCEPT_PROPOSED"
        item["notes"] = (
            f"Accepted exactly as proposed: {recommendation['proposed_outcome']}. "
            "No recommendation is applied by this decision package."
        )
        item["change_requests"] = []
    decision["overall_disposition"] = "ACCEPT_COMPOBS_1_GRAPH_INTEGRATION_REVIEW"
    decision["overall_rationale"] = (
        "Accept all eight recommendations exactly as proposed: reserve COMPOBS-1 as the canonical "
        "identity; admit it only through a later constrained T1/K1 v0.5 integration; preserve the "
        "exact relational and budget-indexed definition and nine boundaries; import the reviewed "
        "lineage, relation, and claim-warrant overlays without composition into a node warrant; "
        "create an initial 0/Low evidence-chain-completeness baseline with no prior delta; keep v0.4 "
        "frozen; and create no fault mapping or scientific, action, publication, commit, or push authority."
    )
    for key in decision["attestation"]:
        decision["attestation"][key] = (
            "Zac Nickens stated exactly 'I accept all eight COMPOBS-1 recommendations as proposed.' "
            "in the active task on 2026-08-27."
            if key == "reviewer_signature"
            else True
        )

    instruction = """# Reviewer Instruction

On 2026-08-27, after the eight COMPOBS-1 canonical graph-integration recommendations were summarized as pending human review, Zac Nickens stated exactly:

> I accept all eight COMPOBS-1 recommendations as proposed.

This is recorded as acceptance of all eight recommendations exactly as proposed:

- reserve `COMPOBS-1` as the canonical identity while retaining `PROPOSED-COMPOBS-1` as immutable source lineage;
- approve later admission as a constrained T1/K1 research node with `NO_NODE_WARRANT`;
- preserve the exact relational and budget-indexed definition and all nine boundaries;
- approve later import of sixteen internal lineage anchors, thirteen typed edges, and thirteen edge warrants with their seven-positive and six-non-positive polarity unchanged;
- approve later import of four bounded claim warrants and nine claim-warrant withholdings while retaining the node-warrant withholding;
- approve an initial `0 / Low` evidence-chain-completeness baseline with no prior delta, without treating it as truth or warrant;
- require any integration to occur through a new v0.5 build while keeping v0.4 frozen; and
- create no fault mapping, scientific finding, action authority, publication authority, commit, or push.

This instruction completes the human decision gate. It does not itself apply any accepted recommendation.
"""
    readme = f"""# COMPOBS-1 Canonical Graph-Integration Review Decision v0.1

This package records Zac Nickens's explicit acceptance of all eight recommendations in the COMPOBS-1 canonical graph-integration review.

The decision approves a later v0.5 integration of one constrained T1/K1 research node, its exact semantic boundaries, and its already-reviewed evidence overlays. It retains `NO_NODE_WARRANT` and preserves the meaning of the proposed `0 / Low` brittleness baseline as evidence-chain completeness rather than truth or scientific validation.

This decision opens only the separate v0.5 integration-artifact gate. It does not admit COMPOBS-1, modify the canonical graph, create the brittleness baseline, apply a score, change a fault, edit the monograph, create a scientific result, grant authority, authorize publication, create a commit, or push anything.

The next gate is `{NEXT_GATE}`.
"""
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "reviewed_at": REVIEWED_AT,
        "overall_disposition": decision["overall_disposition"],
        "reviewer_confirmation": REVIEWER_CONFIRMATION,
        "counts": COUNTS,
        "accepted_canonical_node_id": "COMPOBS-1",
        "accepted_node_placement": {
            "priority_tier": "T1 - kill-gate support",
            "review_stream": "K1 - recoverability",
            "node_warrant_status": "NO_NODE_WARRANT",
        },
        "accepted_initial_brittleness_baseline": {
            "score": 0,
            "band": "Low",
            "prior_score": None,
            "score_change": None,
            "interpretation": "Evidence-chain completeness only; not truth, validity, safety, or node warrant.",
        },
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "authority": AUTHORITY,
    }
    summary = """# Decision Summary

All eight COMPOBS-1 canonical graph-integration recommendations were accepted exactly as proposed.

- The canonical identity and constrained T1/K1 placement were accepted for later v0.5 integration.
- The exact definition and nine semantic boundaries were accepted unchanged.
- The reviewed lineage, relation, and claim-warrant overlays were accepted for later import.
- `NO_NODE_WARRANT` remains required.
- The proposed initial `0 / Low` brittleness baseline was accepted as evidence-chain completeness, not scientific validation.
- v0.4 remains frozen and no fault mapping was created.

Nothing was integrated by this decision package. The next action is a separate v0.5 integration artifact.
"""

    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    (PACKAGE / "reviewer-instruction.md").write_text(instruction, encoding="utf-8")
    write_json(PACKAGE / "decision-record.json", decision)
    write_json(PACKAGE / "decision-state.json", state)
    (PACKAGE / "decision-summary.md").write_text(summary, encoding="utf-8")

    content_names = [
        "README.md",
        "reviewer-instruction.md",
        "decision-record.json",
        "decision-state.json",
        "decision-summary.md",
    ]
    content_hashes = {name: sha256(PACKAGE / name) for name in content_names}
    manifest = {
        "package_id": PACKAGE_ID,
        "generated_at": REVIEWED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "scope": "Record the explicit accept-all-eight human decision without applying any node, overlay, score, graph, fault, monograph, publication, commit, or push change.",
        "parent_hashes": PARENT_HASHES,
        "files": content_hashes,
        "counts": COUNTS,
        "accepted_canonical_node_id": "COMPOBS-1",
        "accepted_initial_brittleness_score": 0,
        "authority": AUTHORITY,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "package_id": PACKAGE_ID,
        "locked_at": REVIEWED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "parent_hashes": PARENT_HASHES,
        "decision_files_sha256": content_hashes,
        "review_item_ids": expected_ids,
        "overall_disposition": decision["overall_disposition"],
        "review_evidence": {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": REVIEWER_CONFIRMATION,
            "reviewed_at": REVIEWED_AT,
            "all_eight_items_reviewed": True,
        },
        "counts": COUNTS,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "decision.lock.json", lock)


if __name__ == "__main__":
    build()

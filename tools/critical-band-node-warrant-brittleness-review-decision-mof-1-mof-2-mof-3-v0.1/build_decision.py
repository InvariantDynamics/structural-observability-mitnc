#!/usr/bin/env python3
"""Record Zac Nickens's acceptance of all seventeen MOF review items."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = Path("projects/structural-observability-theory/research-monograph")
REVIEW_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-review-mof-1-mof-2-mof-3-v0.1"
PACKAGE_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-review-decision-mof-1-mof-2-mof-3-v0.1"
REVIEW = ROOT / REVIEW_RELATIVE
PACKAGE = ROOT / PACKAGE_RELATIVE

PACKAGE_ID = "critical-band-node-warrant-brittleness-review-decision-mof-1-mof-2-mof-3-v0.1"
STATUS = "MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_CLAIM_NODE_STATUS_AND_BRITTLENESS_INTEGRATION_OVERLAY"
REVIEWED_AT = "2026-08-28T10:03:09-05:00"
PARENT_HASHES = {
    f"{REVIEW_RELATIVE}/manifest.json": "2d898b68766824f418e7e7aaf14b0dbe51889f9f2aea5bdc836d65b92ce006a9",
    f"{REVIEW_RELATIVE}/review.lock.json": "55cd07e615f8f739c1f5c36466fd4c992b125e7822bcc810658a53330f755bd8",
    f"{REVIEW_RELATIVE}/review-contract.json": "71c66d9eb19ffbbe3c08fb70706ac037e303392d2b4b1485fbf3906f8c977533",
    f"{REVIEW_RELATIVE}/decision-record.schema.json": "d91051defec0a5e8bbf981a6ba429fc891b31f69717668fcfef505cb2ad8fa3f",
    f"{REVIEW_RELATIVE}/decision-record.template.json": "8cdf99784d0558d23c85f8d7add87c560c7f7bc66905bfc6d6c4fb40baa87547",
    f"{REVIEW_RELATIVE}/node-warrant-review-register.jsonl": "6b5d26043f90f3f23e81793c9301909c89ba8ab7cf8cf257fce9d0d62cfe353a",
    f"{REVIEW_RELATIVE}/brittleness-recalculation-proposals.jsonl": "88089b715252b7503eccf369404d99f5582c0e757c4e2c0fe762db3ddb67e7b8",
    f"{REVIEW_RELATIVE}/review-checklist.md": "b4b9efcb9d7adfd9a9dbe687d45725d7aa52ae437609d682834ed4e9f0df63f0",
    f"{REVIEW_RELATIVE}/review-state.json": "2e67aaf674dfd9411f4ccbee0e798bd5da982dadcca6d106a8db197f02f1dd1e",
    f"{REVIEW_RELATIVE}/fault-routing-readback.jsonl": "5a961afef5fd640937414a48bb9593877664420df8b88200d2a1ba4cd7869b91",
}
COUNTS = {
    "review_item_count": 17,
    "accepted_item_count": 17,
    "accepted_bounded_standalone_claim_warrant_recommendation_count": 9,
    "accepted_standalone_claim_warrant_withholding_count": 2,
    "accepted_node_warrant_withholding_count": 3,
    "accepted_brittleness_recalculation_count": 3,
    "accepted_non_positive_boundary_count": 2,
    "standalone_claim_warrant_change_count": 0,
    "node_warrant_change_count": 0,
    "numeric_brittleness_change_count": 0,
    "score_change_count": 0,
    "fault_status_change_count": 0,
    "fault_closure_count": 0,
}
GRANT_FRAGMENT_IDS = [
    "MOF1-FRAGMENT-01", "MOF1-FRAGMENT-02",
    "MOF2-FRAGMENT-01", "MOF2-FRAGMENT-02", "MOF2-FRAGMENT-03",
    "MOF3-FRAGMENT-01", "MOF3-FRAGMENT-02", "MOF3-FRAGMENT-04", "MOF3-FRAGMENT-05",
]
PROPOSED_SCORES = {
    "MOF-1": {"raw_score": 90, "raw_band": "Critical", "proposed_score": 50, "proposed_band": "High", "score_change": -40},
    "MOF-2": {"raw_score": 75, "raw_band": "Critical", "proposed_score": 25, "proposed_band": "Medium", "score_change": -50},
    "MOF-3": {"raw_score": 97, "raw_band": "Critical", "proposed_score": 25, "proposed_band": "Medium", "score_change": -72},
}
AUTHORITY = {
    "edge_warrants_integrated_by_parent": True,
    "human_node_warrant_review_completed": True,
    "eligible_for_separate_integration": True,
    "integration_executed": False,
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
    review_rows = read_jsonl(REVIEW / "node-warrant-review-register.jsonl")
    brittleness_rows = read_jsonl(REVIEW / "brittleness-recalculation-proposals.jsonl")
    recommendations = {row["review_item_id"]: row for row in [*review_rows, *brittleness_rows]}
    if len(recommendations) != 17:
        raise RuntimeError("unexpected MOF review recommendation roster")

    decision = template
    decision["record_status"] = "REVIEW_COMPLETE"
    decision["reviewer"] = {"reviewer_id": "zac-nickens", "reviewed_at": REVIEWED_AT}
    for item in decision["review_items"]:
        review_id = item["id"]
        recommendation = recommendations[review_id]
        outcome = recommendation.get("proposed_outcome")
        if not outcome:
            outcome = (
                f"RECALCULATE_{recommendation['node_id']}_EVIDENCE_CHAIN_TO_"
                f"{recommendation['proposed_score']}_{recommendation['proposed_band'].upper()}"
            )
        item["disposition"] = "ACCEPT_PROPOSED"
        item["notes"] = (
            f"Accepted exactly as proposed: {outcome}. "
            "No recommendation is applied by this decision package."
        )
        item["change_requests"] = []
    decision["overall_disposition"] = "ACCEPT_MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW"
    decision["overall_rationale"] = (
        "Accept all seventeen recommendations exactly as proposed: retain eleven relation warrants; "
        "recommend nine exact source-bounded standalone claim warrants for later separate integration; "
        "retain two non-positive boundaries without positive claim warrants; withhold all three whole-node "
        "warrants; accept three evidence-chain score recalculations for later integration while preserving "
        "every substantive node gap; and create no fault, graph, monograph, scientific, action, publication, "
        "commit, or push authority."
    )
    for key in decision["attestation"]:
        decision["attestation"][key] = (
            "Zac Nickens replied exactly 'accepted' to the seventeen-item MOF recommendation summary in the active task on 2026-08-28."
            if key == "reviewer_signature" else True
        )

    instruction = """# Reviewer Instruction

On 2026-08-28, after the seventeen MOF-1/MOF-2/MOF-3 recommendations were summarized at the human-decision gate, Zac Nickens replied exactly:

> accepted

Within the immediately preceding review context, this is recorded as acceptance of all seventeen recommendations exactly as proposed:

- accept nine exact, source-bounded standalone claim-warrant recommendations for later separate integration;
- retain two non-positive boundaries without positive claim warrants;
- accept withholding all three whole-node warrants;
- accept for later integration the evidence-chain score proposals of MOF-1 90 Critical to 50 High, MOF-2 75 Critical to 25 Medium, and MOF-3 97 Critical to 25 Medium;
- preserve the complete MOF-1 typing and measurement gaps, MOF-2 formula-selection and equivalence gaps, and MOF-3 operationalization and E2-proxy gaps;
- invent no fault mapping; and
- create no scientific finding, action authority, publication authority, commit, or push.

This instruction completes the human decision gate. It does not itself apply any accepted recommendation.
"""
    readme = f"""# MOF-1 / MOF-2 / MOF-3 Node-Warrant and Brittleness Review Decision v0.1

This package records Zac Nickens's explicit acceptance of all seventeen recommendations in the MOF node-warrant and brittleness review.

The accepted decision retains all eleven relation warrants, recommends nine exact source-bounded standalone claim warrants for later separate integration, preserves two non-positive boundaries, withholds all three whole-node warrants, and accepts three evidence-chain score recalculations for later separate integration.

The score recommendations remain bookkeeping about generic evidence-chain completeness. They do not establish node truth, construct validity, scientific validation, operational readiness, safety, authority, or fault closure. The nine accepted claim-warrant recommendations do not compose into a node warrant.

This decision opens only the separate integration gate. It does not itself change a claim or node warrant; recalculate a score; modify the graph or array seed; alter a fault; edit the monograph; create a scientific result; grant authority; authorize publication; create a commit; or push anything.

The next gate is `{NEXT_GATE}`.
"""
    summary = """# Decision Summary

All seventeen recommendations were accepted exactly as proposed.

- Nine bounded standalone claim-warrant recommendations were accepted for later separate integration.
- Two boundary-based standalone claim-warrant withholdings were accepted.
- Withholding the MOF-1, MOF-2, and MOF-3 whole-node warrants was accepted.
- Three evidence-chain score recalculations were accepted for later separate integration: MOF-1 to 50 High, MOF-2 to 25 Medium, and MOF-3 to 25 Medium.
- Every substantive node-level gap remains open.
- No fault mapping or fault status change was created.

Nothing was applied by this decision package. The next action is a separate claim, node-status, and brittleness integration overlay.
"""
    state = {
        "package_id": PACKAGE_ID, "status": STATUS, "next_gate": NEXT_GATE,
        "reviewed_at": REVIEWED_AT, "overall_disposition": decision["overall_disposition"],
        "reviewer_confirmation": "accepted", "counts": COUNTS,
        "accepted_bounded_claim_warrant_fragment_ids": GRANT_FRAGMENT_IDS,
        "accepted_non_positive_boundary_fragment_ids": ["MOF2-FRAGMENT-04", "MOF3-FRAGMENT-03"],
        "node_warrant_recommendation": "WITHHOLD_ALL_THREE_ACCEPTED_NOT_APPLIED",
        "accepted_proposed_scores": PROPOSED_SCORES,
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "authority": AUTHORITY,
    }

    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    (PACKAGE / "reviewer-instruction.md").write_text(instruction, encoding="utf-8")
    write_json(PACKAGE / "decision-record.json", decision)
    write_json(PACKAGE / "decision-state.json", state)
    (PACKAGE / "decision-summary.md").write_text(summary, encoding="utf-8")

    content_names = ["README.md", "reviewer-instruction.md", "decision-record.json", "decision-state.json", "decision-summary.md"]
    hashes = {name: sha256(PACKAGE / name) for name in content_names}
    manifest = {
        "package_id": PACKAGE_ID, "generated_at": REVIEWED_AT, "status": STATUS, "next_gate": NEXT_GATE,
        "scope": "Record the explicit accept-all-17 human decision without applying any claim, node, score, brittleness, graph, fault, monograph, publication, commit, or push change.",
        "parent_hashes": PARENT_HASHES, "files": hashes, "counts": COUNTS,
        "accepted_bounded_claim_warrant_fragment_ids": GRANT_FRAGMENT_IDS,
        "accepted_proposed_scores": PROPOSED_SCORES, "authority": AUTHORITY,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "package_id": PACKAGE_ID, "locked_at": REVIEWED_AT, "status": STATUS, "next_gate": NEXT_GATE,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"), "parent_hashes": PARENT_HASHES,
        "decision_files_sha256": hashes, "review_item_ids": [f"MOF123-NWB-REV-{index:02d}" for index in range(1, 18)],
        "accepted_bounded_claim_warrant_fragment_ids": GRANT_FRAGMENT_IDS,
        "accepted_proposed_scores": PROPOSED_SCORES, "overall_disposition": decision["overall_disposition"],
        "review_evidence": {"reviewer_id": "zac-nickens", "reviewer_confirmation": "accepted", "reviewed_at": REVIEWED_AT, "all_seventeen_items_reviewed": True},
        "counts": COUNTS, "authority": AUTHORITY, "locked": True,
    }
    write_json(PACKAGE / "decision.lock.json", lock)


if __name__ == "__main__":
    build()

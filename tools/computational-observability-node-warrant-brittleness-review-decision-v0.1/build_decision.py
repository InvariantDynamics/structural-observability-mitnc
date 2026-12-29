#!/usr/bin/env python3
"""Record Zac Nickens's acceptance of all fifteen COMPOBS-1 review items."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
REVIEW_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-review-v0.1"
)
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-review-decision-v0.1"
)
REVIEW = ROOT / REVIEW_RELATIVE
PACKAGE = ROOT / PACKAGE_RELATIVE

PACKAGE_ID = "computational-observability-node-warrant-brittleness-review-decision-v0.1"
STATUS = "COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_COMPOBS_1_NODE_WARRANT_BRITTLENESS_INTEGRATION_ARTIFACT"
REVIEWED_AT = "2026-08-27T08:04:31-05:00"
PARENT_HASHES = {
    f"{REVIEW_RELATIVE}/manifest.json": "5b0688788aeef52356223e5ca7f723746c6ff52809284afb6bf46eeda14ffe4a",
    f"{REVIEW_RELATIVE}/review.lock.json": "c5e2aa39752a97e47e846442b7d58b1e61496b706fff9fce7af269f80e5f5216",
    f"{REVIEW_RELATIVE}/review-contract.json": "1af236708d6e2118fbf212c61d9dc3bd98e2010a2917b4b93f0f3b07291b4897",
    f"{REVIEW_RELATIVE}/decision-record.schema.json": "7fb1d1eb0700a658f054d485799de0aace84c8c479644443eee38f1d5c8b1f62",
    f"{REVIEW_RELATIVE}/decision-record.template.json": "8f9739dcd3fd40b994750be3b7b66e7f1b187c761c7adc97fe35d78a98a72a2f",
    f"{REVIEW_RELATIVE}/node-warrant-review-register.jsonl": "6b9cf075662c5f19f72ca3153fcab5926cf80803118189752eb374ea45c77d02",
    f"{REVIEW_RELATIVE}/brittleness-eligibility-review.jsonl": "8ea007016d2f7a3c984dfe53edd108a94d3bef302e5082916aea63306a3732aa",
    f"{REVIEW_RELATIVE}/boundary-coverage-readback.jsonl": "57572d7843bd96647ba31472181715d378fe56613334d61b5f7ad37fc4a8bf71",
    f"{REVIEW_RELATIVE}/review-checklist.md": "32ee42ab91680c77386d59703735d2ef2f0f2ba0d46ec6153435f220ba6e4397",
    f"{REVIEW_RELATIVE}/review-state.json": "d66fec0d5194098f62d433d53622ce368f159f01a2e81e70a390a891838aa203",
    f"{REVIEW_RELATIVE}/fault-routing-readback.json": "70c65395bdd69d1a07ece34491fe5ac0b1dfa9b4d90ff5681c4da1823bd23216",
}
COUNTS = {
    "review_item_count": 15,
    "accepted_item_count": 15,
    "accepted_bounded_standalone_claim_warrant_recommendation_count": 4,
    "accepted_standalone_claim_warrant_withholding_count": 9,
    "accepted_node_warrant_withholding_count": 1,
    "accepted_brittleness_deferral_count": 1,
    "accepted_non_positive_boundary_count": 6,
    "standalone_claim_warrant_change_count": 0,
    "node_warrant_change_count": 0,
    "numeric_brittleness_change_count": 0,
    "score_change_count": 0,
    "fault_status_change_count": 0,
    "fault_closure_count": 0,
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
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    template = read_json(REVIEW / "decision-record.template.json")
    review_rows = read_jsonl(REVIEW / "node-warrant-review-register.jsonl")
    brittleness_rows = read_jsonl(REVIEW / "brittleness-eligibility-review.jsonl")
    recommendations = {
        item["review_item_id"]: item for item in [*review_rows, *brittleness_rows]
    }
    if len(recommendations) != 15:
        raise RuntimeError("unexpected review recommendation roster")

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
    decision["overall_disposition"] = "ACCEPT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW"
    decision["overall_rationale"] = (
        "Accept all fifteen recommendations exactly as proposed: retain thirteen relation warrants; "
        "recommend four bounded standalone claim warrants for later separate integration; withhold "
        "nine standalone claim warrants and the composite COMPOBS-1 node warrant; defer numerical "
        "brittleness scoring because no canonical v0.4 baseline exists; preserve six non-positive "
        "boundaries; and invent no fault mapping or scientific, action, publication, commit, or push authority."
    )
    for key in decision["attestation"]:
        decision["attestation"][key] = (
            "Zac Nickens replied exactly 'Accepted.' to the fifteen-item COMPOBS-1 recommendation summary in the active task on 2026-08-27."
            if key == "reviewer_signature"
            else True
        )

    instruction = """# Reviewer Instruction

On 2026-08-27, after the fifteen COMPOBS-1 recommendations were summarized as pending human review, Zac Nickens replied exactly:

> Accepted.

Within the immediately preceding review context, this is recorded as acceptance of all fifteen recommendations exactly as proposed:

- accept four bounded standalone claim-warrant recommendations for later separate integration;
- accept nine standalone claim-warrant withholdings;
- accept withholding the composite COMPOBS-1 node warrant;
- accept deferring numerical brittleness scoring because the node has no canonical v0.4 baseline;
- preserve all thirteen relation-warrant scopes and all six non-positive boundaries;
- preserve the bounded `no_observed_shortcut` interpretation;
- invent no fault mapping; and
- create no scientific finding, action authority, publication authority, commit, or push.

This instruction completes the human decision gate. It does not itself apply any accepted recommendation.
"""
    readme = f"""# COMPOBS-1 Node-Warrant and Brittleness Review Decision v0.1

This package records Zac Nickens's explicit acceptance of all fifteen recommendations in the COMPOBS-1 node-warrant and brittleness review.

The accepted decision retains all thirteen relation warrants, recommends four exact source-bounded standalone claim warrants for later separate integration, withholds the other nine standalone claim warrants and the composite COMPOBS-1 node warrant, and defers numerical brittleness scoring because the proposed node has no canonical v0.4 baseline.

The accepted four claim-warrant recommendations do not compose into a node warrant. The six boundary relations remain zero-positive-support boundaries. No fault mapping is invented.

This decision opens only the separate integration gate. It does not itself change a claim or node warrant; add COMPOBS-1 to the graph; create a score; recalculate brittleness; alter a fault; edit the monograph; create a scientific result; grant authority; authorize publication; create a commit; or push anything.

The next gate is `{NEXT_GATE}`.
"""
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "reviewed_at": REVIEWED_AT,
        "overall_disposition": decision["overall_disposition"],
        "reviewer_confirmation": "Accepted.",
        "counts": COUNTS,
        "accepted_bounded_claim_warrant_fragment_ids": [
            "COMPOBS-FRAGMENT-02",
            "COMPOBS-FRAGMENT-09",
            "COMPOBS-FRAGMENT-10",
            "COMPOBS-FRAGMENT-12",
        ],
        "node_warrant_recommendation": "WITHHOLD_ACCEPTED_NOT_APPLIED",
        "brittleness_recommendation": "DEFER_NO_CANONICAL_BASELINE_ACCEPTED_NOT_APPLIED",
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "authority": AUTHORITY,
    }
    summary = """# Decision Summary

All fifteen recommendations were accepted exactly as proposed.

- Four bounded standalone claim-warrant recommendations were accepted for later separate integration.
- Nine standalone claim-warrant withholdings were accepted.
- Withholding the COMPOBS-1 node warrant was accepted.
- Deferring numerical brittleness scoring was accepted because COMPOBS-1 has no canonical v0.4 baseline.
- Six non-positive boundary relations remain non-positive.
- No fault mapping was created.

Nothing was applied by this decision package. The next action is a separate integration artifact.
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
        "scope": "Record the explicit accept-all-15 human decision without applying any claim, node, score, brittleness, graph, fault, monograph, publication, commit, or push change.",
        "parent_hashes": PARENT_HASHES,
        "files": content_hashes,
        "counts": COUNTS,
        "accepted_bounded_claim_warrant_fragment_ids": state["accepted_bounded_claim_warrant_fragment_ids"],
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
        "review_item_ids": [f"COMPOBS-NWB-REV-{index:02d}" for index in range(1, 16)],
        "accepted_bounded_claim_warrant_fragment_ids": state["accepted_bounded_claim_warrant_fragment_ids"],
        "overall_disposition": decision["overall_disposition"],
        "review_evidence": {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": "Accepted.",
            "reviewed_at": REVIEWED_AT,
            "all_fifteen_items_reviewed": True,
        },
        "counts": COUNTS,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "decision.lock.json", lock)


if __name__ == "__main__":
    build()

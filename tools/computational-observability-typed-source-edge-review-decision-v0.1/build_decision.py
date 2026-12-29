#!/usr/bin/env python3
"""Build the accepted computational-observability edge-review decision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
PARENT = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-proposals-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-review-decision-v0.1"
)

PACKAGE_ID = "computational-observability-typed-source-edge-review-decision-v0.1"
STATUS = "COMPOBS_TYPED_SOURCE_EDGE_REVIEW_COMPLETE_ALL_25_ACCEPTED"
NEXT_GATE = "BUILD_COMPOBS_1_TYPED_SOURCE_EDGE_INTEGRATION_OVERLAY"
REVIEWED_AT = "2026-08-26T19:02:13-05:00"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/manifest.json":
        "be5aa180ecef8c186801b952fea0cee19582e65ad5101d81e8d2f2cfa156b485",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/edge-proposals.lock.json":
        "db5e3aba9ba133db3ff65a3b92ef90c37c92109ef640136ff839e541cf305c24",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/edge-proposal-contract.json":
        "b9f75a2233be5f49f300eea064fb171b8321263e8d72b7ba108a0be6fc6a85b2",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/decision-record.template.json":
        "f8ec56529dafb3a023a0323f00ac3c6fb7674e69b5574e5cdf8ae2bd58d2ff01",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/review-items.jsonl":
        "6b61f793997263bd1f1c470c2a8adcdd38912647b9ce0549bc17da9a92546bdf",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/review-checklist.md":
        "88341ecb4b01d73e6b9e93c41ff5eb39f569c3f41d127605ed183237c16f3d6f",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/claim-fragments.jsonl":
        "dd8409feaee5769369738502616a9a76072375477013b41bd4fc294a508b2c07",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/typed-source-edge-proposals.jsonl":
        "4bd89f026ef44aca77e7cfd8ad13ff7fa4740b3adf530494256af740e1a2b9a2",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/deferred-no-edge-routes.jsonl":
        "207c5eebcb4f7df8a5a8147443459f4f0c1f2c994eec1472a1bc3dd7db069769",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/boundary-coverage.jsonl":
        "e2b0147ae68001f832c95a949985e44be6a91b3b9d50a98ce0b14f73344d5181",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/source-appraisal-readback.jsonl":
        "5bbeb2ce6a14d3ee459fea70b05e23e317b6f9364e7f8e8f85813fbe8f9275ac",
}

AUTHORITY = {
    "human_edge_review_completed": True,
    "all_review_items_accepted_as_proposed": True,
    "eligible_for_separate_typed_edge_integration": True,
    "typed_edge_integration_executed": False,
    "typed_source_edges_created": False,
    "external_source_selected_as_support": False,
    "edge_warrants_created": False,
    "node_warrants_changed": False,
    "claim_graph_modified": False,
    "scores_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    review_items = read_jsonl(PARENT / "review-items.jsonl")
    proposals = {
        row["proposal_id"]: row
        for row in read_jsonl(PARENT / "typed-source-edge-proposals.jsonl")
    }
    deferred = {
        row["deferred_id"]: row
        for row in read_jsonl(PARENT / "deferred-no-edge-routes.jsonl")
    }
    coverage = {
        row["boundary_id"]: row
        for row in read_jsonl(PARENT / "boundary-coverage.jsonl")
    }
    if len(review_items) != 25:
        raise RuntimeError("expected 25 parent review items")

    decisions = []
    checklist_rows = []
    for item in review_items:
        review_id = item["review_item_id"]
        if item["item_type"] == "ACTIVE_EDGE_PROPOSAL":
            parent = proposals[item["proposal_id"]]
            decisions.append(
                {
                    "review_item_id": review_id,
                    "item_type": "ACTIVE_EDGE_PROPOSAL",
                    "proposal_id": item["proposal_id"],
                    "source_id": item["source_id"],
                    "boundary_id": item["boundary_id"],
                    "claim_fragment_id": item["claim_fragment_id"],
                    "accepted_relation_type": parent["proposed_relation_type"],
                    "accepted_polarity": parent["polarity"],
                    "disposition": "ACCEPT_PROPOSED",
                    "notes": "Accepted exactly as written, including scope, limitation, prohibited inferences, and rejection conditions.",
                    "change_requests": [],
                    "typed_edge_created": False,
                    "edge_warrant_created": False,
                }
            )
            checklist_rows.append(
                f"- [x] `{review_id}` — `ACCEPT_PROPOSED` — `{item['proposal_id']}` / `{item['source_id']}` / `{parent['proposed_relation_type']}`."
            )
        else:
            parent = deferred[item["deferred_id"]]
            decisions.append(
                {
                    "review_item_id": review_id,
                    "item_type": "DEFERRED_NO_EDGE",
                    "deferred_id": item["deferred_id"],
                    "source_id": item["source_id"],
                    "accepted_outcome": "DEFERRED_NO_EDGE",
                    "disposition": "ACCEPT_PROPOSED",
                    "notes": "Accepted as DEFERRED_NO_EDGE; the source remains in the reading list and no source edge is authorized or created by this decision.",
                    "change_requests": [],
                    "typed_edge_created": False,
                    "edge_warrant_created": False,
                }
            )
            checklist_rows.append(
                f"- [x] `{review_id}` — `ACCEPT_PROPOSED` preserves `DEFERRED_NO_EDGE` for `{item['source_id']}`."
            )

    if coverage["CB-COMPOBS-009"]["active_proposal_ids"]:
        raise RuntimeError("CB-COMPOBS-009 unexpectedly has an active proposal")

    counts = {
        "review_items": 25,
        "accepted_items": 25,
        "accepted_active_proposals": 13,
        "accepted_positive_bounded_proposals": 7,
        "accepted_non_positive_boundary_proposals": 6,
        "accepted_deferred_no_edge_routes": 12,
        "revisions_requested": 0,
        "rejections": 0,
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrant_changes": 0,
        "graph_mutations": 0,
        "score_changes": 0,
        "brittleness_recalculations": 0,
        "fault_status_changes": 0,
        "fault_closures": 0,
    }
    record = {
        "package_id": PACKAGE_ID,
        "record_status": STATUS,
        "parent_manifest_sha256": PARENT_HASHES[
            "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/manifest.json"
        ],
        "reviewer": {
            "reviewer_id": "zac-nickens",
            "confirmation": "agreed. accepted",
            "reviewed_at": REVIEWED_AT,
        },
        "items": decisions,
        "overall_disposition": "ACCEPT_ALL_25_AS_PROPOSED",
        "attestation": {
            "all_twenty_five_items_reviewed": True,
            "all_thirteen_active_proposals_accepted_exactly_as_written": True,
            "all_twelve_no_edge_routes_preserved": True,
            "six_non_positive_boundaries_preserved": True,
            "cb_compobs_009_preserved_without_external_edge": True,
            "subalgebra_terminology_remains_withheld": True,
            "no_edge_or_warrant_created": True,
            "reviewer_signature": "zac-nickens: agreed. accepted",
        },
        "integration_state": {
            "eligible_for_separate_typed_edge_integration": True,
            "typed_edge_integration_executed": False,
            "next_gate": NEXT_GATE,
        },
        "authority": AUTHORITY,
    }
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "overall_disposition": "ACCEPT_ALL_25_AS_PROPOSED",
        "reviewed_at": REVIEWED_AT,
        "authority": AUTHORITY,
    }
    checklist = """# Computational Observability Completed Typed Source-Edge Review

Reviewer: Zac Nickens  
Confirmation: `agreed. accepted`  
Recorded: `2026-08-26T19:02:13-05:00`

## Item decisions

""" + "\n".join(checklist_rows) + """

## Boundary attestations

- [x] All thirteen active proposals are accepted exactly as written.
- [x] All twelve deferred items remain `DEFERRED_NO_EDGE`.
- [x] The six non-positive relations remain non-positive and do not count as node support.
- [x] `CB-COMPOBS-009` remains without an external edge.
- [x] The term `computational subalgebra` remains withheld pending a carrier, operations, and closure proof.
- [x] This decision creates no typed edge, edge warrant, node warrant, graph change, score change, brittleness calculation, fault change, or monograph edit.
"""
    summary = """# Computational Observability Human Review Decision

## Decision

Zac accepted all twenty-five review items as proposed.

- Thirteen active source-to-claim proposals are accepted exactly as written.
- Seven remain narrowly positive precedents.
- Six remain non-positive background, rival, or limitation relations.
- Twelve sources remain explicit no-edge routes.
- No revision or rejection was requested.

## Effect

This completes human review and opens a separate typed-edge integration-overlay gate. It does not itself create a source edge, select a source as support, grant a warrant, insert the proposed node into the graph, change a score, close a fault, edit the monograph, authorize publication, commit, or push.
"""
    readme = f"""# Computational Observability Typed Source-Edge Review Decision v0.1

This locked package records Zac Nickens's `agreed. accepted` decision for all twenty-five items in the parent review package.

The accepted set contains thirteen active proposals and twelve preserved no-edge routes. All proposal wording, polarity, limitations, prohibited inferences, and rejection conditions remain unchanged.

No typed edge or warrant is created here. The next gate is `{NEXT_GATE}`.
"""

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "decision-record.json", record)
    write_json(PACKAGE / "decision-state.json", state)
    (PACKAGE / "reviewer-completed-checklist.md").write_text(checklist, encoding="utf-8")
    (PACKAGE / "decision-summary.md").write_text(summary, encoding="utf-8")
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    content_names = [
        "README.md",
        "decision-record.json",
        "decision-state.json",
        "decision-summary.md",
        "reviewer-completed-checklist.md",
    ]
    manifest = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "files": {name: sha256(PACKAGE / name) for name in content_names},
        "counts": counts,
        "authority": AUTHORITY,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "parent_hashes": PARENT_HASHES,
        "files_sha256": {name: sha256(PACKAGE / name) for name in content_names},
        "counts": counts,
        "review_evidence": {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": "agreed. accepted",
            "reviewed_at": REVIEWED_AT,
            "all_twenty_five_items_reviewed": True,
            "overall_authority_boundary_accepted": True,
        },
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "decision.lock.json", lock)


if __name__ == "__main__":
    build()

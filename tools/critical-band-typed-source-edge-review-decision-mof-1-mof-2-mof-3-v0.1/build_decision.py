#!/usr/bin/env python3
"""Build the accepted MOF-family typed source-edge review decision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
PARENT = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-review-decision-mof-1-mof-2-mof-3-v0.1"
)

PACKAGE_ID = "critical-band-typed-source-edge-review-decision-mof-1-mof-2-mof-3-v0.1"
STATUS = "MOF123_TYPED_SOURCE_EDGE_REVIEW_COMPLETE_ALL_14_ACCEPTED"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_INTEGRATION_OVERLAY"
REVIEWED_AT = "2026-08-27T20:19:37-05:00"
CONFIRMATION = "I accept all 14 MOF typed source-edge review items as proposed"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "5bdac5a005ab8c1d2595e8326bcf82d7c07545fe20da91ce4e7d97688d2cd9fb",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/edge-proposals.lock.json":
        "376a47549dd3d2c20870e50657fc530189439f7c223f8a34e5615cb7d85091d0",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/edge-proposal-contract.json":
        "ae89ec42d08e99891702bacc0aba4f284e53fd56bcde8040656bb1dbc1136b7e",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/decision-record.template.json":
        "7bdfdd89d0bceba8b637eeaf34ba82e55f1256812ad0978369f91bee920e651c",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/review-items.jsonl":
        "ef398dfc077a3398ad348d2f4084bf8ed75dd4bc865df5b7be6a50582f50b8ff",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/review-checklist.md":
        "b08b5a2f292da7c30b4aa5543788d66c808f6f9c10370b29ae6497131ce3e5dd",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/claim-fragments.jsonl":
        "020c90d5b1d3c6e88f24b0bf3600aec3430ca52b230fbc433a5266588090ad71",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/typed-source-edge-proposals.jsonl":
        "8cf5f37cea7ed7bedf2aa5334200549fec22fc00bed49e1692ae9040b45b7ae2",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/deferred-no-edge-routes.jsonl":
        "9c8948c2d46284b924e0739f9bbb08e977baab56a2d2248bc9ebb432fad435b8",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/source-appraisal-readback.jsonl":
        "c63db7d5c5a6e6ba4f165549d61d756e2a20fd30e3605ed600bbe0a6a519b138",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/fault-routing-readback.jsonl":
        "9684ad079b73df0c2a7e7dc721a2a334090f5e46f4cd31a026b4332045a19cb2",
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
    proposals = {row["proposal_id"]: row for row in read_jsonl(PARENT / "typed-source-edge-proposals.jsonl")}
    deferred = {row["deferred_id"]: row for row in read_jsonl(PARENT / "deferred-no-edge-routes.jsonl")}
    if len(review_items) != 14:
        raise RuntimeError("expected 14 parent review items")

    decisions = []
    checklist_rows = []
    for item in review_items:
        review_id = item["review_item_id"]
        if item["item_type"] == "ACTIVE_EDGE_PROPOSAL":
            parent = proposals[item["proposal_id"]]
            decisions.append({
                "review_item_id": review_id,
                "item_type": "ACTIVE_EDGE_PROPOSAL",
                "proposal_id": item["proposal_id"],
                "node_id": item["node_id"],
                "source_id": item["source_id"],
                "claim_fragment_id": item["claim_fragment_id"],
                "accepted_relation_type": parent["proposed_relation_type"],
                "accepted_polarity": parent["polarity"],
                "disposition": "ACCEPT_PROPOSED",
                "notes": "Accepted exactly as written, including scope, limitation, prohibited inferences, and rejection conditions.",
                "change_requests": [],
                "typed_edge_created": False,
                "edge_warrant_created": False,
            })
            checklist_rows.append(
                f"- [x] `{review_id}` — `ACCEPT_PROPOSED` — `{item['proposal_id']}` / `{item['source_id']}` / `{parent['proposed_relation_type']}`."
            )
        else:
            parent = deferred[item["deferred_id"]]
            decisions.append({
                "review_item_id": review_id,
                "item_type": "DEFERRED_NO_EDGE",
                "deferred_id": item["deferred_id"],
                "node_id": item["node_id"],
                "source_id": item["source_id"],
                "accepted_outcome": "DEFERRED_NO_EDGE",
                "disposition": "ACCEPT_PROPOSED",
                "notes": "Accepted as DEFERRED_NO_EDGE; the source remains in the reading list and no source edge is authorized or created by this decision.",
                "change_requests": [],
                "typed_edge_created": False,
                "edge_warrant_created": False,
            })
            checklist_rows.append(
                f"- [x] `{review_id}` — `ACCEPT_PROPOSED` preserves `DEFERRED_NO_EDGE` for `{item['source_id']}`."
            )

    counts = {
        "review_items": 14,
        "accepted_items": 14,
        "accepted_active_proposals": 11,
        "accepted_positive_bounded_proposals": 9,
        "accepted_non_positive_boundary_proposals": 2,
        "accepted_deferred_no_edge_routes": 3,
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
            "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/manifest.json"
        ],
        "reviewer": {
            "reviewer_id": "zac-nickens",
            "confirmation": CONFIRMATION,
            "reviewed_at": REVIEWED_AT,
        },
        "items": decisions,
        "overall_disposition": "ACCEPT_ALL_14_AS_PROPOSED",
        "attestation": {
            "all_fourteen_items_reviewed": True,
            "all_eleven_active_proposals_accepted_exactly_as_written": True,
            "all_three_no_edge_routes_preserved": True,
            "all_nine_positive_relations_remain_bounded": True,
            "both_non_positive_boundaries_preserved": True,
            "mof_world_and_formation_remain_distinct": True,
            "mof2_formula_equivalence_remains_unproven": True,
            "mof3_general_claim_remains_e0_and_proxy_link_unresolved": True,
            "no_edge_or_warrant_created": True,
            "reviewer_signature": f"zac-nickens: {CONFIRMATION}",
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
        "overall_disposition": "ACCEPT_ALL_14_AS_PROPOSED",
        "reviewed_at": REVIEWED_AT,
        "mof1_status": "E0_DEFINITION_FULL_TYPED_RELATION_UNSUPPORTED",
        "mof2_status": "E0_MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT",
        "mof3_status": "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED",
        "authority": AUTHORITY,
    }
    checklist = f"""# MOF-1 / MOF-2 / MOF-3 Completed Typed Source-Edge Review

Reviewer: Zac Nickens  
Confirmation: `{CONFIRMATION}`  
Recorded: `{REVIEWED_AT}`

## Item decisions

""" + "\n".join(checklist_rows) + """

## Boundary attestations

- [x] All eleven active proposals are accepted exactly as written.
- [x] All three deferred items remain `DEFERRED_NO_EDGE`.
- [x] The two non-positive relationships remain non-positive and do not count as node support.
- [x] MOF-world and MOF-formation remain distinct.
- [x] The internal MOF-2 distance constructions remain unproven-equivalent.
- [x] The general MOF-3 claim remains E0 and the internal E2-proxy link remains unresolved.
- [x] This decision creates no typed edge, edge warrant, node warrant, graph change, score change, brittleness calculation, fault change, or monograph edit.
"""
    summary = """# MOF-Family Human Review Decision

## Decision

Zac accepted all fourteen review items as proposed.

- Eleven active source-to-claim proposals are accepted exactly as written.
- Nine remain narrowly positive precedents.
- Two remain non-positive limitation relations.
- Three supplemental sources remain explicit no-edge routes.
- No revision or rejection was requested.

## Effect

This completes human review and opens a separate typed-edge integration-overlay gate. It does not itself create a source edge, select a source as graph support, grant a warrant, change a node stage, change a score, recalculate brittleness, bind or close a fault, edit the monograph, authorize publication, commit, or push.
"""
    readme = f"""# MOF-Family Typed Source-Edge Review Decision v0.1

This locked package records Zac Nickens's exact acceptance of all fourteen items in the parent MOF-1 / MOF-2 / MOF-3 review package.

The accepted set contains eleven active proposals and three preserved no-edge routes. All wording, polarity, limitations, prohibited inferences, and rejection conditions remain unchanged.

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
            "reviewer_confirmation": CONFIRMATION,
            "reviewed_at": REVIEWED_AT,
            "all_fourteen_items_reviewed": True,
            "overall_authority_boundary_accepted": True,
        },
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "decision.lock.json", lock)

    print(json.dumps({"package": str(PACKAGE), "status": STATUS, "counts": counts, "next_gate": NEXT_GATE}, indent=2))


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""Build the accepted MOF-family edge-warrant review decision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = ROOT / "projects/structural-observability-theory/research-monograph"
REVIEW = MONOGRAPH / "critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1"
PACKAGE = MONOGRAPH / "critical-band-typed-source-edge-warrant-review-decision-mof-1-mof-2-mof-3-v0.1"

PACKAGE_ID = "critical-band-typed-source-edge-warrant-review-decision-mof-1-mof-2-mof-3-v0.1"
STATUS = "MOF123_EDGE_WARRANT_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_WARRANT_INTEGRATION_ARTIFACT"
REVIEWED_AT = "2026-08-28T04:35:54-05:00"
USER_CONFIRMATION = "accepted"

PARENT_HASHES = {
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

NODE_STATUSES = {
    "MOF-1": "E0_DEFINITION_FULL_TYPED_RELATION_UNSUPPORTED",
    "MOF-2": "E0_MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT",
    "MOF-3": "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED",
}

AUTHORITY = {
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

DECISION_AUTHORITY = {
    "typed_relations_integrated_by_parent": True,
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

    register = read_jsonl(REVIEW / "warrant-review-register.jsonl")
    deferred = read_jsonl(REVIEW / "deferred-warrant-gaps.jsonl")
    if len(register) != 11 or len(deferred) != 3:
        raise RuntimeError("unexpected MOF warrant-review roster")

    decisions: list[dict[str, Any]] = []
    for item in register:
        boundary = item["proposed_warrant_class"] == "BOUNDARY_RELATION_WARRANT"
        qualifier = (
            "It remains a zero-positive-support boundary relation."
            if boundary
            else "It remains limited to the named relation and does not warrant the full node."
        )
        decisions.append(
            {
                "id": item["warrant_review_id"],
                "edge_id": item["edge_id"],
                "disposition": "ACCEPT_PROPOSED",
                "notes": (
                    f"Accepted exactly as proposed as {item['proposed_warrant_class']}. "
                    f"{qualifier} The recorded scope, limitation, prohibited inferences, and rejection conditions remain binding."
                ),
                "change_requests": [],
            }
        )

    decision = {
        "artifact": "critical-band-mof123-edge-warrant-review-decision-v0.1",
        "version": "v0.1",
        "record_status": "REVIEW_COMPLETE",
        "parent_contract_sha256": PARENT_HASHES[
            "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1/warrant-review-contract.json"
        ],
        "reviewer": {"reviewer_id": "zac-nickens", "reviewed_at": REVIEWED_AT},
        "review_items": decisions,
        "overall_disposition": "ACCEPT_MOF123_EDGE_WARRANT_REVIEW",
        "overall_rationale": (
            "Accept all eleven recommendations exactly as proposed: two bounded architecture, one bounded conceptual, "
            "three bounded method, three bounded empirical, and two zero-positive-support boundary warrant recommendations. "
            "The three no-edge sources remain ineligible. Acceptance opens only a separate warrant-integration gate and grants no warrant by itself."
        ),
        "attestation": {
            "all_eleven_items_reviewed": True,
            "positive_and_boundary_classes_kept_separate": True,
            "all_three_no_edge_sources_remain_ineligible": True,
            "mof1_full_typed_relation_withheld": True,
            "mof2_formula_equivalence_remains_unproven": True,
            "mof3_general_claim_and_proxy_gap_remain_unresolved": True,
            "downstream_gates_remain_closed": True,
            "reviewer_signature": (
                "Zac Nickens explicitly accepted all eleven recommendations as proposed by replying 'accepted' "
                "in the active Codex task on 2026-08-28."
            ),
        },
        "authority_boundary": DECISION_AUTHORITY,
    }
    counts = {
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
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "reviewed_at": REVIEWED_AT,
        "overall_disposition": "ACCEPT_MOF123_EDGE_WARRANT_REVIEW",
        "counts": counts,
        "node_statuses": NODE_STATUSES,
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "authority": AUTHORITY,
    }
    readme = f"""# MOF-1 / MOF-2 / MOF-3 Edge-Warrant Review Decision v0.1

This locked package records Zac Nickens's explicit `accepted` instruction for all eleven recommendations in the parent warrant-review package.

The accepted set contains two bounded architecture, one bounded conceptual, three bounded method, three bounded empirical, and two zero-positive-support boundary warrant recommendations. Kocák, TarMAC, and RSA remain no-edge and warrant-ineligible.

Acceptance completes human review and opens `{NEXT_GATE}`. It does not grant a warrant, support a full MOF node, change a node stage, modify the graph, change scores or brittleness, alter faults, edit the monograph, authorize publication, commit, or push.
"""
    instruction = """# Reviewer Instruction

## Verbatim instruction

> accepted

Received from Zac Nickens in the active Codex task on 2026-08-28, immediately after the eleven-item review package and explicit accept-all recommendation were presented.

## Bounded interpretation

The instruction accepts all eleven pending recommendations exactly as written in the frozen parent review package. It completes human review and makes those accepted decisions eligible inputs to a separately built warrant-integration artifact.

It does not grant any warrant in this package or alter a node warrant or stage, the graph, scores, brittleness, faults, monograph, scientific-result status, publication status, commit state, or remote Git state.
"""
    summary = """# MOF Edge-Warrant Review Decision Summary

Zac accepted all eleven relation-warrant recommendations as proposed.

- Nine recommendations remain narrowly positive relation warrants.
- Two Grebe recommendations remain non-positive boundary warrants and count as zero positive support.
- Kocák, TarMAC, and RSA remain ineligible because they have no typed edge.
- No revision or rejection was requested.
- The full MOF-1 relation, MOF-2 formula equivalence, and general MOF-3 claim remain unsupported or unresolved at their recorded boundaries.

This is review completion only. Warrant integration remains a separate unexecuted gate.
"""

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "decision-record.json", decision)
    write_json(PACKAGE / "decision-state.json", state)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    (PACKAGE / "reviewer-instruction.md").write_text(instruction, encoding="utf-8")
    (PACKAGE / "decision-summary.md").write_text(summary, encoding="utf-8")

    content_names = [
        "README.md", "reviewer-instruction.md", "decision-record.json",
        "decision-state.json", "decision-summary.md",
    ]
    content_hashes = {name: sha256(PACKAGE / name) for name in content_names}
    manifest = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "files": content_hashes,
        "counts": counts,
        "node_statuses": NODE_STATUSES,
        "authority": AUTHORITY,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "parent_hashes": PARENT_HASHES,
        "files_sha256": content_hashes,
        "review_evidence": {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": USER_CONFIRMATION,
            "interpreted_scope": "all eleven MOF edge-warrant review recommendations exactly as proposed",
            "reviewed_at": REVIEWED_AT,
            "all_eleven_items_reviewed": True,
        },
        "counts": counts,
        "node_statuses": NODE_STATUSES,
        "overall_disposition": "ACCEPT_MOF123_EDGE_WARRANT_REVIEW",
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "decision.lock.json", lock)


if __name__ == "__main__":
    build()

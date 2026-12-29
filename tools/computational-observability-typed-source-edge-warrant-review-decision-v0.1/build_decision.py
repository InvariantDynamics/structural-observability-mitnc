#!/usr/bin/env python3
"""Build the accepted COMPOBS-1 edge-warrant review decision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
REVIEW = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-decision-v0.1"
)

PACKAGE_ID = "computational-observability-typed-source-edge-warrant-review-decision-v0.1"
STATUS = "COMPOBS_EDGE_WARRANT_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_COMPOBS_1_TYPED_SOURCE_EDGE_WARRANT_INTEGRATION_ARTIFACT"
REVIEWED_AT = "2026-08-27T05:18:30-05:00"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/warrant-review-contract.json":
        "7819cfee4d9dbd4b81a89f63f07e67db3ed603e457b38a6f73fc678040771248",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/review.lock.json":
        "12aea9468e4e7aacf76f5d646385948c86391d064aeb5722c87cac816adfe7ed",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/manifest.json":
        "ddeda009b80dd99f57ef1d80ee69d4aae500929fd94fe62e8e7d6d4806827310",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/decision-record.schema.json":
        "032522a77269df5fab1bfddd6533a7c9ff3ad87890b90c87e3da379e4570bb00",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/decision-record.template.json":
        "635b4af22ed809e39ff6198382ca0c312d10da19a40050ebc16ef709730f69e6",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/warrant-review-register.jsonl":
        "9920ee2094353b8b82886cd0b6d9681a348dd3560460fe2ecc1d3463b6e0d8d3",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/review-checklist.md":
        "43ab451f7902953720cb24dada71b6f317a9cf00fc9ef456d30d00b901b1ea79",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/deferred-warrant-gaps.jsonl":
        "bb6c685336e2be92801a850a4195e61cfff259bb4b1b7880835f786e9af197a2",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/review-state.json":
        "e4c67e6f37d9636f974d28fa9f6d7d86b95059325f6b6bb019fd3ddbec21be09",
}

AUTHORITY = {
    "typed_relations_integrated_by_parent": True,
    "human_edge_warrant_review_completed": True,
    "eligible_for_separate_warrant_integration": True,
    "warrant_integration_executed": False,
    "external_source_warrants_granted": False,
    "edge_warrants_granted": False,
    "full_node_claim_supported": False,
    "node_warrants_changed": False,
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
    key: value
    for key, value in AUTHORITY.items()
    if key not in {
        "human_edge_warrant_review_completed",
        "eligible_for_separate_warrant_integration",
        "warrant_integration_executed",
    }
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    register = read_jsonl(REVIEW / "warrant-review-register.jsonl")
    deferred = read_jsonl(REVIEW / "deferred-warrant-gaps.jsonl")
    if len(register) != 13 or len(deferred) != 12:
        raise RuntimeError("unexpected review roster")

    decisions = []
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
                    f"{qualifier} The recorded limitation, prohibited inferences, and rejection conditions remain binding."
                ),
                "change_requests": [],
            }
        )

    decision = {
        "artifact": "computational-observability-edge-warrant-review-decision-v0.1",
        "version": "v0.1",
        "record_status": "REVIEW_COMPLETE",
        "parent_contract_sha256": PARENT_HASHES[
            "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/warrant-review-contract.json"
        ],
        "reviewer": {
            "reviewer_id": "zac-nickens",
            "reviewed_at": REVIEWED_AT,
        },
        "review_items": decisions,
        "overall_disposition": "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW",
        "overall_rationale": "Accept all thirteen recommendations exactly as proposed: four bounded formal, two bounded method, one bounded engineering, and six zero-positive-support boundary warrant recommendations. The twelve no-edge sources remain ineligible. Acceptance opens only a separate warrant-integration gate and grants no warrant by itself.",
        "attestation": {
            "all_thirteen_items_reviewed": True,
            "positive_and_boundary_classes_kept_separate": True,
            "full_node_warrant_withheld": True,
            "downstream_gates_remain_closed": True,
            "reviewer_signature": "Zac Nickens explicitly accepted all thirteen recommendations as proposed by replying 'accepted' in the active Codex task on 2026-08-27.",
        },
        "authority_boundary": DECISION_AUTHORITY,
    }
    counts = {
        "review_items": 13,
        "accepted_items": 13,
        "accepted_bounded_formal_warrants": 4,
        "accepted_bounded_method_warrants": 2,
        "accepted_bounded_engineering_warrants": 1,
        "accepted_boundary_relation_warrants": 6,
        "accepted_positive_support_relations": 7,
        "accepted_non_positive_boundary_relations": 6,
        "deferred_ineligible_sources": 12,
        "edge_warrants": 0,
        "node_warrant_changes": 0,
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
        "overall_disposition": "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW",
        "counts": counts,
        "authority": AUTHORITY,
    }
    readme = f"""# Computational Observability Edge-Warrant Review Decision v0.1

This locked package records Zac Nickens's explicit `accepted` instruction for all thirteen recommendations in the parent warrant-review package.

The accepted set contains four bounded formal, two bounded method, one bounded engineering, and six zero-positive-support boundary warrant recommendations. All twelve no-edge sources remain warrant-ineligible.

Acceptance completes human review and opens `{NEXT_GATE}`. It does not grant a warrant, support the full node, modify the graph, change scores or brittleness, alter faults, edit the monograph, authorize publication, commit, or push.
"""
    instruction = """# Reviewer Instruction

## Verbatim instruction

> accepted

Received from Zac Nickens in the active Codex task on 2026-08-27.

## Bounded interpretation

The instruction accepts all thirteen pending recommendations exactly as written in the frozen parent review package. It completes human review and makes those accepted decisions eligible inputs to a separately built warrant-integration artifact.

It does not grant any warrant in this package or alter the node, graph, scores, brittleness, faults, monograph, scientific-result status, publication status, commit state, or remote Git state.
"""
    summary = """# Computational Observability Warrant-Review Decision Summary

Zac accepted all thirteen relation-warrant recommendations as proposed.

- Seven recommendations remain narrowly positive relation warrants.
- Six recommendations remain non-positive boundary warrants and count as zero positive support.
- Twelve sources remain ineligible because they have no typed edge.
- No revision or rejection was requested.

This is review completion only. Warrant integration remains a separate unexecuted gate.
"""

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "decision-record.json", decision)
    write_json(PACKAGE / "decision-state.json", state)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    (PACKAGE / "reviewer-instruction.md").write_text(instruction, encoding="utf-8")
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
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "files": content_hashes,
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
        "files_sha256": content_hashes,
        "review_evidence": {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": "accepted",
            "reviewed_at": REVIEWED_AT,
            "all_thirteen_items_reviewed": True,
        },
        "counts": counts,
        "overall_disposition": "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW",
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "decision.lock.json", lock)


if __name__ == "__main__":
    build()

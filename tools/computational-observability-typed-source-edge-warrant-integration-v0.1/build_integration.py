#!/usr/bin/env python3
"""Build exact relation-level COMPOBS-1 edge warrants."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
TYPED = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-integration-v0.1"
)
REVIEW = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-v0.1"
)
DECISION = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-decision-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-integration-v0.1"
)

PACKAGE_ID = "computational-observability-typed-source-edge-warrant-integration-v0.1"
STATUS = "COMPOBS_EDGE_WARRANTS_INTEGRATED_NODE_AND_BRITTLENESS_UNCHANGED"
NEXT_GATE = "BUILD_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW_PACKAGE"
CREATED_AT = "2026-08-27T05:33:26-05:00"
TYPED_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-integration-v0.1"
)
DECISION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-decision-v0.1"
)
PARENT_HASHES = {
    f"{TYPED_RELATIVE}/manifest.json": "4ac4d16ece8863edbdc7cd40c370622cee96fdcc62476279393eecec14a5f408",
    f"{TYPED_RELATIVE}/integration.lock.json": "be42119e19c562e55995dd70c337142d605949c15785169eaaeb1e8f9a2115ef",
    f"{TYPED_RELATIVE}/typed-source-edges.jsonl": "ce08e3a564a3584c7db2c9fda07660b3a7ef40159418bd95efbbe027d2db62dc",
    f"{TYPED_RELATIVE}/deferred-no-edge-readback.jsonl": "290a929719e72752f774153f8dfa5fee79b49c2a10447efbe9ff70320dee0c1c",
    f"{TYPED_RELATIVE}/boundary-edge-summary.jsonl": "0930c5c9db408ec7175bb1c6b8d6f980515dc39d57ca8aacbb7d2d314c876c00",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/manifest.json":
        "ddeda009b80dd99f57ef1d80ee69d4aae500929fd94fe62e8e7d6d4806827310",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/review.lock.json":
        "12aea9468e4e7aacf76f5d646385948c86391d064aeb5722c87cac816adfe7ed",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/warrant-review-register.jsonl":
        "9920ee2094353b8b82886cd0b6d9681a348dd3560460fe2ecc1d3463b6e0d8d3",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/deferred-warrant-gaps.jsonl":
        "bb6c685336e2be92801a850a4195e61cfff259bb4b1b7880835f786e9af197a2",
    f"{DECISION_RELATIVE}/manifest.json": "b58408fde0fa0fa6daa88c18304c1ad9d3118755d06953e2bb69b24bd924a929",
    f"{DECISION_RELATIVE}/decision.lock.json": "5f3e883236357e833d93e84cc96e55edf532192d7d5989e8593b8e5ef06206e7",
    f"{DECISION_RELATIVE}/decision-record.json": "f86aa6fea3a2ff23024afab72cb4a5304811b412d51e03f707242f72223f901a",
}

AUTHORITY = {
    "typed_relations_integrated_by_parent": True,
    "human_edge_warrant_review_completed_by_parent": True,
    "edge_warrants_integrated": True,
    "external_source_warrants_granted": False,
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


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise RuntimeError(f"expected object: {path}")
    return value


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, values: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n" for value in values),
        encoding="utf-8",
    )


def edge_authority(positive: bool) -> dict[str, bool]:
    return {
        "typed_edge_already_present": True,
        "edge_warrant_granted": True,
        "positive_support_allowed": positive,
        "external_source_warrant_granted": False,
        "full_node_claim_supported": False,
        "node_warrant_changed": False,
        "claim_graph_modified": False,
        "score_changed": False,
        "brittleness_recalculated": False,
        "fault_status_changed": False,
        "fault_closed": False,
        "monograph_edited": False,
        "scientific_result_created": False,
        "publication_authorized": False,
    }


def warrant_schema() -> dict[str, Any]:
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:computational-observability:edge-warrant:v0.1",
        "type": "object",
        "additionalProperties": False,
        "required": [
            "record_version", "warrant_id", "integration_status", "warrant_review_id",
            "edge_id", "proposal_id", "claim_fragment_id", "node_id", "boundary_id",
            "exact_internal_claim", "internal_anchor_ids", "external_source_id",
            "source_excerpt_id", "source_locator", "source_citation", "relation_type",
            "polarity", "warrant_class", "positive_support_counting", "warrant_scope",
            "scope_statement", "limitation", "prohibited_inferences",
            "rejection_conditions", "typed_edge_binding", "review_decision_binding",
            "warrant_status", "authority_boundary",
        ],
        "properties": {
            "record_version": {"const": "computational-observability-edge-warrant.v0.1"},
            "warrant_id": {"type": "string", "pattern": "^COMPOBS-EDGE-WARRANT-[0-9]{4}$"},
            "integration_status": {"const": "EDGE_WARRANT_INTEGRATED_FOR_EXACT_RELATION_ONLY"},
            "warrant_review_id": {"type": "string", "pattern": "^COMPOBS-EWARRANT-REV-[0-9]{2}$"},
            "edge_id": {"type": "string", "pattern": "^COMPOBS-TYPED-EDGE-[0-9]{4}$"},
            "proposal_id": {"type": "string", "pattern": "^COMPOBS-EDGE-PROP-[0-9]{4}$"},
            "claim_fragment_id": {"type": "string", "pattern": "^COMPOBS-FRAGMENT-[0-9]{2}$"},
            "node_id": {"const": "PROPOSED-COMPOBS-1"},
            "boundary_id": {"type": "string", "pattern": "^CB-COMPOBS-[0-9]{3}$"},
            "exact_internal_claim": {"type": "string", "minLength": 1},
            "internal_anchor_ids": {"type": "array", "items": {"type": "string"}, "minItems": 1, "uniqueItems": True},
            "external_source_id": {"type": "string", "pattern": "^EXT-COMPOBS-"},
            "source_excerpt_id": {"type": "string", "pattern": "^EXCERPT-COMPOBS-"},
            "source_locator": {"type": "string", "minLength": 1},
            "source_citation": {"type": "string", "minLength": 1},
            "relation_type": {
                "enum": [
                    "BOUNDED_FORMAL_PRECEDENT", "BOUNDED_METHOD_SUPPORT",
                    "BOUNDED_ENGINEERING_PRECEDENT", "BOUNDARY_OR_LIMITATION",
                    "RIVAL_OR_NULL_BOUNDARY", "BACKGROUND_CONTEXT_BOUNDARY",
                ]
            },
            "polarity": {"enum": ["POSITIVE_BOUNDED", "NON_POSITIVE_BOUNDARY"]},
            "warrant_class": {
                "enum": [
                    "BOUNDED_FORMAL_WARRANT", "BOUNDED_METHOD_WARRANT",
                    "BOUNDED_ENGINEERING_WARRANT", "BOUNDARY_RELATION_WARRANT",
                ]
            },
            "positive_support_counting": {"type": "boolean"},
            "warrant_scope": {"type": "string", "minLength": 1},
            "scope_statement": {"type": "string", "minLength": 1},
            "limitation": {"type": "string", "minLength": 1},
            "prohibited_inferences": {"type": "array", "items": {"type": "string", "minLength": 1}, "minItems": 1},
            "rejection_conditions": {"type": "array", "items": {"type": "string", "minLength": 1}, "minItems": 1},
            "typed_edge_binding": {
                "type": "object",
                "additionalProperties": False,
                "required": ["path", "sha256", "edge_id"],
                "properties": {
                    "path": {"const": f"{TYPED_RELATIVE}/typed-source-edges.jsonl"},
                    "sha256": {"const": PARENT_HASHES[f"{TYPED_RELATIVE}/typed-source-edges.jsonl"]},
                    "edge_id": {"type": "string", "pattern": "^COMPOBS-TYPED-EDGE-[0-9]{4}$"},
                },
            },
            "review_decision_binding": {
                "type": "object",
                "additionalProperties": False,
                "required": ["path", "sha256", "warrant_review_id", "disposition"],
                "properties": {
                    "path": {"const": f"{DECISION_RELATIVE}/decision-record.json"},
                    "sha256": {"const": PARENT_HASHES[f"{DECISION_RELATIVE}/decision-record.json"]},
                    "warrant_review_id": {"type": "string", "pattern": "^COMPOBS-EWARRANT-REV-[0-9]{2}$"},
                    "disposition": {"const": "ACCEPT_PROPOSED"},
                },
            },
            "warrant_status": {
                "enum": [
                    "GRANTED_FOR_BOUNDED_POSITIVE_RELATION_ONLY",
                    "GRANTED_AS_NON_POSITIVE_BOUNDARY_ONLY",
                ]
            },
            "authority_boundary": {
                "type": "object",
                "additionalProperties": False,
                "required": list(edge_authority(True)),
                "properties": {
                    "typed_edge_already_present": {"const": True},
                    "edge_warrant_granted": {"const": True},
                    "positive_support_allowed": {"type": "boolean"},
                    **{
                        key: {"const": False}
                        for key in edge_authority(True)
                        if key not in {
                            "typed_edge_already_present",
                            "edge_warrant_granted",
                            "positive_support_allowed",
                        }
                    },
                },
            },
        },
    }


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    edges = {item["edge_id"]: item for item in read_jsonl(TYPED / "typed-source-edges.jsonl")}
    review = {item["warrant_review_id"]: item for item in read_jsonl(REVIEW / "warrant-review-register.jsonl")}
    decision = read_json(DECISION / "decision-record.json")
    decisions = {item["id"]: item for item in decision["review_items"]}
    typed_deferred = {item["deferred_id"]: item for item in read_jsonl(TYPED / "deferred-no-edge-readback.jsonl")}
    review_deferred = {item["deferred_id"]: item for item in read_jsonl(REVIEW / "deferred-warrant-gaps.jsonl")}
    typed_summaries = read_jsonl(TYPED / "boundary-edge-summary.jsonl")
    if len(edges) != 13 or len(review) != 13 or len(decisions) != 13:
        raise RuntimeError("unexpected accepted warrant roster")

    warrants: list[dict[str, Any]] = []
    for index in range(1, 14):
        edge_id = f"COMPOBS-TYPED-EDGE-{index:04d}"
        review_id = f"COMPOBS-EWARRANT-REV-{index:02d}"
        edge = edges[edge_id]
        proposal = review[review_id]
        accepted = decisions[review_id]
        if accepted["disposition"] != "ACCEPT_PROPOSED":
            raise RuntimeError(f"review item not accepted: {review_id}")
        positive = proposal["positive_support_counting"]
        warrants.append(
            {
                "record_version": "computational-observability-edge-warrant.v0.1",
                "warrant_id": f"COMPOBS-EDGE-WARRANT-{index:04d}",
                "integration_status": "EDGE_WARRANT_INTEGRATED_FOR_EXACT_RELATION_ONLY",
                "warrant_review_id": review_id,
                "edge_id": edge_id,
                "proposal_id": edge["proposal_id"],
                "claim_fragment_id": edge["claim_fragment_id"],
                "node_id": edge["node_id"],
                "boundary_id": edge["boundary_id"],
                "exact_internal_claim": edge["claim_fragment_text"],
                "internal_anchor_ids": edge["internal_anchor_ids"],
                "external_source_id": edge["external_source_id"],
                "source_excerpt_id": edge["source_excerpt_id"],
                "source_locator": edge["source_locator"],
                "source_citation": edge["source_identity"]["citation"],
                "relation_type": edge["relation_type"],
                "polarity": edge["polarity"],
                "warrant_class": proposal["proposed_warrant_class"],
                "positive_support_counting": positive,
                "warrant_scope": proposal["warrant_scope"],
                "scope_statement": edge["scope_statement"],
                "limitation": edge["limitation"],
                "prohibited_inferences": edge["prohibited_inferences"],
                "rejection_conditions": edge["rejection_conditions"],
                "typed_edge_binding": {
                    "path": f"{TYPED_RELATIVE}/typed-source-edges.jsonl",
                    "sha256": PARENT_HASHES[f"{TYPED_RELATIVE}/typed-source-edges.jsonl"],
                    "edge_id": edge_id,
                },
                "review_decision_binding": {
                    "path": f"{DECISION_RELATIVE}/decision-record.json",
                    "sha256": PARENT_HASHES[f"{DECISION_RELATIVE}/decision-record.json"],
                    "warrant_review_id": review_id,
                    "disposition": "ACCEPT_PROPOSED",
                },
                "warrant_status": (
                    "GRANTED_FOR_BOUNDED_POSITIVE_RELATION_ONLY"
                    if positive
                    else "GRANTED_AS_NON_POSITIVE_BOUNDARY_ONLY"
                ),
                "authority_boundary": edge_authority(positive),
            }
        )

    deferred = []
    for deferred_id in sorted(typed_deferred):
        typed_item = typed_deferred[deferred_id]
        review_item = review_deferred[deferred_id]
        deferred.append(
            {
                **typed_item,
                "warrant_review_eligible": review_item["warrant_review_eligible"],
                "ineligibility_reason": review_item["ineligibility_reason"],
                "integration_status": "PRESERVED_NO_EDGE_WARRANT_INELIGIBLE",
                "external_source_warrant_granted": False,
                "edge_warrant_granted": False,
                "node_warrant_changed": False,
            }
        )

    summaries = []
    for typed_summary in typed_summaries:
        boundary_warrants = [item for item in warrants if item["boundary_id"] == typed_summary["boundary_id"]]
        summaries.append(
            {
                "boundary_id": typed_summary["boundary_id"],
                "node_id": typed_summary["node_id"],
                "parent_formulation": typed_summary["parent_formulation"],
                "parent_decision": typed_summary["parent_decision"],
                "edge_ids": [item["edge_id"] for item in boundary_warrants],
                "warrant_ids": [item["warrant_id"] for item in boundary_warrants],
                "relation_warrant_count": len(boundary_warrants),
                "positive_relation_warrant_count": sum(item["positive_support_counting"] for item in boundary_warrants),
                "boundary_relation_warrant_count": sum(not item["positive_support_counting"] for item in boundary_warrants),
                "full_node_claim_supported": False,
                "node_warrant_changed": False,
                "claim_graph_modified": False,
                "brittleness_recalculated": False,
            }
        )

    counts = {
        "selected_nodes": 1,
        "claim_fragments": 13,
        "distinct_active_external_sources": 13,
        "edge_warrants": 13,
        "bounded_formal_warrants": 4,
        "bounded_method_warrants": 2,
        "bounded_engineering_warrants": 1,
        "boundary_relation_warrants": 6,
        "positive_support_edge_warrants": 7,
        "non_positive_boundary_warrants": 6,
        "deferred_ineligible_sources": 12,
        "external_source_warrants": 0,
        "full_node_claim_warrants": 0,
        "node_warrant_changes": 0,
        "graph_mutations": 0,
        "score_changes": 0,
        "brittleness_recalculations": 0,
        "fault_status_changes": 0,
        "fault_closures": 0,
    }
    contract = {
        "artifact": "computational-observability-edge-warrant-integration-contract-v0.1",
        "created_at": CREATED_AT,
        "objective": "Integrate thirteen accepted edge-level warrants for exact COMPOBS-1 claim-source relations without promoting them into source-wide, full-node, graph, score, brittleness, fault, or monograph authority.",
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "integration_rules": [
            "Every warrant binds one accepted human-review item and one frozen typed claim-source relation.",
            "Exact claim, anchors, source, locator, relation type, polarity, scope, limitation, prohibited inferences, and rejection conditions remain unchanged.",
            "Positive warrants count only for their exact bounded relation.",
            "Boundary warrants count as zero positive support.",
            "A relation warrant is not a blanket source warrant or a full-node warrant.",
            "Sources without a typed edge remain warrant-ineligible.",
            "No graph, score, brittleness, fault, monograph, publication, commit, or push state changes here.",
        ],
        "warrant_classes": {
            "BOUNDED_FORMAL_WARRANT": {"positive_support_counting": True, "scope": "Only the exact formal precedent recorded for the relation."},
            "BOUNDED_METHOD_WARRANT": {"positive_support_counting": True, "scope": "Only the exact method or validation precedent recorded for the relation."},
            "BOUNDED_ENGINEERING_WARRANT": {"positive_support_counting": True, "scope": "Only the exact engineering precedent recorded for the relation."},
            "BOUNDARY_RELATION_WARRANT": {"positive_support_counting": False, "scope": "Only the exact limitation, rival, or background boundary; never positive support."},
        },
        "counts": counts,
        "authority": AUTHORITY,
    }
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "authority": AUTHORITY,
    }
    readme = f"""# Computational Observability Typed Source-Edge Warrant Integration v0.1

This locked package integrates thirteen accepted relation-level warrants: four bounded formal, two bounded method, one bounded engineering, and six non-positive boundary warrants.

The warrants apply only to their exact claim-source relations. They do not grant blanket source warrants, support the full proposed node, modify the canonical graph, change scores, recalculate brittleness, alter faults, edit the monograph, authorize publication, commit, or push.

All twelve no-edge sources remain warrant-ineligible. The next gate is `{NEXT_GATE}`.
"""
    event = {
        "event_id": "COMPOBS-EDGE-WARRANT-INTEGRATION-0001",
        "event_type": "EDGE_WARRANTS_INTEGRATED_FOR_EXACT_RELATIONS_ONLY",
        "created_at": CREATED_AT,
        "edge_warrant_count": 13,
        "positive_support_edge_warrant_count": 7,
        "non_positive_boundary_warrant_count": 6,
        "external_source_warrant_count": 0,
        "full_node_claim_warrant_count": 0,
        "node_warrant_changed": False,
        "claim_graph_modified": False,
        "brittleness_recalculated": False,
        "fault_status_changed": False,
        "fault_closed": False,
    }

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "integration-contract.json", contract)
    write_json(PACKAGE / "edge-warrant.schema.json", warrant_schema())
    write_jsonl(PACKAGE / "edge-warrants.jsonl", warrants)
    write_jsonl(PACKAGE / "deferred-no-edge-readback.jsonl", deferred)
    write_jsonl(PACKAGE / "boundary-edge-warrant-summary.jsonl", summaries)
    write_json(PACKAGE / "integration-state.json", state)
    write_jsonl(PACKAGE / "resolution-events.jsonl", [event])
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    content_names = [
        "README.md",
        "integration-contract.json",
        "edge-warrant.schema.json",
        "edge-warrants.jsonl",
        "deferred-no-edge-readback.jsonl",
        "boundary-edge-warrant-summary.jsonl",
        "integration-state.json",
        "resolution-events.jsonl",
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
        "integration_files_sha256": content_hashes,
        "warrant_ids": [item["warrant_id"] for item in warrants],
        "edge_ids": [item["edge_id"] for item in warrants],
        "deferred_ineligible_ids": [item["deferred_id"] for item in deferred],
        "counts": counts,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "integration.lock.json", lock)


if __name__ == "__main__":
    build()

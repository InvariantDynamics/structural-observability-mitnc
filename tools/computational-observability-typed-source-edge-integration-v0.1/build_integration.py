#!/usr/bin/env python3
"""Build the accepted computational-observability typed-edge overlay."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
PROPOSALS = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-proposals-v0.1"
)
DECISION = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-review-decision-v0.1"
)
APPRAISAL = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-external-appraisal-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-integration-v0.1"
)

PACKAGE_ID = "computational-observability-typed-source-edge-integration-v0.1"
STATUS = "COMPOBS_TYPED_SOURCE_EDGES_INTEGRATED_NO_WARRANT"
NEXT_GATE = "BUILD_COMPOBS_1_TYPED_SOURCE_EDGE_WARRANT_REVIEW_PACKAGE"
INTEGRATED_AT = "2026-08-26T19:15:41-05:00"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-review-decision-v0.1/manifest.json":
        "1305a5aa8eeca7b4412a35af604fb6ea56ed551d3c0ddb619ef242198e1d827d",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-review-decision-v0.1/decision.lock.json":
        "b369a932a55ebc1a3fcbf2b32398a710667c92605e14745ca4fc3d7c36c4ad38",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-review-decision-v0.1/decision-record.json":
        "2d81117c6ca030e56319efe29977adc69d50e7292d26f2d402727507dd24466d",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/manifest.json":
        "be5aa180ecef8c186801b952fea0cee19582e65ad5101d81e8d2f2cfa156b485",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/edge-proposals.lock.json":
        "db5e3aba9ba133db3ff65a3b92ef90c37c92109ef640136ff839e541cf305c24",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/typed-source-edge-proposals.jsonl":
        "4bd89f026ef44aca77e7cfd8ad13ff7fa4740b3adf530494256af740e1a2b9a2",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/deferred-no-edge-routes.jsonl":
        "207c5eebcb4f7df8a5a8147443459f4f0c1f2c994eec1472a1bc3dd7db069769",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/boundary-coverage.jsonl":
        "e2b0147ae68001f832c95a949985e44be6a91b3b9d50a98ce0b14f73344d5181",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/claim-fragments.jsonl":
        "dd8409feaee5769369738502616a9a76072375477013b41bd4fc294a508b2c07",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/source-registry.jsonl":
        "00fe5699139667b4371debe9d29d629561c16732bb02c5d8d6ed9fc48d54b5c2",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/full-text-source-appraisals.jsonl":
        "874c936b524c25dbc58a53be366deced59150204975decdaf3f050bbb25beb40",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/source-excerpts.jsonl":
        "2044b08619b0ceb58ad715750461c08a288422641933627f1c0bd43c053d24fb",
}

AUTHORITY = {
    "human_edge_review_completed_by_parent": True,
    "typed_edge_integration_executed": True,
    "typed_source_edges_created": True,
    "integration_is_overlay_only": True,
    "external_source_warrants_granted": False,
    "edge_warrants_created": False,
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

EDGE_AUTHORITY = {
    "typed_edge_created": True,
    "external_source_warrant_granted": False,
    "edge_warrant_created": False,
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
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def write_jsonl(path: Path, values: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n" for value in values),
        encoding="utf-8",
    )


def source_identity(source: dict[str, Any]) -> dict[str, Any]:
    return {
        "citation": source["citation"],
        "doi": source["doi"],
        "landing_page_url": source["landing_page_url"],
        "full_text_url": source["full_text_url"],
        "full_text_access": source["full_text_access"],
        "full_text_sha256": source["full_text_sha256"],
    }


def edge_schema() -> dict[str, Any]:
    relation_types = [
        "BOUNDED_FORMAL_PRECEDENT",
        "BOUNDED_METHOD_SUPPORT",
        "BOUNDED_ENGINEERING_PRECEDENT",
        "BOUNDARY_OR_LIMITATION",
        "RIVAL_OR_NULL_BOUNDARY",
        "BACKGROUND_CONTEXT_BOUNDARY",
    ]
    false_properties = {
        key: {"const": False}
        for key in EDGE_AUTHORITY
        if key != "typed_edge_created"
    }
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:computational-observability:typed-source-edge:v0.1",
        "title": "Computational Observability Typed Source Edge",
        "type": "object",
        "additionalProperties": False,
        "required": [
            "edge_id", "proposal_id", "review_item_id", "node_id",
            "boundary_id", "claim_fragment_id", "claim_fragment_text",
            "vocabulary_ids", "external_source_id", "source_excerpt_id",
            "source_locator", "source_identity", "relation_type", "polarity",
            "positive_support", "scope_statement", "limitation",
            "prohibited_inferences", "rejection_conditions", "internal_anchor_ids",
            "review_disposition", "integration_status", "warrant_status",
            "full_node_claim_supported", "authority_boundary",
        ],
        "properties": {
            "edge_id": {"type": "string", "pattern": "^COMPOBS-TYPED-EDGE-[0-9]{4}$"},
            "proposal_id": {"type": "string", "pattern": "^COMPOBS-EDGE-PROP-[0-9]{4}$"},
            "review_item_id": {"type": "string", "pattern": "^COMPOBS-TEDGE-REV-[0-9]{2}$"},
            "node_id": {"const": "PROPOSED-COMPOBS-1"},
            "boundary_id": {"type": "string", "pattern": "^CB-COMPOBS-[0-9]{3}$"},
            "claim_fragment_id": {"type": "string", "pattern": "^COMPOBS-FRAGMENT-[0-9]{2}$"},
            "claim_fragment_text": {"type": "string", "minLength": 1},
            "vocabulary_ids": {"type": "array", "items": {"type": "string"}, "uniqueItems": True},
            "external_source_id": {"type": "string", "pattern": "^EXT-COMPOBS-"},
            "source_excerpt_id": {"type": "string", "pattern": "^EXCERPT-COMPOBS-"},
            "source_locator": {"type": "string", "minLength": 1},
            "source_identity": {
                "type": "object",
                "additionalProperties": False,
                "required": ["citation", "doi", "landing_page_url", "full_text_url", "full_text_access", "full_text_sha256"],
                "properties": {
                    "citation": {"type": "string", "minLength": 1},
                    "doi": {"type": "string"},
                    "landing_page_url": {"type": "string", "minLength": 1},
                    "full_text_url": {"type": "string", "minLength": 1},
                    "full_text_access": {"type": "string", "minLength": 1},
                    "full_text_sha256": {"type": "string"},
                },
            },
            "relation_type": {"enum": relation_types},
            "polarity": {"enum": ["POSITIVE_BOUNDED", "NON_POSITIVE_BOUNDARY"]},
            "positive_support": {"type": "boolean"},
            "scope_statement": {"type": "string", "minLength": 1},
            "limitation": {"type": "string", "minLength": 1},
            "prohibited_inferences": {"type": "array", "items": {"type": "string", "minLength": 1}, "minItems": 1},
            "rejection_conditions": {"type": "array", "items": {"type": "string", "minLength": 1}, "minItems": 1},
            "internal_anchor_ids": {"type": "array", "items": {"type": "string"}, "minItems": 1, "uniqueItems": True},
            "review_disposition": {"const": "ACCEPT_PROPOSED"},
            "integration_status": {"const": "TYPED_EDGE_CREATED_NO_WARRANT"},
            "warrant_status": {"const": "NO_WARRANT_EDGE_TYPED_ONLY"},
            "full_node_claim_supported": {"const": False},
            "authority_boundary": {
                "type": "object",
                "additionalProperties": False,
                "required": list(EDGE_AUTHORITY),
                "properties": {
                    "typed_edge_created": {"const": True},
                    **false_properties,
                },
            },
        },
    }


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    decision = read_json(DECISION / "decision-record.json")
    decisions = {item["review_item_id"]: item for item in decision["items"]}
    proposals = read_jsonl(PROPOSALS / "typed-source-edge-proposals.jsonl")
    deferred = read_jsonl(PROPOSALS / "deferred-no-edge-routes.jsonl")
    coverage = read_jsonl(PROPOSALS / "boundary-coverage.jsonl")
    sources = {item["source_id"]: item for item in read_jsonl(APPRAISAL / "source-registry.jsonl")}
    appraisals = {item["source_id"]: item for item in read_jsonl(APPRAISAL / "full-text-source-appraisals.jsonl")}

    if len(decisions) != 25 or len(proposals) != 13 or len(deferred) != 12:
        raise RuntimeError("unexpected parent roster")

    edges: list[dict[str, Any]] = []
    for index, proposal in enumerate(proposals, start=1):
        review = decisions[proposal["review_item_id"]]
        if review["disposition"] != "ACCEPT_PROPOSED":
            raise RuntimeError(f"proposal not accepted: {proposal['proposal_id']}")
        if review["accepted_relation_type"] != proposal["proposed_relation_type"]:
            raise RuntimeError(f"relation mismatch: {proposal['proposal_id']}")
        source = sources[proposal["external_source_id"]]
        appraisal = appraisals[proposal["external_source_id"]]
        edges.append(
            {
                "edge_id": f"COMPOBS-TYPED-EDGE-{index:04d}",
                "proposal_id": proposal["proposal_id"],
                "review_item_id": proposal["review_item_id"],
                "node_id": proposal["node_id"],
                "boundary_id": proposal["boundary_id"],
                "claim_fragment_id": proposal["claim_fragment_id"],
                "claim_fragment_text": proposal["claim_fragment_text"],
                "vocabulary_ids": proposal["vocabulary_ids"],
                "external_source_id": proposal["external_source_id"],
                "source_excerpt_id": proposal["source_excerpt_id"],
                "source_locator": proposal["source_locator"],
                "source_identity": source_identity(source),
                "source_appraisal_decision": appraisal["decision"],
                "relation_type": proposal["proposed_relation_type"],
                "polarity": proposal["polarity"],
                "positive_support": proposal["positive_support"],
                "scope_statement": proposal["scope_statement"],
                "limitation": proposal["limitation"],
                "prohibited_inferences": proposal["prohibited_inferences"],
                "rejection_conditions": proposal["rejection_conditions"],
                "internal_anchor_ids": proposal["internal_anchor_ids"],
                "review_disposition": review["disposition"],
                "integration_status": "TYPED_EDGE_CREATED_NO_WARRANT",
                "warrant_status": "NO_WARRANT_EDGE_TYPED_ONLY",
                "full_node_claim_supported": False,
                "authority_boundary": EDGE_AUTHORITY,
            }
        )

    # The schema includes the appraisal decision as an immutable source-lineage field.
    schema = edge_schema()
    schema["required"].insert(13, "source_appraisal_decision")
    schema["properties"]["source_appraisal_decision"] = {"type": "string", "minLength": 1}

    deferred_readback: list[dict[str, Any]] = []
    for item in deferred:
        review = decisions[item["review_item_id"]]
        source = sources[item["external_source_id"]]
        deferred_readback.append(
            {
                "deferred_id": item["deferred_id"],
                "review_item_id": item["review_item_id"],
                "node_id": item["node_id"],
                "external_source_id": item["external_source_id"],
                "source_identity": source_identity(source),
                "reason": item["reason"],
                "future_activation_condition": item["future_activation_condition"],
                "review_disposition": review["disposition"],
                "disposition": "DEFERRED_NO_EDGE",
                "edge_created": False,
                "warrant_status": "NO_WARRANT",
                "node_warrant_changed": False,
            }
        )

    summaries: list[dict[str, Any]] = []
    for item in coverage:
        boundary_edges = [edge for edge in edges if edge["boundary_id"] == item["boundary_id"]]
        summaries.append(
            {
                "boundary_id": item["boundary_id"],
                "node_id": item["node_id"],
                "parent_formulation": item["parent_formulation"],
                "parent_decision": item["parent_decision"],
                "typed_edge_ids": [edge["edge_id"] for edge in boundary_edges],
                "typed_edge_count": len(boundary_edges),
                "positive_bounded_edge_count": sum(edge["polarity"] == "POSITIVE_BOUNDED" for edge in boundary_edges),
                "non_positive_boundary_edge_count": sum(edge["polarity"] == "NON_POSITIVE_BOUNDARY" for edge in boundary_edges),
                "coverage_status": (
                    "TYPED_EDGE_OVERLAY_PRESENT_NO_WARRANT"
                    if boundary_edges
                    else "PRESERVED_INTERNAL_BOUNDARY_NO_EXTERNAL_EDGE"
                ),
                "warrant_status": "NO_WARRANT",
                "node_warrant_changed": False,
                "claim_graph_modified": False,
            }
        )

    counts = {
        "review_items_resolved_by_parent": 25,
        "typed_edges": 13,
        "positive_bounded_relations": 7,
        "non_positive_boundary_relations": 6,
        "distinct_active_external_sources": 13,
        "claim_fragments": 13,
        "preserved_deferred_no_edge_routes": 12,
        "boundaries_with_typed_edges": 8,
        "boundaries_without_external_edge": 1,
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
        "integrated_at": INTEGRATED_AT,
        "counts": counts,
        "authority": AUTHORITY,
    }
    report = """# Computational Observability Typed-Edge Integration Report

## Integrated overlay

The thirteen accepted active proposals are now materialized as typed source-to-claim relations in this package. Seven are narrowly positive precedents and six are non-positive boundary relations. The twelve accepted no-edge routes remain without edges.

## Boundary preserved

This is an overlay, not a mutation of the canonical claim graph. The new relation records have no edge warrants and do not support the full proposed node. They do not change a node warrant, score, brittleness result, fault status, monograph passage, scientific result, publication state, commit, or remote repository.

`CB-COMPOBS-009` remains deliberately without an external edge. The integrated literature does not establish holographic physics, a fundamental rewrite ontology, or Structural Observability superiority over telemetry.
"""
    readme = f"""# Computational Observability Typed Source-Edge Integration v0.1

This locked package materializes the thirteen human-accepted source relations as a separate typed-edge overlay and preserves all twelve accepted `DEFERRED_NO_EDGE` routes.

The edges remain `NO_WARRANT_EDGE_TYPED_ONLY`. The canonical graph and every downstream warrant, score, brittleness, fault, monograph, publication, commit, and push gate remain unchanged.

The next gate is `{NEXT_GATE}`.
"""

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "typed-source-edge.schema.json", schema)
    write_jsonl(PACKAGE / "typed-source-edges.jsonl", edges)
    write_jsonl(PACKAGE / "deferred-no-edge-readback.jsonl", deferred_readback)
    write_jsonl(PACKAGE / "boundary-edge-summary.jsonl", summaries)
    write_json(PACKAGE / "integration-state.json", state)
    (PACKAGE / "integration-report.md").write_text(report, encoding="utf-8")
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    content_names = [
        "README.md",
        "typed-source-edge.schema.json",
        "typed-source-edges.jsonl",
        "deferred-no-edge-readback.jsonl",
        "boundary-edge-summary.jsonl",
        "integration-state.json",
        "integration-report.md",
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
        "typed_edge_ids": [edge["edge_id"] for edge in edges],
        "deferred_no_edge_ids": [item["deferred_id"] for item in deferred_readback],
        "counts": counts,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "integration.lock.json", lock)


if __name__ == "__main__":
    build()

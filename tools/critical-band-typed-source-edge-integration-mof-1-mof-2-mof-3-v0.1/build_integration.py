#!/usr/bin/env python3
"""Build the accepted MOF-1 / MOF-2 / MOF-3 typed-edge overlay."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = ROOT / "projects/structural-observability-theory/research-monograph"
PROPOSALS = MONOGRAPH / "critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1"
DECISION = MONOGRAPH / "critical-band-typed-source-edge-review-decision-mof-1-mof-2-mof-3-v0.1"
APPRAISAL = MONOGRAPH / "critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1"
PACKAGE = MONOGRAPH / "critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1"

PACKAGE_ID = "critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1"
STATUS = "MOF123_TYPED_SOURCE_EDGES_INTEGRATED_NO_WARRANT"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_WARRANT_REVIEW_PACKAGE"
INTEGRATED_AT = "2026-08-27T21:36:46-05:00"

PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-review-decision-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "74334d81b7163519f755282c63c8b8cc9979acecbb96a9aab836222c12f77278",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-review-decision-mof-1-mof-2-mof-3-v0.1/decision.lock.json":
        "7205664a2c741c0540d2f3d96c1c27c6d0798712b81e9fdd8d8655cb8b5c8abb",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-review-decision-mof-1-mof-2-mof-3-v0.1/decision-record.json":
        "65243a1532ec3d30d81a0e15571b34c9edda741df9f10389ba72f6d1ddc9ce16",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "5bdac5a005ab8c1d2595e8326bcf82d7c07545fe20da91ce4e7d97688d2cd9fb",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/edge-proposals.lock.json":
        "376a47549dd3d2c20870e50657fc530189439f7c223f8a34e5615cb7d85091d0",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/typed-source-edge-proposals.jsonl":
        "8cf5f37cea7ed7bedf2aa5334200549fec22fc00bed49e1692ae9040b45b7ae2",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/deferred-no-edge-routes.jsonl":
        "9c8948c2d46284b924e0739f9bbb08e977baab56a2d2248bc9ebb432fad435b8",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/claim-fragments.jsonl":
        "020c90d5b1d3c6e88f24b0bf3600aec3430ca52b230fbc433a5266588090ad71",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/fault-routing-readback.jsonl":
        "9684ad079b73df0c2a7e7dc721a2a334090f5e46f4cd31a026b4332045a19cb2",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "1a23de24f0a483ed4b1d9c2babde8d5ff97e749ea6c6e847adf4c8ba2330fd6d",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/appraisal.lock.json":
        "2c57cda093483cc2ffdee4380fa1b89353336135228d9456b8138b8e96b13629",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/discovered-source-registry.jsonl":
        "454317f0c675cf0c28c33a1ccf0f86eb0a0a5ea5991db6b43e9851736855eb62",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/full-text-source-appraisals.jsonl":
        "28858423ae13191ccb9af711e07380002a418ec66b3352ca36db599b057d1b2d",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/source-excerpts.jsonl":
        "25f06d582ba83e7747b4e440dd8d1d9af6a806ab316301eb530495eb2a8b4a1f",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/reading-list.jsonl":
        "525e31fd1589912c824bb4be0aba475923453b528d6d20187747c8314b3c027d",
}

NODE_STATUSES = {
    "MOF-1": "E0_DEFINITION_FULL_TYPED_RELATION_UNSUPPORTED",
    "MOF-2": "E0_MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT",
    "MOF-3": "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED",
}

AUTHORITY = {
    "human_edge_review_completed_by_parent": True,
    "all_review_items_accepted_by_parent": True,
    "typed_edge_integration_executed": True,
    "typed_source_edges_created": True,
    "integration_is_overlay_only": True,
    "external_source_warrants_granted": False,
    "edge_warrants_created": False,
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

EDGE_AUTHORITY = {
    "typed_edge_created": True,
    "external_source_warrant_granted": False,
    "edge_warrant_created": False,
    "full_node_claim_supported": False,
    "node_warrant_changed": False,
    "node_status_changed": False,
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
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, values: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n" for value in values),
        encoding="utf-8",
    )


def source_identity(source: dict[str, Any]) -> dict[str, Any]:
    return {
        key: source[key]
        for key in (
            "title", "authors", "year", "venue", "doi", "landing_page_url",
            "full_text_url", "full_text_sha256", "full_text_format",
        )
    }


def edge_schema() -> dict[str, Any]:
    false_authority = {key: {"const": False} for key in EDGE_AUTHORITY if key != "typed_edge_created"}
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:mof123:typed-source-edge:v0.1",
        "title": "MOF-1 / MOF-2 / MOF-3 Typed Source Edge",
        "type": "object",
        "additionalProperties": False,
        "required": [
            "edge_id", "proposal_id", "review_item_id", "node_id", "claim_fragment_id",
            "claim_fragment_text", "excluded_scope", "external_source_id", "source_excerpt_id",
            "source_locator", "source_identity", "source_appraisal_binding", "source_excerpt_binding",
            "relation_type", "polarity", "positive_support", "scope_statement", "limitation",
            "prohibited_inferences", "rejection_conditions", "internal_anchor_ids",
            "review_disposition", "integration_status", "warrant_status",
            "full_node_claim_supported", "authority_boundary",
        ],
        "properties": {
            "edge_id": {"type": "string", "pattern": "^MOF123-TYPED-EDGE-[0-9]{4}$"},
            "proposal_id": {"type": "string", "pattern": "^MOF123-EDGE-PROP-[0-9]{4}$"},
            "review_item_id": {"type": "string", "pattern": "^MOF123-TEDGE-REV-[0-9]{2}$"},
            "node_id": {"enum": ["MOF-1", "MOF-2", "MOF-3"]},
            "claim_fragment_id": {"type": "string", "pattern": "^MOF[123]-FRAGMENT-[0-9]{2}$"},
            "claim_fragment_text": {"type": "string", "minLength": 1},
            "excluded_scope": {"type": "string", "minLength": 1},
            "external_source_id": {"type": "string", "pattern": "^EXT-MOF"},
            "source_excerpt_id": {"type": "string", "pattern": "^EXCERPT-[0-9]{2}$"},
            "source_locator": {"type": "string", "minLength": 1},
            "source_identity": {
                "type": "object", "additionalProperties": False,
                "required": ["title", "authors", "year", "venue", "doi", "landing_page_url", "full_text_url", "full_text_sha256", "full_text_format"],
                "properties": {
                    "title": {"type": "string", "minLength": 1},
                    "authors": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
                    "year": {"type": "integer", "minimum": 1900},
                    "venue": {"type": "string", "minLength": 1},
                    "doi": {"type": "string"},
                    "landing_page_url": {"type": "string", "minLength": 1},
                    "full_text_url": {"type": "string", "minLength": 1},
                    "full_text_sha256": {"type": "string", "pattern": "^[a-f0-9]{64}$"},
                    "full_text_format": {"const": "PDF"},
                },
            },
            "source_appraisal_binding": {
                "type": "object", "additionalProperties": False,
                "required": ["appraisal_id", "node_id", "fit_class", "full_text_status", "decision"],
                "properties": {
                    "appraisal_id": {"type": "string", "minLength": 1},
                    "node_id": {"enum": ["MOF-1", "MOF-2", "MOF-3"]},
                    "fit_class": {"type": "string", "minLength": 1},
                    "full_text_status": {"const": "FULL_TEXT_APPRAISED"},
                    "decision": {"type": "string", "minLength": 1},
                },
            },
            "source_excerpt_binding": {
                "type": "object", "additionalProperties": False,
                "required": ["excerpt_id", "locator", "short_verbatim_anchor", "purpose"],
                "properties": {
                    "excerpt_id": {"type": "string", "pattern": "^EXCERPT-[0-9]{2}$"},
                    "locator": {"type": "string", "minLength": 1},
                    "short_verbatim_anchor": {"type": "string", "minLength": 1},
                    "purpose": {"type": "string", "minLength": 1},
                },
            },
            "relation_type": {"enum": ["BOUNDED_ARCHITECTURE_PRECEDENT", "BOUNDED_CONCEPTUAL_PRECEDENT", "BOUNDED_METHOD_SUPPORT", "BOUNDED_EMPIRICAL_PRECEDENT", "BOUNDARY_OR_LIMITATION"]},
            "polarity": {"enum": ["POSITIVE_BOUNDED", "NON_POSITIVE_BOUNDARY"]},
            "positive_support": {"type": "boolean"},
            "scope_statement": {"type": "string", "minLength": 1},
            "limitation": {"type": "string", "minLength": 1},
            "prohibited_inferences": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
            "rejection_conditions": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
            "internal_anchor_ids": {"type": "array", "minItems": 1, "uniqueItems": True, "items": {"type": "string", "pattern": "^ANCHOR-(MAP|SUP)-MOF-[123]-[0-9]{2}$"}},
            "review_disposition": {"const": "ACCEPT_PROPOSED"},
            "integration_status": {"const": "TYPED_EDGE_CREATED_NO_WARRANT"},
            "warrant_status": {"const": "NO_WARRANT_EDGE_TYPED_ONLY"},
            "full_node_claim_supported": {"const": False},
            "authority_boundary": {
                "type": "object", "additionalProperties": False,
                "required": list(EDGE_AUTHORITY),
                "properties": {"typed_edge_created": {"const": True}, **false_authority},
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
    fragments = {item["claim_fragment_id"]: item for item in read_jsonl(PROPOSALS / "claim-fragments.jsonl")}
    sources = {item["source_id"]: item for item in read_jsonl(APPRAISAL / "discovered-source-registry.jsonl")}
    appraisals = {
        (item["source_id"], item["node_id"]): item
        for item in read_jsonl(APPRAISAL / "full-text-source-appraisals.jsonl")
    }
    excerpts = {item["excerpt_id"]: item for item in read_jsonl(APPRAISAL / "source-excerpts.jsonl")}
    reading = read_jsonl(APPRAISAL / "reading-list.jsonl")

    if len(decisions) != 14 or len(proposals) != 11 or len(deferred) != 3:
        raise RuntimeError("unexpected accepted MOF review roster")

    edges: list[dict[str, Any]] = []
    for index, proposal in enumerate(proposals, start=1):
        review = decisions[proposal["review_item_id"]]
        if review["disposition"] != "ACCEPT_PROPOSED":
            raise RuntimeError(f"proposal not accepted: {proposal['proposal_id']}")
        if review["accepted_relation_type"] != proposal["proposed_relation_type"]:
            raise RuntimeError(f"relation mismatch: {proposal['proposal_id']}")
        if review["accepted_polarity"] != proposal["polarity"]:
            raise RuntimeError(f"polarity mismatch: {proposal['proposal_id']}")
        source = sources[proposal["external_source_id"]]
        appraisal = appraisals[(proposal["external_source_id"], proposal["node_id"])]
        excerpt = excerpts[proposal["source_excerpt_id"]]
        fragment = fragments[proposal["claim_fragment_id"]]
        edges.append({
            "edge_id": f"MOF123-TYPED-EDGE-{index:04d}",
            "proposal_id": proposal["proposal_id"],
            "review_item_id": proposal["review_item_id"],
            "node_id": proposal["node_id"],
            "claim_fragment_id": proposal["claim_fragment_id"],
            "claim_fragment_text": proposal["claim_fragment_text"],
            "excluded_scope": fragment["excluded_scope"],
            "external_source_id": proposal["external_source_id"],
            "source_excerpt_id": proposal["source_excerpt_id"],
            "source_locator": proposal["source_locator"],
            "source_identity": source_identity(source),
            "source_appraisal_binding": {
                key: appraisal[key]
                for key in ("appraisal_id", "node_id", "fit_class", "full_text_status", "decision")
            },
            "source_excerpt_binding": {
                key: excerpt[key]
                for key in ("excerpt_id", "locator", "short_verbatim_anchor", "purpose")
            },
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
        })

    deferred_readback: list[dict[str, Any]] = []
    for item in deferred:
        review = decisions[item["review_item_id"]]
        source = sources[item["external_source_id"]]
        reading_rows = [
            row for row in reading
            if row["source_id"] == item["external_source_id"] and row["node_id"] == item["node_id"]
        ]
        if len(reading_rows) != 1:
            raise RuntimeError(f"missing reading-list binding: {item['deferred_id']}")
        deferred_readback.append({
            "deferred_id": item["deferred_id"],
            "review_item_id": item["review_item_id"],
            "node_id": item["node_id"],
            "external_source_id": item["external_source_id"],
            "source_identity": source_identity(source),
            "reading_list_binding": reading_rows[0],
            "reason": item["reason"],
            "future_activation_condition": item["future_activation_condition"],
            "review_disposition": review["disposition"],
            "integration_readback_status": "PRESERVED_DEFERRED_NO_EDGE",
            "positive_support": False,
            "full_node_claim_supported": False,
            "typed_edge_created": False,
            "edge_warrant_created": False,
            "node_warrant_changed": False,
        })

    claim_summary = [
        {
            "claim_fragment_id": edge["claim_fragment_id"],
            "node_id": edge["node_id"],
            "typed_edge_id": edge["edge_id"],
            "external_source_id": edge["external_source_id"],
            "relation_type": edge["relation_type"],
            "polarity": edge["polarity"],
            "positive_support": edge["positive_support"],
            "claim_warrant_status": "NO_WARRANT",
            "full_node_claim_supported": False,
            "node_warrant_changed": False,
            "node_status_changed": False,
        }
        for edge in edges
    ]

    parent_fault = read_jsonl(PROPOSALS / "fault-routing-readback.jsonl")[0]
    fault_readback = [{
        **parent_fault,
        "integration_effect": (
            "Eleven typed sidecar relations now exist, but no direct fault binding, "
            "status change, or closure is authorized. F06, F10, F28, and F29 remain adjacent future constraints only."
        ),
        "typed_edges_created": 11,
        "edge_warrants_created": 0,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "fault_status_changed": False,
        "fault_closed": False,
    }]

    counts = {
        "selected_nodes": 3,
        "review_items_resolved_by_parent": 14,
        "typed_edges": 11,
        "positive_bounded_relations": 9,
        "non_positive_boundary_relations": 2,
        "distinct_active_external_sources": 9,
        "claim_fragments": 11,
        "preserved_deferred_no_edge_routes": 3,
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
        "integrated_at": INTEGRATED_AT,
        "overall_disposition": "TYPED_RELATIONS_MATERIALIZED_EDGE_WARRANT_REVIEW_NOT_STARTED",
        "counts": counts,
        "node_statuses": NODE_STATUSES,
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "authority": AUTHORITY,
    }
    readme = f"""# MOF-1 / MOF-2 / MOF-3 Typed Source-Edge Integration v0.1

This locked package materializes the eleven human-accepted source relationships as a separate typed-edge overlay. Nine are narrowly positive precedents or methods and two are non-positive boundary records. The three accepted `DEFERRED_NO_EDGE` routes remain without edges and remain in the reading list.

Every edge remains `NO_WARRANT_EDGE_TYPED_ONLY`. The overlay does not validate a full MOF node, equate the competing MOF-2 distance constructions, resolve the MOF-3 proxy gap, modify the canonical claim graph, change scores or brittleness, bind or change a fault, edit the monograph, authorize publication, create a commit, or push.

The next gate is `{NEXT_GATE}`.
"""
    report = """# MOF Typed Source-Edge Integration Report

## Integrated overlay

The eleven active proposals accepted by the human review are now materialized one-for-one as typed source-to-claim relations. Nine preserve narrow positive polarity and two preserve non-positive boundary polarity. The three accepted no-edge routes remain without edges and remain bound to the reading list.

## Scientific and authority boundary

This integration records relation types; it does not grant relation warrants. The full MOF-1 typed relation remains unsupported, MOF-2 formula equivalence remains unproven, and the general MOF-3 claim remains E0 with the internal E2 proxy link unresolved. No canonical graph, node status, score, brittleness, fault, monograph, publication, commit, or remote state changes here.
"""

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "typed-source-edge.schema.json", edge_schema())
    write_jsonl(PACKAGE / "typed-source-edges.jsonl", edges)
    write_jsonl(PACKAGE / "deferred-no-edge-readback.jsonl", deferred_readback)
    write_jsonl(PACKAGE / "claim-edge-summary.jsonl", claim_summary)
    write_jsonl(PACKAGE / "fault-routing-readback.jsonl", fault_readback)
    write_json(PACKAGE / "integration-state.json", state)
    (PACKAGE / "integration-report.md").write_text(report, encoding="utf-8")
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    content_names = [
        "README.md", "integration-report.md", "typed-source-edge.schema.json",
        "typed-source-edges.jsonl", "deferred-no-edge-readback.jsonl",
        "claim-edge-summary.jsonl", "fault-routing-readback.jsonl", "integration-state.json",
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
        "integration_files_sha256": content_hashes,
        "typed_edge_ids": [edge["edge_id"] for edge in edges],
        "deferred_no_edge_ids": [item["deferred_id"] for item in deferred_readback],
        "counts": counts,
        "node_statuses": NODE_STATUSES,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "integration.lock.json", lock)


if __name__ == "__main__":
    build()

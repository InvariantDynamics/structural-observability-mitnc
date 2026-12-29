#!/usr/bin/env python3
"""Build exact MOF-family relation-level edge warrants."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = ROOT / "projects/structural-observability-theory/research-monograph"
TYPED = MONOGRAPH / "critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1"
REVIEW = MONOGRAPH / "critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1"
DECISION = MONOGRAPH / "critical-band-typed-source-edge-warrant-review-decision-mof-1-mof-2-mof-3-v0.1"
PACKAGE = MONOGRAPH / "critical-band-typed-source-edge-warrant-integration-mof-1-mof-2-mof-3-v0.1"

PACKAGE_ID = "critical-band-typed-source-edge-warrant-integration-mof-1-mof-2-mof-3-v0.1"
STATUS = "MOF123_EDGE_WARRANTS_INTEGRATED_NODE_AND_BRITTLENESS_UNCHANGED"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW_PACKAGE"
CREATED_AT = "2026-08-28T05:02:50-05:00"
TYPED_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1"
)
REVIEW_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1"
)
DECISION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-decision-mof-1-mof-2-mof-3-v0.1"
)
PARENT_HASHES = {
    f"{TYPED_RELATIVE}/manifest.json": "5afcec8db781f9d98532f9a7976d5fb5e3b9a1400399d3db96006efb15baffde",
    f"{TYPED_RELATIVE}/integration.lock.json": "a49426a44897b8711ad63b3b67e490aac78b248240d1a599384f9ddadcad18d8",
    f"{TYPED_RELATIVE}/typed-source-edges.jsonl": "c58bb12e6a3cbe8304ac37a5fa51578bab4e8c75bce96da734ff751489a95339",
    f"{TYPED_RELATIVE}/deferred-no-edge-readback.jsonl": "5187de54afe640c4f254df85982737519b2582f243815b2948dee0d403127023",
    f"{TYPED_RELATIVE}/claim-edge-summary.jsonl": "a7a34b87baa6ef4c21338c161fafd411fc953522ca91b2e553cf1542b5e6bfb2",
    f"{TYPED_RELATIVE}/fault-routing-readback.jsonl": "e8cbf89dadd185adf2e038c27aafcc0f43d7b7c4e7e388e5585df2e2f08f77c5",
    f"{REVIEW_RELATIVE}/manifest.json": "2e979b4831e81aa55878086b5f9a70c9f8006aa3c53cad3385a308077ad52de7",
    f"{REVIEW_RELATIVE}/review.lock.json": "2d90c30c1c5fcf7d65f727ef3225ec54e7a19dc4fdb3d16ff812c4fcf1c511a6",
    f"{REVIEW_RELATIVE}/warrant-review-register.jsonl": "f6cdbc7a60741b9ac2f14e153833c8a73582886097130a7f91ca6fa8ae782893",
    f"{REVIEW_RELATIVE}/deferred-warrant-gaps.jsonl": "cf290c3f6915129f4d0918ae94d5245ed817f2a4d5c2c74164699dd428a8f795",
    f"{DECISION_RELATIVE}/manifest.json": "2e77afb4c4c20d8f1e3910592b948ef91c48fe5a902f411b2dd561959e35f9d9",
    f"{DECISION_RELATIVE}/decision.lock.json": "a863e942aa2a7cb25708c26db78e4b02fe6bb0b09dbcdfd444ca980264fac740",
    f"{DECISION_RELATIVE}/decision-record.json": "4e6ffdddcdc24da5100a038f1b0c6a46586c5570d1d5822a16dc13a4446a5983",
}
NODE_STATUSES = {
    "MOF-1": "E0_DEFINITION_FULL_TYPED_RELATION_UNSUPPORTED",
    "MOF-2": "E0_MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT",
    "MOF-3": "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED",
}
NODE_GAPS = {
    "MOF-1": "Two bounded architecture warrants do not define the full typed MOF-formation relation or its schema, incentive, authority, intervention, and uncertainty dimensions.",
    "MOF-2": "Bounded conceptual and method warrants plus one boundary warrant do not select an internal distance formula or prove the candidate constructions equivalent.",
    "MOF-3": "Task-specific method and empirical warrants plus one boundary warrant do not operationalize or validate the general steepness-to-difficulty claim or resolve its proxy link.",
}
RELATION_CLASS = {
    "BOUNDED_ARCHITECTURE_PRECEDENT": "BOUNDED_ARCHITECTURE_WARRANT",
    "BOUNDED_CONCEPTUAL_PRECEDENT": "BOUNDED_CONCEPTUAL_WARRANT",
    "BOUNDED_METHOD_SUPPORT": "BOUNDED_METHOD_WARRANT",
    "BOUNDED_EMPIRICAL_PRECEDENT": "BOUNDED_EMPIRICAL_WARRANT",
    "BOUNDARY_OR_LIMITATION": "BOUNDARY_RELATION_WARRANT",
}
AUTHORITY = {
    "typed_relations_integrated_by_parent": True,
    "human_edge_warrant_review_completed_by_parent": True,
    "edge_warrants_integrated": True,
    "external_source_warrants_granted": False,
    "standalone_claim_warrants_granted": False,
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
        "standalone_claim_warrant_granted": False,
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


def warrant_schema() -> dict[str, Any]:
    false_edge_authority = {
        key: {"const": False}
        for key in edge_authority(True)
        if key not in {"typed_edge_already_present", "edge_warrant_granted", "positive_support_allowed"}
    }
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:mof123:edge-warrant:v0.1",
        "type": "object",
        "additionalProperties": False,
        "required": [
            "record_version", "warrant_id", "integration_status", "warrant_review_id",
            "edge_id", "proposal_id", "claim_fragment_id", "node_id",
            "exact_internal_claim", "excluded_scope", "internal_anchor_ids",
            "external_source_id", "source_excerpt_id", "source_locator", "source_citation",
            "relation_type", "polarity", "warrant_class", "positive_support_counting",
            "warrant_scope", "scope_statement", "limitation", "prohibited_inferences",
            "rejection_conditions", "typed_edge_binding", "review_decision_binding",
            "warrant_status", "authority_boundary",
        ],
        "properties": {
            "record_version": {"const": "mof123-edge-warrant.v0.1"},
            "warrant_id": {"type": "string", "pattern": "^MOF123-EDGE-WARRANT-[0-9]{4}$"},
            "integration_status": {"const": "EDGE_WARRANT_INTEGRATED_FOR_EXACT_RELATION_ONLY"},
            "warrant_review_id": {"type": "string", "pattern": "^MOF123-EWARRANT-REV-[0-9]{2}$"},
            "edge_id": {"type": "string", "pattern": "^MOF123-TYPED-EDGE-[0-9]{4}$"},
            "proposal_id": {"type": "string", "pattern": "^MOF123-EDGE-PROP-[0-9]{4}$"},
            "claim_fragment_id": {"type": "string", "pattern": "^MOF[123]-FRAGMENT-[0-9]{2}$"},
            "node_id": {"enum": ["MOF-1", "MOF-2", "MOF-3"]},
            "exact_internal_claim": {"type": "string", "minLength": 1},
            "excluded_scope": {"type": "string", "minLength": 1},
            "internal_anchor_ids": {"type": "array", "items": {"type": "string"}, "minItems": 1, "uniqueItems": True},
            "external_source_id": {"type": "string", "pattern": "^EXT-MOF"},
            "source_excerpt_id": {"type": "string", "pattern": "^EXCERPT-[0-9]{2}$"},
            "source_locator": {"type": "string", "minLength": 1},
            "source_citation": {"type": "string", "minLength": 1},
            "relation_type": {"enum": list(RELATION_CLASS)},
            "polarity": {"enum": ["POSITIVE_BOUNDED", "NON_POSITIVE_BOUNDARY"]},
            "warrant_class": {"enum": list(RELATION_CLASS.values())},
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
                    "edge_id": {"type": "string", "pattern": "^MOF123-TYPED-EDGE-[0-9]{4}$"},
                },
            },
            "review_decision_binding": {
                "type": "object",
                "additionalProperties": False,
                "required": ["path", "sha256", "warrant_review_id", "disposition"],
                "properties": {
                    "path": {"const": f"{DECISION_RELATIVE}/decision-record.json"},
                    "sha256": {"const": PARENT_HASHES[f"{DECISION_RELATIVE}/decision-record.json"]},
                    "warrant_review_id": {"type": "string", "pattern": "^MOF123-EWARRANT-REV-[0-9]{2}$"},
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
                    **false_edge_authority,
                },
            },
        },
    }


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    typed_edges = {item["edge_id"]: item for item in read_jsonl(TYPED / "typed-source-edges.jsonl")}
    proposals = {item["warrant_review_id"]: item for item in read_jsonl(REVIEW / "warrant-review-register.jsonl")}
    decision = read_json(DECISION / "decision-record.json")
    decisions = {item["id"]: item for item in decision["review_items"]}
    typed_deferred = {item["deferred_id"]: item for item in read_jsonl(TYPED / "deferred-no-edge-readback.jsonl")}
    review_deferred = {item["deferred_id"]: item for item in read_jsonl(REVIEW / "deferred-warrant-gaps.jsonl")}
    typed_summaries = read_jsonl(TYPED / "claim-edge-summary.jsonl")
    typed_faults = read_jsonl(TYPED / "fault-routing-readback.jsonl")
    if len(typed_edges) != 11 or len(proposals) != 11 or len(decisions) != 11:
        raise RuntimeError("unexpected accepted MOF warrant roster")
    if len(typed_deferred) != 3 or set(typed_deferred) != set(review_deferred):
        raise RuntimeError("unexpected deferred no-edge roster")

    warrants: list[dict[str, Any]] = []
    for index in range(1, 12):
        edge_id = f"MOF123-TYPED-EDGE-{index:04d}"
        review_id = f"MOF123-EWARRANT-REV-{index:02d}"
        edge = typed_edges[edge_id]
        proposal = proposals[review_id]
        accepted = decisions[review_id]
        if accepted["disposition"] != "ACCEPT_PROPOSED":
            raise RuntimeError(f"review item not accepted: {review_id}")
        matching_fields = (
            "proposal_id", "claim_fragment_id", "node_id", "external_source_id",
            "source_excerpt_id", "source_locator", "relation_type", "polarity",
            "scope_statement", "limitation", "prohibited_inferences", "rejection_conditions",
            "internal_anchor_ids",
        )
        if any(edge[field] != proposal[field] for field in matching_fields):
            raise RuntimeError(f"typed edge and review proposal diverged: {edge_id}")
        if edge["claim_fragment_text"] != proposal["exact_internal_claim"]:
            raise RuntimeError(f"claim fragment diverged: {edge_id}")
        expected_class = RELATION_CLASS[edge["relation_type"]]
        positive = bool(proposal["positive_support_counting"])
        if proposal["proposed_warrant_class"] != expected_class:
            raise RuntimeError(f"warrant class diverged: {edge_id}")
        if positive != bool(edge["positive_support"]):
            raise RuntimeError(f"polarity diverged: {edge_id}")
        warrants.append(
            {
                "record_version": "mof123-edge-warrant.v0.1",
                "warrant_id": f"MOF123-EDGE-WARRANT-{index:04d}",
                "integration_status": "EDGE_WARRANT_INTEGRATED_FOR_EXACT_RELATION_ONLY",
                "warrant_review_id": review_id,
                "edge_id": edge_id,
                "proposal_id": edge["proposal_id"],
                "claim_fragment_id": edge["claim_fragment_id"],
                "node_id": edge["node_id"],
                "exact_internal_claim": edge["claim_fragment_text"],
                "excluded_scope": edge["excluded_scope"],
                "internal_anchor_ids": edge["internal_anchor_ids"],
                "external_source_id": edge["external_source_id"],
                "source_excerpt_id": edge["source_excerpt_id"],
                "source_locator": edge["source_locator"],
                "source_citation": proposal["source_citation"],
                "relation_type": edge["relation_type"],
                "polarity": edge["polarity"],
                "warrant_class": expected_class,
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

    deferred: list[dict[str, Any]] = []
    for deferred_id in sorted(typed_deferred):
        typed_item = typed_deferred[deferred_id]
        review_item = review_deferred[deferred_id]
        deferred.append(
            {
                "deferred_id": deferred_id,
                "review_item_id": typed_item["review_item_id"],
                "node_id": typed_item["node_id"],
                "external_source_id": typed_item["external_source_id"],
                "source_identity": typed_item["source_identity"],
                "reading_list_binding": typed_item["reading_list_binding"],
                "reason": review_item["reason"],
                "future_activation_condition": typed_item["future_activation_condition"],
                "status": "DEFERRED_INELIGIBLE_NO_TYPED_EDGE_NO_WARRANT",
                "positive_support": False,
                "full_node_claim_supported": False,
                "typed_edge_created": False,
                "warrant_review_eligible": False,
                "ineligibility_reason": review_item["ineligibility_reason"],
                "external_source_warrant_granted": False,
                "edge_warrant_granted": False,
                "standalone_claim_warrant_granted": False,
                "node_warrant_changed": False,
                "node_status_changed": False,
                "brittleness_recalculated": False,
                "fault_statuses_changed": False,
                "fault_closed": False,
                "typed_edge_readback_binding": {
                    "path": f"{TYPED_RELATIVE}/deferred-no-edge-readback.jsonl",
                    "sha256": PARENT_HASHES[f"{TYPED_RELATIVE}/deferred-no-edge-readback.jsonl"],
                    "deferred_id": deferred_id,
                },
                "warrant_review_binding": {
                    "path": f"{REVIEW_RELATIVE}/deferred-warrant-gaps.jsonl",
                    "sha256": PARENT_HASHES[f"{REVIEW_RELATIVE}/deferred-warrant-gaps.jsonl"],
                    "deferred_id": deferred_id,
                },
            }
        )

    warrants_by_fragment = {item["claim_fragment_id"]: item for item in warrants}
    if len(warrants_by_fragment) != 11 or len(typed_summaries) != 11:
        raise RuntimeError("unexpected claim-fragment roster")
    summaries: list[dict[str, Any]] = []
    for typed_summary in typed_summaries:
        fragment_id = typed_summary["claim_fragment_id"]
        warrant = warrants_by_fragment[fragment_id]
        summaries.append(
            {
                "claim_fragment_id": fragment_id,
                "node_id": typed_summary["node_id"],
                "edge_warrant_ids": [warrant["warrant_id"]],
                "warrant_classes": [warrant["warrant_class"]],
                "positive_support_edge_count": int(warrant["positive_support_counting"]),
                "non_positive_boundary_count": int(not warrant["positive_support_counting"]),
                "external_source_warrant_status": "NO_SOURCE_WIDE_WARRANT",
                "standalone_claim_warrant_status": "NO_STANDALONE_CLAIM_WARRANT_EDGE_SCOPE_ONLY",
                "full_node_claim_supported": False,
                "remaining_gap": NODE_GAPS[typed_summary["node_id"]],
                "node_warrant_changed": False,
                "node_status_changed": False,
                "claim_graph_modified": False,
                "scores_changed": False,
                "brittleness_recalculated": False,
            }
        )

    faults: list[dict[str, Any]] = []
    for typed_fault in typed_faults:
        faults.append(
            {
                **typed_fault,
                "warrant_integration_effect": (
                    "Eleven exact relation-level warrants now exist, but no direct fault binding, "
                    "status change, or closure is authorized. F06, F10, F28, and F29 remain adjacent future constraints only."
                ),
                "edge_warrants_created": 11,
                "positive_support_edge_warrants_created": 9,
                "non_positive_boundary_warrants_created": 2,
                "external_source_warrants_created": 0,
                "standalone_claim_warrants_created": 0,
                "node_warrant_changed": False,
                "node_status_changed": False,
                "brittleness_recalculated": False,
                "status_change_authorized": False,
                "fault_status_changed": False,
                "fault_closed": False,
                "next_gate": NEXT_GATE,
            }
        )

    counts = {
        "selected_nodes": 3,
        "claim_fragments": 11,
        "distinct_active_external_sources": 9,
        "edge_warrants": 11,
        "bounded_architecture_warrants": 2,
        "bounded_conceptual_warrants": 1,
        "bounded_method_warrants": 3,
        "bounded_empirical_warrants": 3,
        "boundary_relation_warrants": 2,
        "positive_support_edge_warrants": 9,
        "non_positive_boundary_warrants": 2,
        "deferred_ineligible_sources": 3,
        "external_source_warrants": 0,
        "standalone_claim_warrants": 0,
        "full_node_claim_warrants": 0,
        "node_warrant_changes": 0,
        "node_status_changes": 0,
        "graph_mutations": 0,
        "score_changes": 0,
        "brittleness_recalculations": 0,
        "fault_status_changes": 0,
        "fault_closures": 0,
    }
    contract = {
        "artifact": "critical-band-mof123-edge-warrant-integration-contract-v0.1",
        "created_at": CREATED_AT,
        "objective": (
            "Integrate eleven accepted edge-level warrants for exact MOF-family claim-source relations "
            "without promoting them into source-wide, standalone-claim, node, graph, score, brittleness, fault, or monograph authority."
        ),
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "integration_rules": [
            "Every warrant binds one accepted human-review item and one frozen typed claim-source relation.",
            "Exact claim, excluded scope, anchors, source, locator, relation type, polarity, scope, limitation, prohibited inferences, and rejection conditions remain unchanged.",
            "Positive warrants count only for their exact bounded relation.",
            "Boundary warrants count as zero positive support.",
            "A relation warrant is not a blanket source warrant, standalone claim warrant, or full-node warrant.",
            "Sources without a typed edge remain warrant-ineligible.",
            "No graph, node-stage, score, brittleness, fault, monograph, publication, commit, or push state changes here.",
        ],
        "warrant_classes": {
            "BOUNDED_ARCHITECTURE_WARRANT": {"positive_support_counting": True, "scope": "Only the exact distributed-observer architecture precedent recorded for the relation."},
            "BOUNDED_CONCEPTUAL_WARRANT": {"positive_support_counting": True, "scope": "Only the exact distinguishability-distance precedent recorded for the relation."},
            "BOUNDED_METHOD_WARRANT": {"positive_support_counting": True, "scope": "Only the exact method or measurement relation recorded for the relation."},
            "BOUNDED_EMPIRICAL_WARRANT": {"positive_support_counting": True, "scope": "Only the exact task-specific empirical precedent recorded for the relation."},
            "BOUNDARY_RELATION_WARRANT": {"positive_support_counting": False, "scope": "Only the exact limitation or rival-mechanism boundary; never positive support."},
        },
        "counts": counts,
        "node_statuses": NODE_STATUSES,
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "authority": AUTHORITY,
    }
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "node_statuses": NODE_STATUSES,
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "authority": AUTHORITY,
    }
    readme = f"""# MOF-1 / MOF-2 / MOF-3 Typed Source-Edge Warrant Integration v0.1

This locked sidecar integrates eleven accepted relation-level warrants: two bounded architecture, one bounded conceptual, three bounded method, three bounded empirical, and two non-positive boundary warrants.

The warrants apply only to their exact claim-source relations. They do not grant blanket source warrants, standalone claim warrants, support any full MOF node, modify the canonical graph, change a node stage or score, recalculate brittleness, alter faults, edit the monograph, authorize publication, commit, or push.

Kocák, TarMAC, and representational similarity analysis remain no-edge and warrant-ineligible. The next gate is `{NEXT_GATE}`.
"""
    event = {
        "event_id": "MOF123-EDGE-WARRANT-INTEGRATION-0001",
        "event_type": "EDGE_WARRANTS_INTEGRATED_FOR_EXACT_RELATIONS_ONLY",
        "created_at": CREATED_AT,
        "edge_warrant_count_after": 11,
        "positive_support_edge_count_after": 9,
        "non_positive_boundary_count_after": 2,
        "deferred_ineligible_count_after": 3,
        "external_source_warrant_count_after": 0,
        "standalone_claim_warrant_count_after": 0,
        "full_node_claim_warrant_count_after": 0,
        "node_warrant_changed": False,
        "node_status_changed": False,
        "claim_graph_modified": False,
        "scores_changed": False,
        "brittleness_recalculated": False,
        "fault_statuses_changed": False,
        "fault_closed": False,
        "monograph_edited": False,
        "scientific_result_created": False,
        "publication_authorized": False,
        "commit_created": False,
        "pushed": False,
        "next_gate": NEXT_GATE,
    }

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "integration-contract.json", contract)
    write_json(PACKAGE / "edge-warrant.schema.json", warrant_schema())
    write_jsonl(PACKAGE / "edge-warrants.jsonl", warrants)
    write_jsonl(PACKAGE / "deferred-no-edge-readback.jsonl", deferred)
    write_jsonl(PACKAGE / "claim-edge-warrant-summary.jsonl", summaries)
    write_jsonl(PACKAGE / "fault-routing-readback.jsonl", faults)
    write_json(PACKAGE / "integration-state.json", state)
    write_jsonl(PACKAGE / "resolution-events.jsonl", [event])
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    content_names = [
        "README.md",
        "integration-contract.json",
        "edge-warrant.schema.json",
        "edge-warrants.jsonl",
        "deferred-no-edge-readback.jsonl",
        "claim-edge-warrant-summary.jsonl",
        "fault-routing-readback.jsonl",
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
        "warrant_ids": [item["warrant_id"] for item in warrants],
        "edge_ids": [item["edge_id"] for item in warrants],
        "deferred_ineligible_ids": [item["deferred_id"] for item in deferred],
        "counts": counts,
        "node_statuses": NODE_STATUSES,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "integration.lock.json", lock)


if __name__ == "__main__":
    build()

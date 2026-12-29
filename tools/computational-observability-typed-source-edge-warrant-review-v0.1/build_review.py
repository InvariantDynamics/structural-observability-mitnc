#!/usr/bin/env python3
"""Build the pending COMPOBS-1 typed-edge warrant-review package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
INTEGRATION = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-integration-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-v0.1"
)

PACKAGE_ID = "computational-observability-typed-source-edge-warrant-review-v0.1"
STATUS = "READY_FOR_HUMAN_COMPOBS_EDGE_WARRANT_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_COMPOBS_1_TYPED_SOURCE_EDGE_WARRANT_REVIEW_DECISION"
CREATED_AT = "2026-08-26T19:33:17-05:00"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/manifest.json":
        "4ac4d16ece8863edbdc7cd40c370622cee96fdcc62476279393eecec14a5f408",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/integration.lock.json":
        "be42119e19c562e55995dd70c337142d605949c15785169eaaeb1e8f9a2115ef",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/typed-source-edges.jsonl":
        "ce08e3a564a3584c7db2c9fda07660b3a7ef40159418bd95efbbe027d2db62dc",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/deferred-no-edge-readback.jsonl":
        "290a929719e72752f774153f8dfa5fee79b49c2a10447efbe9ff70320dee0c1c",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/boundary-edge-summary.jsonl":
        "0930c5c9db408ec7175bb1c6b8d6f980515dc39d57ca8aacbb7d2d314c876c00",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/typed-source-edge.schema.json":
        "7fae51bcc10de98ea646a312dd50ba67409481fd083e3972dc86dab62304b15a",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/integration-state.json":
        "e6b5d2907751d672db0cdd74aa7865a1174360a9203e90d849412ff8b8066c79",
}

WARRANT_CLASS_BY_RELATION = {
    "BOUNDED_FORMAL_PRECEDENT": "BOUNDED_FORMAL_WARRANT",
    "BOUNDED_METHOD_SUPPORT": "BOUNDED_METHOD_WARRANT",
    "BOUNDED_ENGINEERING_PRECEDENT": "BOUNDED_ENGINEERING_WARRANT",
    "BOUNDARY_OR_LIMITATION": "BOUNDARY_RELATION_WARRANT",
    "RIVAL_OR_NULL_BOUNDARY": "BOUNDARY_RELATION_WARRANT",
    "BACKGROUND_CONTEXT_BOUNDARY": "BOUNDARY_RELATION_WARRANT",
}
WARRANT_CLASS_DEFINITIONS = {
    "BOUNDED_FORMAL_WARRANT": {
        "meaning": "The source may warrant only the named formal relation under its recorded assumptions.",
        "positive_support": True,
    },
    "BOUNDED_METHOD_WARRANT": {
        "meaning": "The source may warrant only the named method or validation obligation under its recorded assumptions.",
        "positive_support": True,
    },
    "BOUNDED_ENGINEERING_WARRANT": {
        "meaning": "The source may warrant only the named engineering precedent in its declared domain.",
        "positive_support": True,
    },
    "BOUNDARY_RELATION_WARRANT": {
        "meaning": "The source may warrant only a limitation, rival, or background boundary and contributes zero positive support.",
        "positive_support": False,
    },
}
for definition in WARRANT_CLASS_DEFINITIONS.values():
    definition.update(
        {
            "may_warrant_full_node_claim": False,
            "may_change_node_warrant": False,
            "may_trigger_brittleness_recalculation_in_this_review": False,
        }
    )

AUTHORITY = {
    "typed_relations_integrated_by_parent": True,
    "human_edge_warrant_review_completed": False,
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
    if key != "human_edge_warrant_review_completed"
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


def write_jsonl(path: Path, values: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n" for value in values),
        encoding="utf-8",
    )


def warrant_scope(edge: dict[str, Any], warrant_class: str) -> str:
    if warrant_class == "BOUNDED_FORMAL_WARRANT":
        prefix = "Warrant only the named formal precedent"
    elif warrant_class == "BOUNDED_METHOD_WARRANT":
        prefix = "Warrant only the named method or validation precedent"
    elif warrant_class == "BOUNDED_ENGINEERING_WARRANT":
        prefix = "Warrant only the named engineering precedent"
    else:
        prefix = "Warrant only the recorded non-positive limitation, rival, or background relation"
    return f"{prefix}: {edge['claim_fragment_text']}"


def decision_schema() -> dict[str, Any]:
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:computational-observability:edge-warrant-review-decision:v0.1",
        "type": "object",
        "additionalProperties": False,
        "required": [
            "artifact", "version", "record_status", "parent_contract_sha256",
            "reviewer", "review_items", "overall_disposition", "overall_rationale",
            "attestation", "authority_boundary",
        ],
        "properties": {
            "artifact": {"const": "computational-observability-edge-warrant-review-decision-v0.1"},
            "version": {"const": "v0.1"},
            "record_status": {"enum": ["DRAFT_REVIEW_RECORD", "REVIEW_COMPLETE"]},
            "parent_contract_sha256": {"type": "string", "pattern": "^[a-f0-9]{64}$"},
            "reviewer": {
                "type": "object",
                "additionalProperties": False,
                "required": ["reviewer_id", "reviewed_at"],
                "properties": {
                    "reviewer_id": {"type": ["string", "null"]},
                    "reviewed_at": {"type": ["string", "null"], "format": "date-time"},
                },
            },
            "review_items": {
                "type": "array",
                "minItems": 13,
                "maxItems": 13,
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["id", "edge_id", "disposition", "notes", "change_requests"],
                    "properties": {
                        "id": {"type": "string", "pattern": "^COMPOBS-EWARRANT-REV-[0-9]{2}$"},
                        "edge_id": {"type": "string", "pattern": "^COMPOBS-TYPED-EDGE-[0-9]{4}$"},
                        "disposition": {"enum": ["PENDING", "ACCEPT_PROPOSED", "REVISE", "REJECT"]},
                        "notes": {"type": ["string", "null"]},
                        "change_requests": {"type": "array", "items": {"type": "string", "minLength": 1}},
                    },
                },
            },
            "overall_disposition": {
                "enum": [
                    "PENDING",
                    "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW",
                    "REVISE_COMPOBS_EDGE_WARRANT_REVIEW",
                    "REJECT_COMPOBS_EDGE_WARRANT_REVIEW",
                ]
            },
            "overall_rationale": {"type": ["string", "null"]},
            "attestation": {
                "type": "object",
                "additionalProperties": False,
                "required": [
                    "all_thirteen_items_reviewed", "positive_and_boundary_classes_kept_separate",
                    "full_node_warrant_withheld", "downstream_gates_remain_closed", "reviewer_signature",
                ],
                "properties": {
                    "all_thirteen_items_reviewed": {"type": "boolean"},
                    "positive_and_boundary_classes_kept_separate": {"type": "boolean"},
                    "full_node_warrant_withheld": {"type": "boolean"},
                    "downstream_gates_remain_closed": {"type": "boolean"},
                    "reviewer_signature": {"type": ["string", "null"]},
                },
            },
            "authority_boundary": {
                "type": "object",
                "additionalProperties": False,
                "required": list(DECISION_AUTHORITY),
                "properties": {
                    key: {"const": value}
                    for key, value in DECISION_AUTHORITY.items()
                },
            },
        },
    }


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    edges = read_jsonl(INTEGRATION / "typed-source-edges.jsonl")
    deferred = read_jsonl(INTEGRATION / "deferred-no-edge-readback.jsonl")
    if len(edges) != 13 or len(deferred) != 12:
        raise RuntimeError("unexpected integration roster")

    register: list[dict[str, Any]] = []
    checklist_rows: list[str] = []
    brief_rows: list[str] = []
    for index, edge in enumerate(edges, start=1):
        review_id = f"COMPOBS-EWARRANT-REV-{index:02d}"
        warrant_class = WARRANT_CLASS_BY_RELATION[edge["relation_type"]]
        positive = WARRANT_CLASS_DEFINITIONS[warrant_class]["positive_support"]
        record = {
            "warrant_review_id": review_id,
            "edge_id": edge["edge_id"],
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
            "proposed_warrant_class": warrant_class,
            "positive_support_counting": positive,
            "warrant_scope": warrant_scope(edge, warrant_class),
            "scope_statement": edge["scope_statement"],
            "limitation": edge["limitation"],
            "prohibited_inferences": edge["prohibited_inferences"],
            "rejection_conditions": edge["rejection_conditions"],
            "recommended_human_disposition": "ACCEPT_PROPOSED",
            "review_status": "PENDING",
            "external_source_warrant_granted": False,
            "edge_warrant_granted": False,
            "full_node_claim_supported": False,
            "node_warrant_changed": False,
            "brittleness_recalculated": False,
        }
        register.append(record)
        checklist_rows.append(
            f"- [ ] `{review_id}` — `{warrant_class}` — `{edge['external_source_id']}` → `{edge['claim_fragment_id']}`; recommended `ACCEPT_PROPOSED`."
        )
        brief_rows.append(
            "\n".join(
                [
                    f"### {review_id}",
                    "",
                    f"- Edge: `{edge['edge_id']}`",
                    f"- Proposed warrant: `{warrant_class}`",
                    f"- Counts as positive support: `{str(positive).lower()}`",
                    f"- Exact fragment: {edge['claim_fragment_text']}",
                    f"- Source: {edge['source_identity']['citation']}",
                    f"- Locator: `{edge['source_locator']}`",
                    f"- Scope: {record['warrant_scope']}",
                    f"- Limitation: {edge['limitation']}",
                ]
            )
        )

    deferred_gaps = [
        {
            **item,
            "warrant_review_eligible": False,
            "ineligibility_reason": "No typed claim-source edge exists; a warrant cannot be reviewed or granted.",
            "external_source_warrant_granted": False,
            "edge_warrant_granted": False,
            "node_warrant_changed": False,
        }
        for item in deferred
    ]

    counts = {
        "warrant_review_items": 13,
        "pending_warrant_review_items": 13,
        "recommended_accept_proposed": 13,
        "proposed_bounded_formal_warrants": 4,
        "proposed_bounded_method_warrants": 2,
        "proposed_bounded_engineering_warrants": 1,
        "proposed_boundary_relation_warrants": 6,
        "proposed_positive_support_relations": 7,
        "proposed_non_positive_boundary_relations": 6,
        "deferred_ineligible_sources": 12,
        "edge_warrants": 0,
        "node_warrant_changes": 0,
        "graph_mutations": 0,
        "score_changes": 0,
        "brittleness_recalculations": 0,
        "fault_status_changes": 0,
        "fault_closures": 0,
    }
    contract = {
        "artifact": "computational-observability-edge-warrant-review-contract-v0.1",
        "version": "v0.1",
        "created_at": CREATED_AT,
        "status": STATUS,
        "scope": "Human review of thirteen integrated COMPOBS-1 relations: seven proposed bounded positive relation warrants and six proposed zero-positive-support boundary warrants. Twelve no-edge sources remain ineligible. No warrant or downstream mutation is created.",
        "parent_hashes": PARENT_HASHES,
        "warrant_classes": WARRANT_CLASS_DEFINITIONS,
        "proposed_outcome_counts": {
            "BOUNDED_FORMAL_WARRANT": 4,
            "BOUNDED_METHOD_WARRANT": 2,
            "BOUNDED_ENGINEERING_WARRANT": 1,
            "BOUNDARY_RELATION_WARRANT": 6,
        },
        "decision_rules": [
            "Review each of the thirteen integrated relations independently.",
            "ACCEPT_PROPOSED accepts only the proposed warrant class, exact claim fragment, source binding, scope, polarity, limitation, prohibited inferences, and rejection conditions in the register.",
            "A BOUNDARY_RELATION_WARRANT contributes zero positive support.",
            "A bounded positive warrant applies only to the named formal, method, or engineering relation and cannot warrant the full node.",
            "REVISE must name the field and replacement language.",
            "REJECT requires a rationale and leaves the edge unwarranted.",
            "Completed review opens a separate warrant-integration gate and grants no warrant by itself.",
            "The twelve DEFERRED_NO_EDGE sources remain warrant-ineligible.",
            "Node warrants, graph state, scores, brittleness, faults, and monograph text require later separate gates.",
        ],
        "current_state": {**counts, "overall_disposition": "PENDING"},
        "authority": AUTHORITY,
        "next_gate": NEXT_GATE,
    }

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "warrant-review-contract.json", contract)
    contract_hash = sha256(PACKAGE / "warrant-review-contract.json")
    schema = decision_schema()
    template = {
        "artifact": "computational-observability-edge-warrant-review-decision-v0.1",
        "version": "v0.1",
        "record_status": "DRAFT_REVIEW_RECORD",
        "parent_contract_sha256": contract_hash,
        "reviewer": {"reviewer_id": None, "reviewed_at": None},
        "review_items": [
            {
                "id": item["warrant_review_id"],
                "edge_id": item["edge_id"],
                "disposition": "PENDING",
                "notes": None,
                "change_requests": [],
            }
            for item in register
        ],
        "overall_disposition": "PENDING",
        "overall_rationale": None,
        "attestation": {
            "all_thirteen_items_reviewed": False,
            "positive_and_boundary_classes_kept_separate": False,
            "full_node_warrant_withheld": False,
            "downstream_gates_remain_closed": False,
            "reviewer_signature": None,
        },
        "authority_boundary": DECISION_AUTHORITY,
    }
    write_json(PACKAGE / "decision-record.schema.json", schema)
    write_json(PACKAGE / "decision-record.template.json", template)
    write_jsonl(PACKAGE / "warrant-review-register.jsonl", register)
    write_jsonl(PACKAGE / "deferred-warrant-gaps.jsonl", deferred_gaps)
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "overall_disposition": "PENDING",
        "authority": AUTHORITY,
    }
    write_json(PACKAGE / "review-state.json", state)
    write_jsonl(
        PACKAGE / "resolution-events.jsonl",
        [
            {
                "event_id": "COMPOBS-EWARRANT-REVIEW-BUILD-0001",
                "event_type": "EDGE_WARRANT_REVIEW_PACKAGE_BUILT",
                "created_at": CREATED_AT,
                "warrant_review_item_count": 13,
                "pending_warrant_review_item_count": 13,
                "edge_warrant_granted": False,
                "node_warrant_changed": False,
                "brittleness_recalculated": False,
                "fault_status_changed": False,
                "claim_graph_modified": False,
            }
        ],
    )
    checklist = """# Computational Observability Edge-Warrant Review Checklist

For each item, choose `ACCEPT_PROPOSED`, `REVISE`, or `REJECT`. Acceptance approves only the relation-level warrant proposed in the register and does not grant it in this review package.

## Review items

""" + "\n".join(checklist_rows) + """

## Required boundary attestations

- [ ] All thirteen items were reviewed independently.
- [ ] The six boundary relations remain zero-positive-support relations.
- [ ] No item warrants the full `PROPOSED-COMPOBS-1` node.
- [ ] All twelve no-edge sources remain warrant-ineligible.
- [ ] Review completion grants no warrant and changes no graph, score, brittleness, fault, or monograph state.
"""
    brief = """# Computational Observability Edge-Warrant Review Brief

## Decision requested

Review thirteen relation-level warrant proposals. Seven are narrowly positive precedents; six are boundary relations that count as zero positive support. The recommendation is `ACCEPT_PROPOSED` for each item because every proposal repeats the exact integrated edge scope and limitations without promotion.

Acceptance opens a separate warrant-integration gate. It does not grant a warrant here.

## Items

""" + "\n\n".join(brief_rows) + "\n"
    readme = f"""# Computational Observability Typed Source-Edge Warrant Review v0.1

This locked package prepares independent human review of thirteen integrated source relations. It recommends four bounded formal warrants, two bounded method warrants, one bounded engineering warrant, and six non-positive boundary warrants.

All decisions remain pending. No edge warrant, node warrant, graph change, score change, brittleness recalculation, fault change, monograph edit, publication action, commit, or push occurs here.

The next gate is `{NEXT_GATE}`.
"""
    (PACKAGE / "review-checklist.md").write_text(checklist, encoding="utf-8")
    (PACKAGE / "review-brief.md").write_text(brief, encoding="utf-8")
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    content_names = [
        "README.md",
        "warrant-review-contract.json",
        "warrant-review-register.jsonl",
        "deferred-warrant-gaps.jsonl",
        "decision-record.schema.json",
        "decision-record.template.json",
        "review-brief.md",
        "review-checklist.md",
        "review-state.json",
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
        "contract_sha256": contract_hash,
        "parent_hashes": PARENT_HASHES,
        "review_files_sha256": content_hashes,
        "warrant_review_ids": [item["warrant_review_id"] for item in register],
        "edge_ids": [item["edge_id"] for item in register],
        "deferred_ineligible_ids": [item["deferred_id"] for item in deferred_gaps],
        "counts": counts,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "review.lock.json", lock)


if __name__ == "__main__":
    build()

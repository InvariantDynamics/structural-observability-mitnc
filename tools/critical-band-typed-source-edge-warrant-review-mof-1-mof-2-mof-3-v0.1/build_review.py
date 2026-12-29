#!/usr/bin/env python3
"""Build the pending MOF-family typed-edge warrant-review package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = ROOT / "projects/structural-observability-theory/research-monograph"
INTEGRATION = MONOGRAPH / "critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1"
PACKAGE = MONOGRAPH / "critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1"

PACKAGE_ID = "critical-band-typed-source-edge-warrant-review-mof-1-mof-2-mof-3-v0.1"
STATUS = "READY_FOR_HUMAN_MOF123_EDGE_WARRANT_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_WARRANT_REVIEW_DECISION"
CREATED_AT = "2026-08-27T21:53:44-05:00"

PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "5afcec8db781f9d98532f9a7976d5fb5e3b9a1400399d3db96006efb15baffde",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/integration.lock.json":
        "a49426a44897b8711ad63b3b67e490aac78b248240d1a599384f9ddadcad18d8",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/typed-source-edges.jsonl":
        "c58bb12e6a3cbe8304ac37a5fa51578bab4e8c75bce96da734ff751489a95339",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/deferred-no-edge-readback.jsonl":
        "5187de54afe640c4f254df85982737519b2582f243815b2948dee0d403127023",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/claim-edge-summary.jsonl":
        "a7a34b87baa6ef4c21338c161fafd411fc953522ca91b2e553cf1542b5e6bfb2",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/fault-routing-readback.jsonl":
        "e8cbf89dadd185adf2e038c27aafcc0f43d7b7c4e7e388e5585df2e2f08f77c5",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/typed-source-edge.schema.json":
        "1b702ae4955202ba34361f767fdd93ed2457468401a1991e5fb72e10bfa01b88",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1/integration-state.json":
        "94590533e2461eed63ffcf65b03e7f0b2192e26b9c6968ee83a79ccfeb1a3457",
}

NODE_STATUSES = {
    "MOF-1": "E0_DEFINITION_FULL_TYPED_RELATION_UNSUPPORTED",
    "MOF-2": "E0_MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT",
    "MOF-3": "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED",
}

WARRANT_CLASS_BY_RELATION = {
    "BOUNDED_ARCHITECTURE_PRECEDENT": "BOUNDED_ARCHITECTURE_WARRANT",
    "BOUNDED_CONCEPTUAL_PRECEDENT": "BOUNDED_CONCEPTUAL_WARRANT",
    "BOUNDED_METHOD_SUPPORT": "BOUNDED_METHOD_WARRANT",
    "BOUNDED_EMPIRICAL_PRECEDENT": "BOUNDED_EMPIRICAL_WARRANT",
    "BOUNDARY_OR_LIMITATION": "BOUNDARY_RELATION_WARRANT",
}

WARRANT_CLASS_DEFINITIONS = {
    "BOUNDED_ARCHITECTURE_WARRANT": {
        "meaning": "The source may warrant only the named architecture precedent under the recorded system assumptions.",
        "positive_support": True,
    },
    "BOUNDED_CONCEPTUAL_WARRANT": {
        "meaning": "The source may warrant only the named conceptual precedent in its recorded measurement setting.",
        "positive_support": True,
    },
    "BOUNDED_METHOD_WARRANT": {
        "meaning": "The source may warrant only the named method or measurement relation under its recorded assumptions.",
        "positive_support": True,
    },
    "BOUNDED_EMPIRICAL_WARRANT": {
        "meaning": "The source may warrant only the named task-specific empirical precedent, with its recorded simulation or experiment limits.",
        "positive_support": True,
    },
    "BOUNDARY_RELATION_WARRANT": {
        "meaning": "The source may warrant only the named limitation or rival-mechanism boundary and contributes zero positive support.",
        "positive_support": False,
    },
}
for definition in WARRANT_CLASS_DEFINITIONS.values():
    definition.update(
        {
            "may_warrant_full_node_claim": False,
            "may_change_node_warrant": False,
            "may_change_node_status": False,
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
    key: value
    for key, value in AUTHORITY.items()
    if key != "human_edge_warrant_review_completed"
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, values: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n" for value in values),
        encoding="utf-8",
    )


def source_citation(edge: dict[str, Any]) -> str:
    source = edge["source_identity"]
    authors = ", ".join(source["authors"])
    doi = f" DOI: {source['doi']}" if source["doi"] else ""
    return f"{authors} ({source['year']}). {source['title']}. {source['venue']}.{doi}"


def warrant_scope(edge: dict[str, Any], warrant_class: str) -> str:
    prefixes = {
        "BOUNDED_ARCHITECTURE_WARRANT": "Warrant only the accepted architecture precedent",
        "BOUNDED_CONCEPTUAL_WARRANT": "Warrant only the accepted conceptual precedent",
        "BOUNDED_METHOD_WARRANT": "Warrant only the accepted method or measurement relation",
        "BOUNDED_EMPIRICAL_WARRANT": "Warrant only the accepted task-specific empirical precedent",
        "BOUNDARY_RELATION_WARRANT": "Warrant only the accepted non-positive limitation or rival-mechanism boundary",
    }
    return f"{prefixes[warrant_class]}: {edge['claim_fragment_text']}"


def decision_schema() -> dict[str, Any]:
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:mof123:edge-warrant-review-decision:v0.1",
        "type": "object",
        "additionalProperties": False,
        "required": [
            "artifact", "version", "record_status", "parent_contract_sha256",
            "reviewer", "review_items", "overall_disposition", "overall_rationale",
            "attestation", "authority_boundary",
        ],
        "properties": {
            "artifact": {"const": "critical-band-mof123-edge-warrant-review-decision-v0.1"},
            "version": {"const": "v0.1"},
            "record_status": {"enum": ["DRAFT_REVIEW_RECORD", "REVIEW_COMPLETE"]},
            "parent_contract_sha256": {"type": "string", "pattern": "^[a-f0-9]{64}$"},
            "reviewer": {
                "type": "object", "additionalProperties": False,
                "required": ["reviewer_id", "reviewed_at"],
                "properties": {
                    "reviewer_id": {"type": ["string", "null"]},
                    "reviewed_at": {"type": ["string", "null"], "format": "date-time"},
                },
            },
            "review_items": {
                "type": "array", "minItems": 11, "maxItems": 11,
                "items": {
                    "type": "object", "additionalProperties": False,
                    "required": ["id", "edge_id", "disposition", "notes", "change_requests"],
                    "properties": {
                        "id": {"type": "string", "pattern": "^MOF123-EWARRANT-REV-[0-9]{2}$"},
                        "edge_id": {"type": "string", "pattern": "^MOF123-TYPED-EDGE-[0-9]{4}$"},
                        "disposition": {"enum": ["PENDING", "ACCEPT_PROPOSED", "REVISE", "REJECT"]},
                        "notes": {"type": ["string", "null"]},
                        "change_requests": {"type": "array", "items": {"type": "string", "minLength": 1}},
                    },
                },
            },
            "overall_disposition": {
                "enum": [
                    "PENDING", "ACCEPT_MOF123_EDGE_WARRANT_REVIEW",
                    "REVISE_MOF123_EDGE_WARRANT_REVIEW", "REJECT_MOF123_EDGE_WARRANT_REVIEW",
                ]
            },
            "overall_rationale": {"type": ["string", "null"]},
            "attestation": {
                "type": "object", "additionalProperties": False,
                "required": [
                    "all_eleven_items_reviewed", "positive_and_boundary_classes_kept_separate",
                    "all_three_no_edge_sources_remain_ineligible", "mof1_full_typed_relation_withheld",
                    "mof2_formula_equivalence_remains_unproven",
                    "mof3_general_claim_and_proxy_gap_remain_unresolved",
                    "downstream_gates_remain_closed", "reviewer_signature",
                ],
                "properties": {
                    "all_eleven_items_reviewed": {"type": "boolean"},
                    "positive_and_boundary_classes_kept_separate": {"type": "boolean"},
                    "all_three_no_edge_sources_remain_ineligible": {"type": "boolean"},
                    "mof1_full_typed_relation_withheld": {"type": "boolean"},
                    "mof2_formula_equivalence_remains_unproven": {"type": "boolean"},
                    "mof3_general_claim_and_proxy_gap_remain_unresolved": {"type": "boolean"},
                    "downstream_gates_remain_closed": {"type": "boolean"},
                    "reviewer_signature": {"type": ["string", "null"]},
                },
            },
            "authority_boundary": {
                "type": "object", "additionalProperties": False,
                "required": list(DECISION_AUTHORITY),
                "properties": {key: {"const": value} for key, value in DECISION_AUTHORITY.items()},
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
    faults = read_jsonl(INTEGRATION / "fault-routing-readback.jsonl")
    if len(edges) != 11 or len(deferred) != 3 or len(faults) != 1:
        raise RuntimeError("unexpected MOF integration roster")

    register: list[dict[str, Any]] = []
    checklist_rows: list[str] = []
    brief_rows: list[str] = []
    for index, edge in enumerate(edges, start=1):
        review_id = f"MOF123-EWARRANT-REV-{index:02d}"
        warrant_class = WARRANT_CLASS_BY_RELATION[edge["relation_type"]]
        positive = WARRANT_CLASS_DEFINITIONS[warrant_class]["positive_support"]
        record = {
            "warrant_review_id": review_id,
            "edge_id": edge["edge_id"],
            "proposal_id": edge["proposal_id"],
            "claim_fragment_id": edge["claim_fragment_id"],
            "node_id": edge["node_id"],
            "exact_internal_claim": edge["claim_fragment_text"],
            "excluded_scope": edge["excluded_scope"],
            "internal_anchor_ids": edge["internal_anchor_ids"],
            "external_source_id": edge["external_source_id"],
            "source_excerpt_id": edge["source_excerpt_id"],
            "source_locator": edge["source_locator"],
            "source_citation": source_citation(edge),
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
            "node_status_changed": False,
            "brittleness_recalculated": False,
        }
        register.append(record)
        checklist_rows.extend(
            [
                f"## `{review_id}` — {edge['source_identity']['title']}",
                "",
                f"- [ ] Accept `{warrant_class}` only for the exact `{edge['claim_fragment_id']}` relation.",
                f"- [ ] Preserve `{edge['polarity']}` and positive-support counting as `{str(positive).lower()}`.",
                f"- [ ] Preserve the limitation: {edge['limitation']}",
                "",
            ]
        )
        brief_rows.extend(
            [
                f"### {index}. {edge['source_identity']['title']} — `{warrant_class}`",
                "",
                f"- Node and edge: `{edge['node_id']}` / `{edge['edge_id']}`",
                f"- Counts as positive support: `{str(positive).lower()}`",
                f"- Warrant only: {record['warrant_scope']}",
                f"- Source: {record['source_citation']}",
                f"- Locator: `{edge['source_locator']}`",
                f"- Limitation: {edge['limitation']}",
                f"- Do not infer: {'; '.join(edge['prohibited_inferences'])}",
                "- Recommendation: `ACCEPT_PROPOSED` at this exact scope.",
                "",
            ]
        )

    deferred_gaps = [
        {
            **item,
            "warrant_review_eligible": False,
            "ineligibility_reason": "No typed claim-source edge exists; a relation warrant cannot be reviewed or granted.",
            "external_source_warrant_granted": False,
            "edge_warrant_granted": False,
            "node_warrant_changed": False,
            "node_status_changed": False,
        }
        for item in deferred
    ]

    counts = {
        "warrant_review_items": 11,
        "pending_warrant_review_items": 11,
        "recommended_accept_proposed": 11,
        "proposed_bounded_architecture_warrants": 2,
        "proposed_bounded_conceptual_warrants": 1,
        "proposed_bounded_method_warrants": 3,
        "proposed_bounded_empirical_warrants": 3,
        "proposed_boundary_relation_warrants": 2,
        "proposed_positive_support_relations": 9,
        "proposed_non_positive_boundary_relations": 2,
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
    contract = {
        "artifact": "critical-band-mof123-edge-warrant-review-contract-v0.1",
        "version": "v0.1",
        "created_at": CREATED_AT,
        "status": STATUS,
        "scope": (
            "Human review of eleven integrated MOF-1 / MOF-2 / MOF-3 relations: nine proposed bounded positive relation warrants "
            "and two proposed zero-positive-support boundary warrants. Three no-edge sources remain ineligible. No warrant or downstream mutation is created."
        ),
        "parent_hashes": PARENT_HASHES,
        "warrant_classes": WARRANT_CLASS_DEFINITIONS,
        "proposed_outcome_counts": {
            "BOUNDED_ARCHITECTURE_WARRANT": 2,
            "BOUNDED_CONCEPTUAL_WARRANT": 1,
            "BOUNDED_METHOD_WARRANT": 3,
            "BOUNDED_EMPIRICAL_WARRANT": 3,
            "BOUNDARY_RELATION_WARRANT": 2,
        },
        "decision_rules": [
            "Review each of the eleven integrated relations independently.",
            "ACCEPT_PROPOSED accepts only the proposed warrant class, exact claim fragment, source binding, scope, polarity, limitation, prohibited inferences, and rejection conditions in the register.",
            "A BOUNDARY_RELATION_WARRANT contributes zero positive support.",
            "A bounded positive warrant applies only to the named architecture, conceptual, method, or empirical relation and cannot warrant a full MOF node.",
            "The two Grebe relations remain non-positive boundary evidence and cannot be counted as support for the MOF-2 formula set or the general MOF-3 claim.",
            "The empirical warrants remain task- and method-specific; they do not establish generic field steepness, observer intelligibility, navigation difficulty, or superiority over telemetry.",
            "REVISE must name the field and replacement language.",
            "REJECT requires a rationale and leaves the edge unwarranted.",
            "A completed review opens a separate warrant-integration gate and grants no warrant by itself.",
            "The three DEFERRED_NO_EDGE sources remain warrant-ineligible.",
            "Node warrants, node stages, graph state, scores, brittleness, faults, and monograph text require later separate gates.",
        ],
        "current_state": {**counts, "overall_disposition": "PENDING"},
        "node_statuses": NODE_STATUSES,
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "authority": AUTHORITY,
        "next_gate": NEXT_GATE,
    }

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "warrant-review-contract.json", contract)
    contract_hash = sha256(PACKAGE / "warrant-review-contract.json")
    template = {
        "artifact": "critical-band-mof123-edge-warrant-review-decision-v0.1",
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
            "all_eleven_items_reviewed": False,
            "positive_and_boundary_classes_kept_separate": False,
            "all_three_no_edge_sources_remain_ineligible": False,
            "mof1_full_typed_relation_withheld": False,
            "mof2_formula_equivalence_remains_unproven": False,
            "mof3_general_claim_and_proxy_gap_remain_unresolved": False,
            "downstream_gates_remain_closed": False,
            "reviewer_signature": None,
        },
        "authority_boundary": DECISION_AUTHORITY,
    }
    write_json(PACKAGE / "decision-record.schema.json", decision_schema())
    write_json(PACKAGE / "decision-record.template.json", template)
    write_jsonl(PACKAGE / "warrant-review-register.jsonl", register)
    write_jsonl(PACKAGE / "deferred-warrant-gaps.jsonl", deferred_gaps)
    fault_readback = [
        {
            **faults[0],
            "review_effect": (
                "Eleven warrant proposals await human decision. No direct fault binding exists, no edge or source warrant exists, "
                "and F06, F10, F28, and F29 remain adjacent future constraints only."
            ),
            "warrant_effect": "NONE",
            "status_change_authorized": False,
            "fault_status_changed": False,
            "fault_closed": False,
        }
    ]
    write_jsonl(PACKAGE / "fault-routing-readback.jsonl", fault_readback)
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "overall_disposition": "PENDING",
        "node_statuses": NODE_STATUSES,
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "authority": AUTHORITY,
    }
    write_json(PACKAGE / "review-state.json", state)
    write_jsonl(
        PACKAGE / "resolution-events.jsonl",
        [
            {
                "event_id": "MOF123-EWARRANT-REVIEW-BUILD-0001",
                "event_type": "EDGE_WARRANT_REVIEW_PACKAGE_BUILT",
                "created_at": CREATED_AT,
                "warrant_review_item_count": 11,
                "pending_warrant_review_item_count": 11,
                "edge_warrant_granted": False,
                "node_warrant_changed": False,
                "node_status_changed": False,
                "brittleness_recalculated": False,
                "fault_status_changed": False,
                "claim_graph_modified": False,
            }
        ],
    )

    checklist = """# MOF-1 / MOF-2 / MOF-3 Edge-Warrant Review Checklist

For each item, choose `ACCEPT_PROPOSED`, `REVISE`, or `REJECT`. Acceptance approves only the exact relation-level warrant proposed in the register. It does not grant the warrant in this review package.

""" + "\n".join(checklist_rows) + """## Overall boundary

- [ ] All eleven items were reviewed independently.
- [ ] The two Grebe boundary relations remain zero-positive-support relations.
- [ ] Kocák, TarMAC, and RSA remain no-edge and warrant-ineligible.
- [ ] The full MOF-1 typed formation relation remains unsupported.
- [ ] The MOF-2 distance constructions remain unproven as equivalent.
- [ ] The general MOF-3 claim remains E0 and its internal E2 proxy link remains unresolved.
- [ ] No full-node warrant, node-stage change, graph change, score, brittleness, fault, or monograph effect is accepted here.
- [ ] No publication, commit, or push is authorized.
"""
    brief = """# MOF-1 / MOF-2 / MOF-3 Edge-Warrant Review Brief

## Decision requested

Review eleven exact claim-source relationships. Nine are narrowly positive precedents or methods. Two are non-positive boundary records and must count as zero positive support. The recommendation is `ACCEPT_PROPOSED` for each item at its exact recorded scope.

Acceptance would open a separate warrant-integration gate. It grants no warrant here.

## Plain-language walkthrough

""" + "\n".join(brief_rows) + """
## Recommended overall disposition

`ACCEPT_MOF123_EDGE_WARRANT_REVIEW`, limited exactly to the nine bounded positive proposals and two non-positive boundary proposals above. A later integration artifact would still be required before any warrant exists.
"""
    readme = f"""# MOF-1 / MOF-2 / MOF-3 Typed Source-Edge Warrant Review v0.1

This locked package prepares independent human review of eleven integrated source relations. It recommends two bounded architecture warrants, one bounded conceptual warrant, three bounded method warrants, three bounded empirical warrants, and two non-positive boundary warrants.

All decisions remain pending. The three accepted no-edge sources remain warrant-ineligible. No edge warrant, node warrant, node-stage change, graph change, score change, brittleness recalculation, fault change, monograph edit, publication action, commit, or push occurs here.

The next gate is `{NEXT_GATE}`.
"""
    (PACKAGE / "review-checklist.md").write_text(checklist, encoding="utf-8")
    (PACKAGE / "review-brief.md").write_text(brief, encoding="utf-8")
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    content_names = [
        "README.md", "warrant-review-contract.json", "warrant-review-register.jsonl",
        "deferred-warrant-gaps.jsonl", "decision-record.schema.json",
        "decision-record.template.json", "review-brief.md", "review-checklist.md",
        "review-state.json", "fault-routing-readback.jsonl", "resolution-events.jsonl",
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
        "contract_sha256": contract_hash,
        "parent_hashes": PARENT_HASHES,
        "review_files_sha256": content_hashes,
        "warrant_review_ids": [item["warrant_review_id"] for item in register],
        "edge_ids": [item["edge_id"] for item in register],
        "deferred_ineligible_ids": [item["deferred_id"] for item in deferred_gaps],
        "counts": counts,
        "node_statuses": NODE_STATUSES,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "review.lock.json", lock)


if __name__ == "__main__":
    build()

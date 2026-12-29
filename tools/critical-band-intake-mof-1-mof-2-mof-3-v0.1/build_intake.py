#!/usr/bin/env python3
"""Build the hash-bound MOF-1 / MOF-2 / MOF-3 Critical-band intake."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
SEED = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-mof-1-mof-2-mof-3-v0.1"
)
STATUS = "READY_FOR_INTERNAL_PASSAGE_ADJUDICATION_NOT_STARTED"
NEXT_GATE = "EXECUTE_MOF_1_MOF_2_MOF_3_INTERNAL_PASSAGE_ADJUDICATION"
SELECTED_NODE_IDS = ("MOF-1", "MOF-2", "MOF-3")

SUPPLEMENTAL_PASSAGES = {
    "MOF-1": (
        "PASS-SRC-021-00060",
        "PASS-SRC-023-00097",
        "PASS-INT-P05-00023",
        "PASS-INT-P05-00024",
    ),
    "MOF-2": (
        "PASS-SRC-021-00060",
        "PASS-SRC-023-00097",
        "PASS-INT-P05-00027",
    ),
    "MOF-3": (
        "PASS-SRC-021-00060",
        "PASS-SRC-023-00097",
        "PASS-INT-P05-00064",
    ),
}

PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/manifest-v0.5.json":
        "d064b2b8337d4416d7d3d28f423853b5f138c48c0192060a3bd9b12e75e9c84c",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/seed.lock.json":
        "fe7a8affb53e8509cf5e381960c06cca87e5f7e054dcea0b766ecc67b57fcfad",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/claim-graph-spine-data.json":
        "cb004f64bb50b737154d5240dd8baee24dbe01feecc4c71be83870d413511dfc",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/node-brittleness.jsonl":
        "36ff848ede25389d5be5d548e6886c8a983c5feec4b8343d9de093a1e2f4d7fb",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/critical-band-rerank-v0.5.jsonl":
        "0c377adbdee6cc31c587222871f3d0d1a5a3e7fae210f259eb89975e06fe8536",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/internal-passages.jsonl":
        "1eb78cfe5fd6e55dc7244ee1039f57c0c8e4f3519bcda63c70a8c1854e5cd932",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/internal-source-registry.jsonl":
        "2a11bbc1c4fb06520c7b9959f93bb599fc6a756a5d4aa0b17562f035b4d3e770",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/node-internal-passage-mappings.jsonl":
        "2d479094fafc9140819bd91de87d7755f059e4769eee380d32bd66d4a340ab8d",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/node-external-reading-edges.jsonl":
        "dc2351b77eb4ed6c1238c574eeeb6d572fda177ce155f95eb240d2b186cb31fc",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/external-source-registry.jsonl":
        "058f649b1398e571e5ad2e2a33198d23d35bab38d406e0876d8e43c64ba0d6c6",
    "projects/structural-observability-theory/research-monograph/"
    "fault-ledger/research-monograph-fault-ledger.xlsx":
        "7cd094bb1bd94eb4098d0070acd7675347e156b66796200d7f668d9a57c1412e",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"expected JSON object line: {path}")
        rows.append(value)
    return rows


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )


def verify_parent_hashes() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")


def build() -> None:
    verify_parent_hashes()
    PACKAGE.mkdir(parents=True, exist_ok=True)

    spine = read_json(SEED / "claim-graph-spine-data.json")
    graph_nodes = {row["node_id"]: row for row in spine["nodes"]}
    brittleness = {row["node_id"]: row for row in read_jsonl(SEED / "node-brittleness.jsonl")}
    rerank = {row["node_id"]: row for row in read_jsonl(SEED / "critical-band-rerank-v0.5.jsonl")}
    mappings = sorted(
        (
            row for row in read_jsonl(SEED / "node-internal-passage-mappings.jsonl")
            if row.get("node_id") in SELECTED_NODE_IDS
        ),
        key=lambda row: row["mapping_id"],
    )
    passages = {row["passage_id"]: row for row in read_jsonl(SEED / "internal-passages.jsonl")}
    external_edges = sorted(
        (
            row for row in read_jsonl(SEED / "node-external-reading-edges.jsonl")
            if row.get("node_id") in SELECTED_NODE_IDS
        ),
        key=lambda row: row["edge_id"],
    )
    external_sources = {
        row["external_source_id"]: row
        for row in read_jsonl(SEED / "external-source-registry.jsonl")
    }

    supplemental = []
    for node_id, passage_ids in SUPPLEMENTAL_PASSAGES.items():
        for index, passage_id in enumerate(passage_ids, start=1):
            role = (
                "Exact claim-graph anchor candidate"
                if passage_id.startswith("PASS-SRC-")
                else "Formal definition or boundary candidate"
            )
            supplemental.append(
                {
                    "candidate_id": f"SUP-{node_id}-{index:02d}",
                    "node_id": node_id,
                    "candidate_role": role,
                    "selection_reason": (
                        "The frozen passage states the node definition, a directly relevant formal construction, "
                        "or an explicit limit, but it was absent from this node's eight machine-ranked mappings."
                    ),
                    "adjudication_status": "PENDING_NOT_ADJUDICATED",
                    "warrant_status": "NO_WARRANT",
                    "parent_passage": passages[passage_id],
                }
            )

    source_ids = {row["source_id"] for row in mappings} | {
        row["parent_passage"]["source_id"] for row in supplemental
    }
    internal_sources = sorted(
        (
            row for row in read_jsonl(SEED / "internal-source-registry.jsonl")
            if row.get("source_id") in source_ids
        ),
        key=lambda row: row["source_id"],
    )
    external_intake = [
        {
            "intake_id": f"INTAKE-{edge['edge_id']}",
            "node_id": edge["node_id"],
            "parent_edge": edge,
            "parent_source": external_sources[edge["external_source_id"]],
            "full_text_access_status": "NOT_ASSESSED",
            "appraisal_status": "NOT_APPRAISED_METADATA_ONLY",
            "selection_status": "CANDIDATE_NOT_SELECTED_AS_SUPPORT",
            "warrant_status": "NO_WARRANT",
        }
        for edge in external_edges
    ]

    node_rationales = {
        "MOF-1": (
            "Selected as the definitional dependency for the MOF family: it fixes the field as an "
            "observer-relation object rather than a connectivity graph."
        ),
        "MOF-2": (
            "Selected as the metric dependency: MOF-3 cannot be appraised coherently until the proposed "
            "observer-relative distance and its limits are fixed."
        ),
        "MOF-3": (
            "Selected as the primary ranked node because it is the highest eligible Critical-band node in "
            "the frozen v0.5 rerank."
        ),
    }
    node_register = [
        {
            "node_id": node_id,
            "selection_status": "SELECTED_FOR_NEXT_BOUNDED_SLICE",
            "graph_node": graph_nodes[node_id],
            "brittleness_record": brittleness[node_id],
            "critical_rerank_record": rerank[node_id],
            "selection_rationale": node_rationales[node_id],
            "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
            "appraisal_status": "NOT_STARTED",
            "warrant_status": "NO_WARRANT",
        }
        for node_id in SELECTED_NODE_IDS
    ]

    selection_candidates = [
        {
            "node_id": "MOF-3",
            "score": brittleness["MOF-3"]["brittleness_score"],
            "eligible_rank": rerank["MOF-3"]["eligible_rank"],
            "disposition": "SELECTED_PRIMARY",
            "reason": "Highest eligible Critical-band node after the v0.5 COMPOBS-1 integration.",
        },
        {
            "node_id": "MOF-1",
            "score": brittleness["MOF-1"]["brittleness_score"],
            "eligible_rank": rerank["MOF-1"]["eligible_rank"],
            "disposition": "SELECTED_DEFINITIONAL_DEPENDENCY",
            "reason": "Defines the MOF object required to interpret MOF-2 and MOF-3.",
        },
        {
            "node_id": "MOF-2",
            "score": brittleness["MOF-2"]["brittleness_score"],
            "eligible_rank": rerank["MOF-2"]["eligible_rank"],
            "disposition": "SELECTED_METRIC_DEPENDENCY",
            "reason": "Defines the observer-relative distance required to interpret MOF-3's steepness claim.",
        },
        {
            "node_id": "ARR-6",
            "score": brittleness["ARR-6"]["brittleness_score"],
            "eligible_rank": rerank["ARR-6"]["eligible_rank"],
            "disposition": "DEFERRED_SEPARATE_ARRAY_SLICE",
            "reason": "Separate Epistemic Array rendering and governance claim; including it would break family coherence.",
        },
        {
            "node_id": "TRN-1",
            "score": brittleness["TRN-1"]["brittleness_score"],
            "eligible_rank": rerank["TRN-1"]["eligible_rank"],
            "disposition": "DEFERRED_SEPARATE_TRANSFORMATION_SLICE",
            "reason": "Separate transformation/recoverability family with a different review stream.",
        },
        {
            "node_id": "PSST-1",
            "score": brittleness["PSST-1"]["brittleness_score"],
            "eligible_rank": rerank["PSST-1"]["eligible_rank"],
            "disposition": "DEFERRED_BROADER_FAMILY_SLICE",
            "reason": "Broader social and phenomenological family requiring its own claim-boundary review.",
        },
        {
            "node_id": "CAU-1",
            "score": brittleness["CAU-1"]["brittleness_score"],
            "eligible_rank": rerank["CAU-1"]["eligible_rank"],
            "disposition": "DEFER_TO_GRAPH_REPAIR",
            "reason": "No node definition was recovered; repair identity before literature review.",
        },
    ]

    fault_routes = [
        {
            "route_id": "FAULT-ROUTE-MOF-123-V0.1",
            "selected_node_ids": list(SELECTED_NODE_IDS),
            "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
            "ledger_locator": "Fault Ledger",
            "ledger_search_terms": [
                "MOF",
                "Mutual Observability Field",
                "observability distance",
                "navigational difficulty",
            ],
            "nearest_related_faults_not_bound": [
                {"fault_id": "F06", "relation": "ADJACENT_FIELD_TYPING_BOUNDARY"},
                {"fault_id": "F10", "relation": "ADJACENT_NO_ADVANTAGE_INFERENCE_BOUNDARY"},
                {"fault_id": "F28", "relation": "ADJACENT_FUTURE_NOVELTY_AUDIT"},
                {"fault_id": "F29", "relation": "ADJACENT_LITERAL_VERSUS_ANALOGICAL_VOCABULARY_BOUNDARY"},
            ],
            "slice_effect": (
                "No fault is assigned, opened, updated, advanced, or closed. Adjacent ledger entries are "
                "recorded only as future review boundaries."
            ),
        }
    ]

    search_plans = [
        {
            "plan_id": "SEARCH-MOF-1-V0.1",
            "node_id": "MOF-1",
            "status": "PREREGISTERED_NOT_EXECUTED",
            "exact_internal_claim_target": (
                "A Mutual Observability Field is a frame-conditioned relation over who or what can observe "
                "whom or what, including directionality, resolution, latency, schema compatibility, "
                "intervention capacity, asymmetry, and uncertainty; it is not merely connectivity."
            ),
            "query_families": [
                "distributed systems observability graph directional sensor relationships",
                "multi-sensor observability relational graph state estimation",
                "network observability information flow latency schema compatibility",
                "observer-relative information geometry multi-view systems",
            ],
            "required_source_roles": [
                "CLOSEST_DEFINITIONAL_PRECEDENT",
                "FORMAL_REPRESENTATION_OR_MEASUREMENT_METHOD",
                "NEIGHBORING_TERMINOLOGY",
                "RIVAL_OR_LIMITATION",
            ],
            "terminology_boundary": (
                "Treat field as a frame-conditioned computational or relational object. Do not infer a "
                "fundamental physical field, smooth manifold, or universal metric."
            ),
            "seed_candidate_rule": "All inherited candidates remain metadata-only until identity, full text, and exact claim fit are assessed.",
            "stop_condition": "Two consecutive search rounds add no new construct, method, rival mechanism, or evidence class.",
        },
        {
            "plan_id": "SEARCH-MOF-2-V0.1",
            "node_id": "MOF-2",
            "status": "PREREGISTERED_NOT_EXECUTED",
            "exact_internal_claim_target": (
                "Observability distance is a task- and frame-conditioned measure of recoverable relation or "
                "distinguishability, so physical proximity alone does not determine epistemic proximity."
            ),
            "query_families": [
                "information geometry distinguishability metric observer channel",
                "observability Gramian induced metric state estimation",
                "Fisher information identifiability geometry sensor placement",
                "task dependent representational similarity distance",
            ],
            "required_source_roles": [
                "METRIC_OR_DEFINITIONAL_PRECEDENT",
                "MEASUREMENT_OR_ESTIMATION_METHOD",
                "SPATIAL_BASELINE_OR_RIVAL",
                "METRIC_LIMITATION_OR_COUNTEREXAMPLE",
            ],
            "terminology_boundary": (
                "Do not assume symmetry, triangle inequality, Euclidean meaning, Riemannian structure, or "
                "universality unless the exact construction establishes it."
            ),
            "seed_candidate_rule": "All inherited candidates remain metadata-only until identity, full text, and exact claim fit are assessed.",
            "stop_condition": "Two consecutive search rounds add no new construct, method, rival mechanism, or evidence class.",
        },
        {
            "plan_id": "SEARCH-MOF-3-V0.1",
            "node_id": "MOF-3",
            "status": "PREREGISTERED_NOT_EXECUTED",
            "exact_internal_claim_target": (
                "For a declared MOF construction and task, rapidly changing or poorly conditioned local field "
                "relations may predict reduced local intelligibility or navigational performance."
            ),
            "query_families": [
                "observability condition number estimation difficulty",
                "singular observability Gramian sensor navigation uncertainty",
                "Fisher information curvature identifiability sloppiness",
                "active sensing navigation uncertainty local information gradient",
            ],
            "required_source_roles": [
                "FORMAL_OR_EMPIRICAL_PRECEDENT",
                "MEASUREMENT_METHOD_AND_MATCHED_BASELINE",
                "RIVAL_MECHANISM",
                "NULL_FAILURE_OR_REPLICATION_EVIDENCE",
            ],
            "terminology_boundary": (
                "Steepness, inconsistency, conditioning, intelligibility, and navigation must each be "
                "operator- and task-defined. Field inconsistency is not automatically curvature. A bounded "
                "proxy result does not establish the general claim or superiority over complete telemetry."
            ),
            "seed_candidate_rule": "All inherited candidates remain metadata-only until identity, full text, and exact claim fit are assessed.",
            "stop_condition": "Two consecutive search rounds add no new construct, method, rival mechanism, or evidence class.",
        },
    ]

    parent_bindings = [
        {"path": path, "sha256": digest}
        for path, digest in sorted(PARENT_HASHES.items())
    ]
    authority_boundary = {
        "internal_passage_adjudication_executed": False,
        "internal_citation_pullthrough_executed": False,
        "literature_search_executed": False,
        "full_text_appraisal_executed": False,
        "external_source_selected": False,
        "typed_edge_created": False,
        "edge_warrant_granted": False,
        "claim_warrant_changed": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "fault_status_changed": False,
        "monograph_text_changed": False,
        "commit_created": False,
        "remote_state_changed": False,
        "publication_authorized": False,
    }
    contract = {
        "artifact": "critical-band-intake-mof-1-mof-2-mof-3-contract-v0.1",
        "version": "v0.1",
        "created_at": "2026-08-27",
        "status": STATUS,
        "scope": (
            "Select and preregister the three-node Mutual Observability Field family as the next bounded "
            "Critical-band review slice from evidence seed v0.5."
        ),
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "selection_rules": [
            "Use the frozen v0.5 eligible Critical-band rerank.",
            "Select MOF-3 as the highest eligible node.",
            "Include MOF-1 and MOF-2 only because they are necessary definitional and metric dependencies.",
            "Keep unrelated high-ranked nodes in separate future slices.",
            "Do not lower brittleness, grant a warrant, or change a fault at selection time.",
        ],
        "review_sequence": [
            "Adjudicate the twenty-four frozen machine-ranked internal passage candidates.",
            "Adjudicate the ten supplemental exact/formal candidates.",
            "Freeze a separate exact claim boundary for MOF-1, MOF-2, and MOF-3.",
            "Pull through only citations attached to accepted internal passages and keep citation gaps explicit.",
            "Only then execute the preregistered external search and full-text appraisal in a later slice.",
        ],
        "parent_bindings": parent_bindings,
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }
    review_state = {
        "artifact": "critical-band-intake-mof-1-mof-2-mof-3-state-v0.1",
        "status": STATUS,
        "selection_complete": True,
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "selected_node_count": len(SELECTED_NODE_IDS),
        "machine_ranked_internal_passage_count": len(mappings),
        "supplemental_internal_anchor_candidate_count": len(supplemental),
        "internal_source_count": len(internal_sources),
        "external_metadata_candidate_count": len(external_intake),
        "unique_external_source_count": len({row["parent_source"]["external_source_id"] for row in external_intake}),
        "search_plan_count": len(search_plans),
        "fault_route_count": len(fault_routes),
        "internal_passage_adjudication_count": 0,
        "internal_citation_pullthrough_count": 0,
        "literature_search_executed": False,
        "full_text_appraised_source_count": 0,
        "typed_edge_count": 0,
        "edge_warrant_count": 0,
        "claim_warrant_count": 0,
        "node_warrant_count": 0,
        "brittleness_recalculation_count": 0,
        "fault_status_change_count": 0,
        "monograph_text_changed": False,
        "commit_created": False,
        "remote_state_changed": False,
        "publication_authorized": False,
        "next_gate": NEXT_GATE,
    }

    readme = """# Critical-Band Intake: MOF-1, MOF-2, and MOF-3 v0.1

This package locks the next bounded monograph review slice from the v0.5 Epistemic Array seed:

- **MOF-1 — The MOF Represents Observer Relationships, Not Merely Connectivity**
- **MOF-2 — Observability Distance Is Epistemic Rather Than Merely Spatial**
- **MOF-3 — Steep or Inconsistent Regions May Mark Navigational Difficulty**

## Why this slice is next

MOF-3 is the highest eligible Critical-band node in the frozen v0.5 rerank. Its meaning depends on the field definition in MOF-1 and the distance construction in MOF-2, so the three nodes are kept together as one family. This prevents the later review from treating MOF-3's headline hypothesis as independent of its definitions.

## What is staged

- three frozen node, brittleness, and rerank records;
- twenty-four machine-ranked internal passage candidates;
- ten supplemental exact claim-graph, formal-definition, and claim-boundary candidates;
- thirteen internal papers represented by those passages;
- twenty-seven inherited external metadata edges representing twenty-four unique source records, all unselected and unwarranted;
- three refined search plans that have not been executed; and
- a no-direct-fault-binding record, with nearby faults retained only as boundaries.

## What this package does not do

No passage has been adjudicated and no citation has been pulled through. No literature search or full-text appraisal has been performed. No external source has been selected as support. No typed evidence edge or warrant has been created. The frozen scores remain MOF-1 = 90 Critical, MOF-2 = 75 Critical, and MOF-3 = 97 Critical. No fault, monograph, commit, remote, or publication state has changed.

The next gate is `EXECUTE_MOF_1_MOF_2_MOF_3_INTERNAL_PASSAGE_ADJUDICATION`.
"""
    rationale = """# Selection Rationale

## Decision

Select MOF-1, MOF-2, and MOF-3 as the next Critical-band family slice.

## Ranking logic

1. MOF-3 is the highest eligible Critical node after v0.5.
2. MOF-1 supplies the field definition required to know what MOF-3 is about.
3. MOF-2 supplies the distance concept required to interpret steepness or inconsistency.
4. ARR-6, TRN-1, and PSST-1 remain eligible but belong to separate conceptual and review streams.
5. CAU-1 still requires graph repair before literature review.

## Brittle spots carried forward

- The machine-ranked passage list misses exact graph statements and important formal definitions already present in the frozen corpus.
- None of the three nodes currently has a resolved internal citation or direct external-support candidate.
- The existing external metadata is discovery material; several records appear terminologically noisy and none has been appraised.
- The words *field*, *distance*, *steep*, *inconsistent*, *intelligibility*, and *navigation* require explicit operational definitions.
- Field inconsistency must not be relabeled as Riemannian curvature without a justified smooth construction.
- The bounded Perceptual Shadows experiment does not establish superiority over complete telemetry and cannot establish the general MOF-3 hypothesis by itself.
- No exact fault-ledger entry names this three-node family, so no direct fault binding is inferred.

## Stop boundary

This slice ends after selection and preregistration. Internal adjudication, citation pull-through, external search, full-text appraisal, evidence-edge typing, warrant decisions, score changes, fault changes, monograph integration, commit, and push all require later gates.
"""

    write_jsonl(PACKAGE / "selected-nodes.jsonl", node_register)
    write_jsonl(PACKAGE / "selection-candidates.jsonl", selection_candidates)
    write_jsonl(PACKAGE / "fault-routing.jsonl", fault_routes)
    write_jsonl(PACKAGE / "internal-source-register.jsonl", internal_sources)
    write_jsonl(PACKAGE / "internal-passage-intake.jsonl", mappings)
    write_jsonl(PACKAGE / "supplemental-internal-anchor-candidates.jsonl", supplemental)
    write_jsonl(PACKAGE / "external-source-intake.jsonl", external_intake)
    write_jsonl(PACKAGE / "search-plans.jsonl", search_plans)
    write_json(PACKAGE / "selection-contract.json", contract)
    write_json(PACKAGE / "review-state.json", review_state)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    (PACKAGE / "selection-rationale.md").write_text(rationale, encoding="utf-8")

    expected_content_names = {
        "README.md",
        "external-source-intake.jsonl",
        "fault-routing.jsonl",
        "internal-passage-intake.jsonl",
        "internal-source-register.jsonl",
        "review-state.json",
        "search-plans.jsonl",
        "selected-nodes.jsonl",
        "selection-candidates.jsonl",
        "selection-contract.json",
        "selection-rationale.md",
        "supplemental-internal-anchor-candidates.jsonl",
    }
    unexpected = {
        path.name for path in PACKAGE.iterdir()
        if path.is_file() and path.name not in expected_content_names | {"manifest.json", "intake.lock.json"}
    }
    if unexpected:
        raise RuntimeError(f"unexpected files in generated package: {sorted(unexpected)}")

    artifact_hashes = {
        name: sha256(PACKAGE / name)
        for name in sorted(expected_content_names)
    }
    counts = {
        "selected_nodes": len(SELECTED_NODE_IDS),
        "machine_ranked_internal_passages": len(mappings),
        "supplemental_internal_anchor_candidates": len(supplemental),
        "internal_sources": len(internal_sources),
        "external_metadata_candidates": len(external_intake),
        "unique_external_sources": len({row["parent_source"]["external_source_id"] for row in external_intake}),
        "search_plans": len(search_plans),
        "fault_routes": len(fault_routes),
        "internal_passage_adjudications": 0,
        "internal_citation_pullthroughs": 0,
        "full_text_appraisals": 0,
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrants": 0,
        "fault_status_changes": 0,
    }
    manifest = {
        "artifact": "critical-band-intake-mof-1-mof-2-mof-3-manifest-v0.1",
        "generated_at": "2026-08-27",
        "status": STATUS,
        "scope": "Selection and preregistration only for MOF-1, MOF-2, and MOF-3.",
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "parent_bindings": parent_bindings,
        "files": [{"file": name, "sha256": digest} for name, digest in artifact_hashes.items()],
        "counts": counts,
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "artifact": "critical-band-intake-mof-1-mof-2-mof-3-lock-v0.1",
        "locked_date": "2026-08-27",
        "status": STATUS,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "parent_bindings": parent_bindings,
        "artifact_hashes": artifact_hashes,
        "counts": counts,
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }
    write_json(PACKAGE / "intake.lock.json", lock)

    print(json.dumps({
        "package": str(PACKAGE),
        "status": STATUS,
        "selected_node_ids": SELECTED_NODE_IDS,
        "counts": counts,
        "next_gate": NEXT_GATE,
    }, indent=2))


if __name__ == "__main__":
    build()

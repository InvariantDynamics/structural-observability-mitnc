#!/usr/bin/env python3
"""Build the pending COMPOBS-1 canonical graph-integration review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-review-v0.1"
)
INTEGRATION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-integration-v0.1"
)
ADJUDICATION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-adjudication-v0.1"
)
APPRAISAL_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-external-appraisal-v0.1"
)
TYPED_EDGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-integration-v0.1"
)
EDGE_WARRANT_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-integration-v0.1"
)
ARRAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
PACKAGE = ROOT / PACKAGE_RELATIVE
INTEGRATION = ROOT / INTEGRATION_RELATIVE
ADJUDICATION = ROOT / ADJUDICATION_RELATIVE
APPRAISAL = ROOT / APPRAISAL_RELATIVE
TYPED_EDGE = ROOT / TYPED_EDGE_RELATIVE
EDGE_WARRANT = ROOT / EDGE_WARRANT_RELATIVE
ARRAY = ROOT / ARRAY_RELATIVE

PACKAGE_ID = "computational-observability-canonical-graph-integration-review-v0.1"
STATUS = "READY_FOR_HUMAN_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW_DECISION"
CREATED_AT = "2026-08-27T10:18:10-05:00"
PARENT_HASHES = {
    f"{INTEGRATION_RELATIVE}/manifest.json": "c188f2042aa847a52891b7ab253cd8772c1fbc19b0ee8a1a0639efbfabcb02e0",
    f"{INTEGRATION_RELATIVE}/integration.lock.json": "7ae6fc463721069b1463cadffb62f0c43d09ab0c667910720bf70012ac0c287a",
    f"{INTEGRATION_RELATIVE}/claim-warrant-status.jsonl": "8046045e8838cd381f37db21187be964b46e9c7c94bbe2dd4b476fdc7cf7e690",
    f"{INTEGRATION_RELATIVE}/node-warrant-status.jsonl": "5667dde8ecad883ae41874d4e98f5dca297c74937fe2db270cb31720e6b0d230",
    f"{INTEGRATION_RELATIVE}/brittleness-eligibility-state.json": "ff7ddb1a7fbc37d8e8ea19c613f5819fb248d3cad4ee8f9048fcf38f320c13d0",
    f"{INTEGRATION_RELATIVE}/non-positive-boundary-status.jsonl": "5ab4dd0e42f05d83e20549f36cf8c38144a2472d354acc86a3bd59254fd93167",
    f"{INTEGRATION_RELATIVE}/fault-routing-readback.json": "24060154ec369813b5fff553c567f9fc4416fa8170c42820837cdedac2fe1029",
    f"{ADJUDICATION_RELATIVE}/proposed-node.json": "bd3e710131b656830b39663f99384135fccc629392258680c0bc5c1f261df66c",
    f"{ADJUDICATION_RELATIVE}/exact-anchor-selection.jsonl": "b53424018d8ed531e6e39b53eaacbdf8b7caee4d3cb22de000860a31dfaaa991",
    f"{ADJUDICATION_RELATIVE}/claim-boundaries.jsonl": "ea5c22f4d1f41d65fb76d7d54d3592edc2bd8b581010b59fb2690dee60084338",
    f"{APPRAISAL_RELATIVE}/appraisal-state.json": "39a60bfa8d38f09c4e25f5dea1ec9cef7267c471abce8c7bd90d987bad3d0dac",
    f"{APPRAISAL_RELATIVE}/full-text-source-appraisals.jsonl": "874c936b524c25dbc58a53be366deced59150204975decdaf3f050bbb25beb40",
    f"{APPRAISAL_RELATIVE}/inherited-candidate-appraisals.jsonl": "0629ec55b5272c45c457b08d350ce05b0ce69a6cd21b79bc8d9ab38f8a2ab5d0",
    f"{APPRAISAL_RELATIVE}/role-coverage.jsonl": "e91d07972a48c53b1cc6f0ea716d5aa92f596faa19280a4190118be8bb6dce3b",
    f"{TYPED_EDGE_RELATIVE}/typed-source-edges.jsonl": "ce08e3a564a3584c7db2c9fda07660b3a7ef40159418bd95efbbe027d2db62dc",
    f"{EDGE_WARRANT_RELATIVE}/edge-warrants.jsonl": "3c8ead9e2e6cf7ecc8e7f6f2c34075e372b372a846e8a7fac66f25918bcee114",
    f"{ARRAY_RELATIVE}/manifest-v0.4.json": "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    f"{ARRAY_RELATIVE}/seed.lock.json": "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "3808cb358589588bf163c311ccebbeca8f6a47186b84a88174dd59495d4b33f1",
    f"{ARRAY_RELATIVE}/node-warrant-status.jsonl": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    f"{ARRAY_RELATIVE}/claim-warrant-status.jsonl": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
}
COUNTS = {
    "review_item_count": 8,
    "pending_review_item_count": 8,
    "recommended_accept_proposed_count": 8,
    "proposed_node_admission_count": 1,
    "proposed_internal_anchor_import_count": 16,
    "appraised_external_source_count": 25,
    "proposed_typed_edge_import_count": 13,
    "proposed_edge_warrant_import_count": 13,
    "proposed_bounded_claim_warrant_import_count": 4,
    "proposed_claim_warrant_withhold_import_count": 9,
    "proposed_node_warrant_grant_count": 0,
    "proposed_initial_brittleness_baseline_count": 1,
    "preserved_boundary_count": 9,
    "mapped_fault_count": 0,
    "graph_mutation_count": 0,
    "score_change_count": 0,
}
AUTHORITY = {
    "parent_claim_warrant_integration_complete": True,
    "graph_integration_review_prepared": True,
    "human_graph_integration_review_completed": False,
    "canonical_node_admitted": False,
    "canonical_node_id_changed": False,
    "internal_anchors_imported": False,
    "typed_edges_imported": False,
    "edge_warrants_imported": False,
    "claim_warrant_overlay_imported": False,
    "node_warrant_changed": False,
    "brittleness_baseline_created": False,
    "score_changed": False,
    "claim_graph_modified": False,
    "base_array_seed_modified": False,
    "fault_mapping_created": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
OUTCOMES = [
    "ACCEPT_COMPOBS_1_CANONICAL_IDENTITY",
    "ADMIT_COMPOBS_1_AS_CONSTRAINED_T1_K1_RESEARCH_NODE_WITH_NO_NODE_WARRANT",
    "ADOPT_EXACT_RELATIONAL_BUDGET_INDEXED_DEFINITION_AND_NINE_BOUNDARIES",
    "IMPORT_SIXTEEN_INTERNAL_DECISION_ANCHORS_AS_LINEAGE_NOT_EXTERNAL_SUPPORT",
    "IMPORT_THIRTEEN_TYPED_EDGES_AND_EDGE_WARRANTS_WITH_SEVEN_POSITIVE_AND_SIX_NON_POSITIVE",
    "IMPORT_FOUR_BOUNDED_CLAIM_WARRANTS_AND_NINE_WITHHOLDINGS_RETAIN_NO_NODE_WARRANT",
    "CREATE_INITIAL_COMPOBS_1_BRITTLENESS_BASELINE_0_LOW_NO_PRIOR_DELTA",
    "REBUILD_AS_V0_5_ONLY_AFTER_ACCEPTANCE_KEEP_V0_4_FROZEN_NO_FAULT_MAPPING",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise RuntimeError(f"expected object: {path}")
    return value


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise RuntimeError(f"expected object line: {path}")
            rows.append(value)
    return rows


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )


def decision_schema() -> dict[str, Any]:
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:combops:canonical-graph-review-decision:v0.1",
        "type": "object",
        "additionalProperties": False,
        "required": ["artifact", "record_status", "reviewer", "review_items", "overall_disposition", "overall_rationale", "attestation"],
        "properties": {
            "artifact": {"const": "computational-observability-canonical-graph-integration-review-decision-v0.1"},
            "record_status": {"enum": ["PENDING_REVIEW", "REVIEW_COMPLETE"]},
            "reviewer": {
                "type": "object", "additionalProperties": False,
                "required": ["reviewer_id", "reviewed_at"],
                "properties": {
                    "reviewer_id": {"type": ["string", "null"]},
                    "reviewed_at": {"type": ["string", "null"], "format": "date-time"},
                },
            },
            "review_items": {
                "type": "array", "minItems": 8, "maxItems": 8,
                "items": {
                    "type": "object", "additionalProperties": False,
                    "required": ["id", "disposition", "notes", "change_requests"],
                    "properties": {
                        "id": {"type": "string", "pattern": "^COMPOBS-GRAPH-REV-[0-9]{2}$"},
                        "disposition": {"enum": ["PENDING", "ACCEPT_PROPOSED", "ACCEPT_WITH_CHANGES", "REJECT"]},
                        "notes": {"type": "string"},
                        "change_requests": {"type": "array", "items": {"type": "string"}},
                    },
                },
            },
            "overall_disposition": {"enum": ["PENDING", "ACCEPT_COMPOBS_1_GRAPH_INTEGRATION_REVIEW", "ACCEPT_WITH_CHANGES", "REJECT"]},
            "overall_rationale": {"type": "string"},
            "attestation": {
                "type": "object", "additionalProperties": False,
                "required": ["all_eight_items_reviewed", "node_admission_boundary_acknowledged", "no_node_warrant_acknowledged", "score_interpretation_acknowledged", "frozen_v0_4_acknowledged", "no_authority_acknowledged", "reviewer_signature"],
                "properties": {
                    "all_eight_items_reviewed": {"type": "boolean"},
                    "node_admission_boundary_acknowledged": {"type": "boolean"},
                    "no_node_warrant_acknowledged": {"type": "boolean"},
                    "score_interpretation_acknowledged": {"type": "boolean"},
                    "frozen_v0_4_acknowledged": {"type": "boolean"},
                    "no_authority_acknowledged": {"type": "boolean"},
                    "reviewer_signature": {"type": ["string", "null"]},
                },
            },
        },
    }


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    source_node = read_json(ADJUDICATION / "proposed-node.json")
    anchors = read_jsonl(ADJUDICATION / "exact-anchor-selection.jsonl")
    boundaries = read_jsonl(ADJUDICATION / "claim-boundaries.jsonl")
    appraisals = read_jsonl(APPRAISAL / "full-text-source-appraisals.jsonl")
    inherited = read_jsonl(APPRAISAL / "inherited-candidate-appraisals.jsonl")
    roles = read_jsonl(APPRAISAL / "role-coverage.jsonl")
    typed_edges = read_jsonl(TYPED_EDGE / "typed-source-edges.jsonl")
    edge_warrants = read_jsonl(EDGE_WARRANT / "edge-warrants.jsonl")
    claim_statuses = read_jsonl(INTEGRATION / "claim-warrant-status.jsonl")
    graph = read_json(ARRAY / "claim-graph-spine-data.json")
    if any(node.get("node_id") in {"PROPOSED-COMPOBS-1", "COMPOBS-1"} for node in graph["nodes"]):
        raise RuntimeError("COMPOBS node unexpectedly present in canonical v0.4 graph")
    if not (
        len(anchors) == 16
        and len(boundaries) == 9
        and len(appraisals) == 25
        and len(inherited) == 20
        and len(roles) == 8
        and len(typed_edges) == 13
        and len(edge_warrants) == 13
        and len(claim_statuses) == 13
    ):
        raise RuntimeError("unexpected evidence roster")

    proposed_node = {
        "proposal_status": "PENDING_HUMAN_CANONICAL_GRAPH_INTEGRATION_REVIEW",
        "source_node_id": source_node["node_id"],
        "canonical_node_id": "COMPOBS-1",
        "canonical_node_row": {
            "node_id": "COMPOBS-1",
            "title": source_node["title"],
            "origin": "Computational-observability adjudication v0.1",
            "source_page": "Adjudicated synthesis; monograph integration not executed",
            "claim_type": source_node["claim_type"],
            "evidence_stage": source_node["evidence_stage"],
            "provenance_note": "Internal synthesis with sixteen selected decision anchors, twenty-five appraised external sources, thirteen relation warrants, four bounded standalone claim warrants, and no node warrant.",
            "definition_status": "Defined constrained research node",
            "family": source_node["family"],
            "disposition": "Proposed constrained admission",
            "successor_constraint_ids": "",
            "review_stream": "K1 - recoverability",
            "priority_tier": "T1 - kill-gate support",
            "evidence_requirement": "Composite-node warrant requires direct support for the declared relational tuple plus controlled benchmarks, full cost accounting, verification, and rival or null controls.",
            "search_vocabulary": "computational observability computational irreducibility reducibility pockets predictive equivalence lumpability resource-bounded prediction",
            "anchor_target": 1,
            "method_target": 1,
            "rival_target": 1,
            "null_target": 1,
            "review_status": "Pending canonical graph-integration review",
            "array_status": "Proposed for v0.5 admission; absent from v0.4",
            "notes": "Admission would track a bounded research object. It would not grant a node warrant, prove global irreducibility, establish Structural Observability superiority, or authorize action or publication.",
        },
        "exact_claim": source_node["exact_claim"],
        "formal_signature": source_node["formal_signature"],
        "positive_candidate_rule": source_node["positive_candidate_rule"],
        "negative_rule": source_node["negative_rule"],
        "nearest_existing_node_ids": source_node["nearest_existing_nodes"],
        "context_only_node_ids": source_node["context_only_nodes"],
        "not_claimed": source_node["not_claimed"],
        "node_warrant_status": "NO_NODE_WARRANT",
        "claim_graph_modified": False,
    }

    baseline = {
        "proposal_id": "COMPOBS-GRAPH-BRITTLE-BASELINE-0001",
        "proposal_status": "PENDING_HUMAN_REVIEW_NOT_APPLIED",
        "source_node_id": "PROPOSED-COMPOBS-1",
        "canonical_node_id": "COMPOBS-1",
        "base_seed_version": "v0.4",
        "node_present_in_base_seed": False,
        "prior_score": None,
        "prior_band": None,
        "proposed_initial_components": {
            "internal_grounding_gap": 0,
            "citation_resolution_gap": 0,
            "direct_external_gap": 0,
            "method_gap": 0,
            "rival_gap": 0,
            "role_diversity_gap": 0,
            "candidate_volume_gap": 0,
            "inherited_provenance_gap": 0,
        },
        "proposed_initial_score": 0,
        "proposed_initial_band": "Low",
        "score_change": None,
        "calculation_inputs": {
            "selected_exact_internal_anchor_count": 16,
            "distinct_internal_source_count": 8,
            "verified_inherited_citation_identity_count": 20,
            "appraised_external_source_count": 25,
            "appraisal_role_count": 8,
            "typed_edge_count": 13,
            "edge_warrant_count": 13,
            "positive_edge_warrant_count": 7,
            "bounded_method_warrant_count": 2,
            "non_positive_boundary_warrant_count": 6,
        },
        "calculation_assumption": "Apply the existing generic completeness rubric: selected exact internal anchors remove the grounding gap; verified inherited citation identities remove the citation-resolution gap; thirteen direct relation warrants remove the direct-external gap; method warrants and six limitation or rival boundaries remove the method and rival gaps; eight roles and twenty-five appraised candidates remove diversity and volume gaps; direct bindings remove inherited-provenance dependence.",
        "residual_gaps_outside_score": [
            "The composite COMPOBS-1 node warrant remains withheld.",
            "Nine standalone claim warrants remain withheld.",
            "No controlled benchmark establishes a validated reducibility pocket for the whole node.",
            "No global computational irreducibility or universal shortcut claim is licensed.",
            "No fault mapping, operational authority, or publication authority exists.",
        ],
        "node_warrant_granted": False,
        "interpretation_boundary": "A zero Low score means the generic evidence-chain coverage buckets are populated. It does not mean the composite node is true, scientifically valid, operationally ready, safe, warranted, or authoritative.",
        "brittleness_baseline_created": False,
    }

    overlay_plan = {
        "plan_status": "PENDING_HUMAN_REVIEW_NOT_APPLIED",
        "base_seed_version": "v0.4",
        "proposed_seed_version": "v0.5",
        "canonical_node_id": "COMPOBS-1",
        "imports": {
            "canonical_node_rows": 1,
            "internal_decision_anchors": 16,
            "appraised_external_sources": 25,
            "typed_external_edges": 13,
            "external_edge_warrants": 13,
            "bounded_standalone_claim_warrants": 4,
            "standalone_claim_warrant_withholdings": 9,
            "node_warrant_withholdings": 1,
            "initial_brittleness_baselines": 1,
            "boundary_records": 9,
            "fault_bindings": 0,
        },
        "preserved_counts": {
            "positive_edge_warrants": 7,
            "non_positive_boundary_warrants": 6,
            "node_warrant_grants": 0,
            "fault_status_changes": 0,
            "fault_closures": 0,
        },
        "frozen_base": {
            "v0_4_node_count": len(graph["nodes"]),
            "v0_4_edge_count": len(graph["edges"]),
            "v0_4_modified_by_review": False,
        },
        "rebuild_boundary": "Only an accepted human decision may authorize a new versioned v0.5 build. This review package does not mutate v0.4 or create v0.5.",
    }

    boundary_readback = [
        {
            **boundary,
            "canonical_node_id_if_admitted": "COMPOBS-1",
            "review_recommendation": "PRESERVE_EXACTLY",
            "review_status": "PENDING",
            "graph_integration_applied": False,
        }
        for boundary in boundaries
    ]
    fault_readback = {
        "artifact": "computational-observability-canonical-graph-integration-review-fault-readback-v0.1",
        "source_node_id": "PROPOSED-COMPOBS-1",
        "canonical_node_id_if_admitted": "COMPOBS-1",
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "mapped_fault_ids": [],
        "mapped_fault_count": 0,
        "fault_status_change_count": 0,
        "fault_closure_count": 0,
        "review_recommendation": "RETAIN_NO_FAULT_MAPPING",
        "review_status": "PENDING",
    }

    proposals = [
        {
            "review_item_id": f"COMPOBS-GRAPH-REV-{index:02d}",
            "review_domain": domain,
            "recommended_human_disposition": "ACCEPT_PROPOSED",
            "proposed_outcome": outcome,
            "rationale": rationale,
            "review_status": "PENDING",
            "graph_integration_applied": False,
            "score_changed": False,
            "fault_status_changed": False,
        }
        for index, (domain, outcome, rationale) in enumerate(
            [
                ("CANONICAL_IDENTITY", OUTCOMES[0], "Use COMPOBS-1 only after admission; retain PROPOSED-COMPOBS-1 as the immutable source-package identity."),
                ("NODE_ADMISSION_AND_PLACEMENT", OUTCOMES[1], "The graph can track an E0/E1 constrained research object without converting admission into a node warrant."),
                ("EXACT_DEFINITION_AND_BOUNDARIES", OUTCOMES[2], "The relational tuple, bounded no-observed-shortcut rule, and nine exclusions are the accepted semantic boundary."),
                ("INTERNAL_LINEAGE_IMPORT", OUTCOMES[3], "Sixteen selected passages establish internal lineage and decision context but are not external support."),
                ("EXTERNAL_RELATION_OVERLAY_IMPORT", OUTCOMES[4], "Import the already-reviewed relation layer without altering its seven-positive and six-non-positive polarity."),
                ("CLAIM_AND_NODE_WARRANT_IMPORT", OUTCOMES[5], "Import the four exact claim warrants and nine withholdings while preserving the composite-node withholding."),
                ("INITIAL_BRITTLENESS_BASELINE", OUTCOMES[6], "Every generic evidence-chain completeness bucket is populated, yielding an initial zero Low baseline that remains separate from warrant and validity."),
                ("VERSION_FAULT_AND_AUTHORITY_BOUNDARY", OUTCOMES[7], "Any accepted integration must be a new v0.5 build; v0.4, faults, monograph, publication state, and repository history remain unchanged here."),
            ],
            start=1,
        )
    ]

    review_contract = {
        "artifact": f"{PACKAGE_ID}-contract",
        "created_at": CREATED_AT,
        "objective": "Prepare human review of one constrained COMPOBS-1 canonical node admission, its evidence overlays, its no-node-warrant state, and its proposed first brittleness baseline without applying any proposal.",
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "review_rules": [
            "Graph admission records a research object; it is not a claim or node warrant.",
            "PROPOSED-COMPOBS-1 remains the immutable source identity; COMPOBS-1 is proposed only as the canonical admitted identity.",
            "The exact relational tuple and bounded no-observed-shortcut interpretation remain binding.",
            "Four bounded claim warrants do not compose into a node warrant.",
            "Six non-positive boundary warrants retain zero positive support.",
            "The initial brittleness baseline uses the existing generic completeness rubric and has no prior-score delta.",
            "A Low score does not establish truth, scientific validity, readiness, safety, warrant, or authority.",
            "No fault mapping may be inferred from thematic similarity.",
            "The frozen v0.4 seed cannot be overwritten; any accepted integration requires a separate versioned v0.5 build.",
        ],
        "review_counts": COUNTS,
        "authority_boundary": AUTHORITY,
    }
    decision = {
        "artifact": "computational-observability-canonical-graph-integration-review-decision-v0.1",
        "record_status": "PENDING_REVIEW",
        "reviewer": {"reviewer_id": None, "reviewed_at": None},
        "review_items": [
            {"id": proposal["review_item_id"], "disposition": "PENDING", "notes": "", "change_requests": []}
            for proposal in proposals
        ],
        "overall_disposition": "PENDING",
        "overall_rationale": "",
        "attestation": {
            "all_eight_items_reviewed": False,
            "node_admission_boundary_acknowledged": False,
            "no_node_warrant_acknowledged": False,
            "score_interpretation_acknowledged": False,
            "frozen_v0_4_acknowledged": False,
            "no_authority_acknowledged": False,
            "reviewer_signature": None,
        },
    }
    checklist_lines = [
        "# COMPOBS-1 Canonical Graph-Integration Review Checklist",
        "",
        "For each item, choose `ACCEPT_PROPOSED`, `ACCEPT_WITH_CHANGES`, or `REJECT` in `decision-record.template.json`.",
        "",
    ]
    for proposal in proposals:
        checklist_lines.extend(
            [
                f"## {proposal['review_item_id']} — {proposal['review_domain'].replace('_', ' ').title()}",
                "",
                f"Recommended: `{proposal['recommended_human_disposition']}`",
                "",
                f"Proposed outcome: `{proposal['proposed_outcome']}`",
                "",
                proposal["rationale"],
                "",
                "- [ ] Accept as proposed",
                "- [ ] Accept with changes",
                "- [ ] Reject",
                "",
            ]
        )
    review_brief = f"""# COMPOBS-1 Canonical Graph-Integration Review Brief

This package asks whether to admit one constrained `COMPOBS-1` research node in a future v0.5 Epistemic Array rebuild.

The recommendation is to admit it at `T1 - kill-gate support` in `K1 - recoverability`, while retaining `NO_NODE_WARRANT`. The existing evidence overlay contains sixteen selected internal decision anchors, twenty-five appraised external sources, thirteen typed relations and relation warrants, four bounded standalone claim warrants, nine claim-warrant withholdings, and six non-positive boundaries.

The proposed initial brittleness baseline is `0 Low`. This follows the existing completeness rubric because all eight generic coverage gaps are populated. It does not mean the composite node is true, valid, safe, or warranted. The node warrant remains withheld because relation and fragment warrants do not automatically compose.

No proposal is applied in this package. The frozen v0.4 graph and array remain unchanged.
"""
    readme = f"""# COMPOBS-1 Canonical Graph-Integration Review v0.1

This locked package presents eight pending human decisions for a possible future canonical admission of `COMPOBS-1`.

It proposes one constrained T1/K1 research node, the exact relational definition and nine boundaries, imports of the already-reviewed internal and external evidence overlays, four bounded claim warrants with nine withholdings, continued withholding of the composite node warrant, and an initial brittleness baseline of 0 Low under the existing completeness rubric.

The proposed Low score is not a truth or validity judgment. No node, edge, warrant import, score, fault, monograph, publication, commit, or push change is applied here. Version 0.4 remains frozen.

The next gate is `{NEXT_GATE}`.
"""
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "review_counts": COUNTS,
        "proposed_canonical_node_id": "COMPOBS-1",
        "proposed_priority_tier": "T1 - kill-gate support",
        "proposed_review_stream": "K1 - recoverability",
        "proposed_initial_brittleness_score": 0,
        "proposed_initial_brittleness_band": "Low",
        "proposed_node_warrant_status": "NO_NODE_WARRANT",
        "authority": AUTHORITY,
    }
    event = {
        "event_id": "COMPOBS-GRAPH-REVIEW-EVENT-0001",
        "occurred_at": CREATED_AT,
        "event_type": "CANONICAL_GRAPH_INTEGRATION_REVIEW_PREPARED",
        "pending_review_item_count": 8,
        "canonical_node_admitted": False,
        "brittleness_baseline_created": False,
        "claim_graph_modified": False,
        "base_array_seed_modified": False,
        "fault_status_change_count": 0,
    }

    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    write_json(PACKAGE / "review-contract.json", review_contract)
    write_json(PACKAGE / "proposed-node.json", proposed_node)
    write_json(PACKAGE / "proposed-brittleness-baseline.json", baseline)
    write_json(PACKAGE / "overlay-import-plan.json", overlay_plan)
    write_jsonl(PACKAGE / "boundary-preservation-readback.jsonl", boundary_readback)
    write_json(PACKAGE / "fault-routing-readback.json", fault_readback)
    write_jsonl(PACKAGE / "graph-integration-proposals.jsonl", proposals)
    write_json(PACKAGE / "decision-record.schema.json", decision_schema())
    write_json(PACKAGE / "decision-record.template.json", decision)
    (PACKAGE / "review-checklist.md").write_text("\n".join(checklist_lines), encoding="utf-8")
    (PACKAGE / "review-brief.md").write_text(review_brief, encoding="utf-8")
    write_json(PACKAGE / "review-state.json", state)
    write_jsonl(PACKAGE / "resolution-events.jsonl", [event])

    content_names = [
        "README.md",
        "review-contract.json",
        "proposed-node.json",
        "proposed-brittleness-baseline.json",
        "overlay-import-plan.json",
        "boundary-preservation-readback.jsonl",
        "fault-routing-readback.json",
        "graph-integration-proposals.jsonl",
        "decision-record.schema.json",
        "decision-record.template.json",
        "review-checklist.md",
        "review-brief.md",
        "review-state.json",
        "resolution-events.jsonl",
    ]
    hashes = {name: sha256(PACKAGE / name) for name in content_names}
    manifest = {
        "package_id": PACKAGE_ID,
        "generated_at": CREATED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "scope": "Prepare eight pending human decisions for a future versioned COMPOBS-1 canonical graph admission without mutating v0.4 or applying any proposal.",
        "parent_hashes": PARENT_HASHES,
        "files": hashes,
        "counts": COUNTS,
        "authority": AUTHORITY,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "package_id": PACKAGE_ID,
        "locked_at": CREATED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "parent_hashes": PARENT_HASHES,
        "review_files_sha256": hashes,
        "review_item_ids": [f"COMPOBS-GRAPH-REV-{index:02d}" for index in range(1, 9)],
        "proposed_outcomes": OUTCOMES,
        "counts": COUNTS,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "review.lock.json", lock)


if __name__ == "__main__":
    build()

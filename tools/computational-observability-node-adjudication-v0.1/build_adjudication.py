#!/usr/bin/env python3
"""Build the locked computational-observability node adjudication package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
RECOVERY = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-reducibility-equivalence-internal-source-recovery-v0.1"
)
INTAKE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-holography-observer-conditioned-reality-intake-v0.1"
)
SEED = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-adjudication-v0.1"
)

DATE = "2026-08-26"
STATUS = "AUTHOR_ADJUDICATION_COMPLETE_EXTERNAL_APPRAISAL_NOT_STARTED"
NEXT_GATE = "EXECUTE_COMPOBS_1_EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL"
NODE_ID = "PROPOSED-COMPOBS-1"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "computational-reducibility-equivalence-internal-source-recovery-v0.1/manifest.json":
        "2e4a5594e9bfc9cc5684b0c6c9747b2bcf819ab584daf3cad867bc80921dc449",
    "projects/structural-observability-theory/research-monograph/"
    "computational-reducibility-equivalence-internal-source-recovery-v0.1/recovery.lock.json":
        "7294682df2bd3c1db3ce6d71517a0ab6206583c1450c4f558973c43f7dfbec6d",
    "projects/structural-observability-theory/research-monograph/"
    "computational-holography-observer-conditioned-reality-intake-v0.1/proposed-nodes.jsonl":
        "e901f69035c82aef823c5cc3537debf0e98acdf130a5acafd5610e46ff5d83ff",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/claim-graph-spine-data.json":
        "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
}

AUTHORITY_BOUNDARY = {
    "author_node_boundary_decision_recorded": True,
    "single_proposed_node_defined": True,
    "equivalence_vocabulary_adjudicated": True,
    "internal_terminology_decision_recorded": True,
    "external_review_plan_seeded": True,
    "parent_source_passages_modified": False,
    "proposed_node_inserted_into_v0_4": False,
    "external_full_text_appraisal_executed": False,
    "external_citation_identity_reverified": False,
    "typed_source_edge_created": False,
    "graph_edge_created": False,
    "edge_warrant_granted": False,
    "claim_warrant_changed": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "v0_4_score_changed": False,
    "fault_closed": False,
    "monograph_text_changed": False,
    "commit_created": False,
    "push_performed": False,
    "publication_authorized": False,
}

ANCHOR_DECISIONS = {
    "PASS-CE-REC-0.1-001": ("CORE_RELATIONAL_SCOPE", "Defines the relational unit of analysis and denies that Structural Observability defeats irreducibility."),
    "PASS-CE-REC-0.1-002": ("NEGATIVE_CLAIM_CEILING", "Separates proven irreducibility, class-relative hardness, and empirical shortcut non-discovery."),
    "PASS-CE-REC-0.1-005": ("OBSERVER_EQUIVALENCE_BOUNDARY", "Shows that observational equivalence does not automatically supply quotient closure."),
    "PASS-CE-REC-0.1-006": ("QUOTIENT_CLOSURE_BOUNDARY", "States the stronger congruence condition required for well-defined reduced dynamics."),
    "PASS-CE-REC-0.1-007": ("FULL_COST_ACCOUNTING", "Requires construction, lookup, inference, updating, memory, and verification costs to be counted."),
    "PASS-CE-REC-0.1-008": ("POSITIVE_POCKET_CRITERIA", "Defines a bounded validated reducibility pocket rather than a global system property."),
    "PASS-CE-REC-0.1-013": ("SIMILITUDE_COST_BOUNDARY", "Keeps Structural Similitude computational value conditional on end-to-end cost."),
    "PASS-CE-REC-0.1-014": ("CONSEQUENCE_CLASS_SCOPE", "Locates reducibility in task-relevant consequence classes and local pockets."),
    "PASS-CE-REC-0.1-016": ("FAILURE_MODE_SEPARATION", "Separates observation loss, representation mismatch, and tested shortcut failure."),
    "PASS-CE-REC-0.1-017": ("RELATIONAL_TRIAL_OBJECT", "Supplies the declared system-frame-query-budget trial structure."),
    "PASS-CE-REC-0.1-018": ("QUERY_AND_COST_IDENTITY", "Freezes the query identity and complete cost model needed for comparison."),
    "PASS-CE-REC-0.1-019": ("RESTRICTED_NEGATIVE_CONCLUSION", "Restricts negative conclusions to the tested relation and resource class."),
    "PASS-CE-REC-0.1-021": ("GROUPOID_TERMINOLOGY", "Provides the exact equivalence-groupoid distinguished-substructure language."),
    "PASS-CE-REC-0.1-024": ("FINITE_EQUIVALENCE_ALGORITHM", "Implements equivalence-property checks before deterministic quotient construction."),
    "PASS-CE-REC-0.1-037": ("REDUCER_VERIFIER_SKELETON", "Supplies a bounded candidate reducer and verifier pattern."),
    "PASS-CE-REC-0.1-039": ("IMPLEMENTATION_CONFORMANCE_BOUNDARY", "Preserves a mixed implementation result and separates stable partitions from semantic validation."),
}

VOCABULARY_DECISIONS = {
    "CE-TAX-01": {
        "canonical_term": "Principle of Computational Equivalence",
        "formal_kind": "EXTERNAL_BACKGROUND_THESIS",
        "decision": "RETAIN_AS_BACKGROUND_NOT_AS_INTERNAL_RELATION_PRIMITIVE",
        "graph_role": "EXTERNAL_CONTEXT_FOR_COMPOBS_1",
        "claim_ceiling": "The term requires exact primary-source appraisal before it can support the node; it is not computational irreducibility and is not a graph node in this slice.",
    },
    "CE-TAX-02": {
        "canonical_term": "baseline-cost-equivalent computation",
        "formal_kind": "RESOURCE_INDEXED_COST_COMPARISON",
        "decision": "RETAIN_AS_COST_RELATION",
        "graph_role": "INTERNAL_TERM_WITHIN_COMPOBS_1",
        "claim_ceiling": "Comparable cost does not imply identical states, outputs, algorithms, or observer access.",
    },
    "CE-TAX-03": {
        "canonical_term": "observer equivalence",
        "formal_kind": "FRAME_INDEXED_EQUIVALENCE_RELATION_WHEN_PROPERTIES_HOLD",
        "decision": "RETAIN_AS_OBSERVER_RELATION",
        "graph_role": "LINKS_COMPOBS_1_TO_OBS_2",
        "claim_ceiling": "Equal frame observations do not by themselves establish task adequacy, computational economy, or quotient closure.",
    },
    "CE-TAX-04": {
        "canonical_term": "query equivalence",
        "formal_kind": "TASK_LOSS_AND_TOLERANCE_INDEXED_RELATION",
        "decision": "RETAIN_AS_QUERY_RELATION",
        "graph_role": "CORE_TERM_WITHIN_COMPOBS_1",
        "claim_ceiling": "Agreement for one frozen query is weaker than state identity or complete predictive equivalence.",
    },
    "CE-TAX-05": {
        "canonical_term": "predictive equivalence",
        "formal_kind": "CONDITIONAL_FUTURE_DISTRIBUTION_EQUIVALENCE",
        "decision": "RETAIN_AS_PREDICTIVE_RELATION",
        "graph_role": "EXTERNAL_PRECEDENT_FOR_REDUCTION",
        "claim_ceiling": "This does not automatically establish exact quotient dynamics, intervention validity, or Structural Similitude.",
    },
    "CE-TAX-06": {
        "canonical_term": "quotient-compatible dynamical equivalence",
        "formal_kind": "DYNAMICAL_CONGRUENCE_RELATION",
        "decision": "RETAIN_AS_EXACT_CLOSURE_CONDITION",
        "graph_role": "LINKS_COMPOBS_1_TO_TRN_2_AND_ABS_1",
        "claim_ceiling": "Arbitrary partitions, pairwise tolerance relations, and one-horizon agreement do not satisfy this condition automatically.",
    },
    "CE-TAX-07": {
        "canonical_term": "Structural Similitude acceptance relation",
        "formal_kind": "BOUNDED_CONSEQUENCE_PRESERVATION_RELATION_NOT_ASSUMED_TO_BE_AN_EQUIVALENCE_RELATION",
        "decision": "RETAIN_WITH_TERMINOLOGY_NARROWING",
        "graph_role": "CANDIDATE_METHOD_LINK_FROM_SIM_1_TO_COMPOBS_1",
        "claim_ceiling": "Reflexivity, symmetry, and transitivity must not be inferred from thresholded consequence acceptance; equivalence language requires a separate proof or certificate.",
    },
    "CE-TAX-08": {
        "canonical_term": "exact reversible frame equivalence",
        "formal_kind": "EQUIVALENCE_GROUPOID_DISTINGUISHED_SUBSTRUCTURE",
        "decision": "RETAIN_AS_FORMAL_OFS_SUBSTRUCTURE",
        "graph_role": "LINKS_TO_TRN_1_TRN_2_AND_FND_1_CONTEXT",
        "claim_ceiling": "Applies only to exact reversible partial arrows on their declared domains, not approximate alignment, interventions, or query tolerance.",
    },
    "CE-TAX-09": {
        "canonical_term": "implementation partition conformance",
        "formal_kind": "SOFTWARE_CONFORMANCE_RESULT",
        "decision": "RETAIN_WITH_SCIENTIFIC_EQUIVALENCE_DENIED",
        "graph_role": "E1_IMPLEMENTATION_EVIDENCE_ONLY",
        "claim_ceiling": "Matching partitions or digests do not establish behavioral validity, scientific equivalence, superiority, or generalization.",
    },
}

ROUTE_DECISIONS = {
    "ABS-1": ("CANDIDATE_NEIGHBOR_FOR_EXTERNAL_REVIEW", "CONSTRAINS", "Compression can expose query-relative shortcuts, but representational compression does not imply cheaper causal evolution."),
    "ACT-2": ("CONTEXT_ONLY_NO_DIRECT_EDGE", None, "Active channel selection is adjacent but not required to define computational observability."),
    "FND-1": ("CONTEXT_ONLY_NO_DIRECT_EDGE", None, "The state-relation-transformation ontology is background rather than a direct node claim."),
    "INF-4": ("CANDIDATE_NEIGHBOR_FOR_EXTERNAL_REVIEW", "MAY_EXPOSE_REDUCIBILITY_POCKET", "Task-relevant invariants are candidate shortcuts only after a declared fidelity and cost test."),
    "OBS-2": ("CANDIDATE_NEIGHBOR_FOR_EXTERNAL_REVIEW", "DISTINGUISHES_FROM", "Observer equivalence describes access; computational observability adds query, algorithm, cost, and verification conditions."),
    "OBS-3": ("CANDIDATE_NEIGHBOR_FOR_EXTERNAL_REVIEW", "SPECIALIZES", "Computational observability is a resource-indexed specialization of relational Structural Observability."),
    "OBS-7": ("CANDIDATE_NEIGHBOR_FOR_EXTERNAL_REVIEW", "REFINES_CAUSE_TAXONOMY", "Computational limits are one cause of an information horizon and must remain distinct from observation loss."),
    "PROPOSED-COMPOBS-1": ("ADOPT_AS_SINGLE_NODE_PROPOSAL", None, "The recovered claims cohere around one relational, budget-indexed definition and claim ceiling."),
    "SIM-1": ("CANDIDATE_NEIGHBOR_FOR_EXTERNAL_REVIEW", "CANDIDATE_METHOD_FOR", "Structural Similitude may construct task-preserving reductions but is not synonymous with computational observability."),
    "SIM-4": ("CANDIDATE_NEIGHBOR_FOR_EXTERNAL_REVIEW", "INHERITS_EVIDENCE_BOUNDARY_FROM", "Similitude remains a retrieval and experimental-design prior until consequence and cost gates pass."),
    "TRN-1": ("CONTEXT_ONLY_NO_DIRECT_EDGE", None, "The transformation category houses exact frame equivalence but does not define the reducibility test."),
    "TRN-2": ("CANDIDATE_NEIGHBOR_FOR_EXTERNAL_REVIEW", "REQUIRES_PRESERVATION_CONTRACT_FROM", "Any reduction used as a shortcut must state what it preserves and where it abstains."),
}

CLAIM_BOUNDARIES = [
    {
        "boundary_id": "CB-COMPOBS-001",
        "formulation": "Computational observability is a declared relation among dynamics, frame, query, horizon, tolerance, evaluation domain, algorithm class, baseline, full cost model, and verifier.",
        "decision": "ACCEPT_AS_INTERNAL_NODE_DEFINITION",
        "reason": "This is the common bounded object across the manuscript and executable contract.",
        "passage_ids": ["PASS-CE-REC-0.1-001", "PASS-CE-REC-0.1-017", "PASS-CE-REC-0.1-018"],
    },
    {
        "boundary_id": "CB-COMPOBS-002",
        "formulation": "A system is globally computationally reducible or irreducible based on one experiment.",
        "decision": "REJECT_AS_OUTSIDE_NODE_BOUNDARY",
        "reason": "The admissible conclusion is relation- and algorithm-class-relative.",
        "passage_ids": ["PASS-CE-REC-0.1-002", "PASS-CE-REC-0.1-019"],
    },
    {
        "boundary_id": "CB-COMPOBS-003",
        "formulation": "Structural Observability defeats computational irreducibility.",
        "decision": "REJECT_AS_OUTSIDE_NODE_BOUNDARY",
        "reason": "The framework identifies tractable queries and pockets; it does not supply a universal shortcut.",
        "passage_ids": ["PASS-CE-REC-0.1-001"],
    },
    {
        "boundary_id": "CB-COMPOBS-004",
        "formulation": "Prediction failure proves irreducibility.",
        "decision": "REJECT_AS_OUTSIDE_NODE_BOUNDARY",
        "reason": "Observation loss, representation mismatch, model-class limits, and unfair cost accounting must first be excluded.",
        "passage_ids": ["PASS-CE-REC-0.1-002", "PASS-CE-REC-0.1-016"],
    },
    {
        "boundary_id": "CB-COMPOBS-005",
        "formulation": "Compact state representation implies a computational shortcut.",
        "decision": "REJECT_AS_OUTSIDE_NODE_BOUNDARY",
        "reason": "Description length and causal execution cost are different quantities.",
        "passage_ids": ["PASS-CE-REC-0.1-001", "PASS-CE-REC-0.1-007"],
    },
    {
        "boundary_id": "CB-COMPOBS-006",
        "formulation": "Observer equivalence automatically defines closed quotient dynamics.",
        "decision": "REJECT_AS_OUTSIDE_NODE_BOUNDARY",
        "reason": "A stronger dynamical congruence or lumpability condition is required.",
        "passage_ids": ["PASS-CE-REC-0.1-005", "PASS-CE-REC-0.1-006"],
    },
    {
        "boundary_id": "CB-COMPOBS-007",
        "formulation": "Thresholded Structural Similitude acceptance is automatically an equivalence relation.",
        "decision": "REJECT_AS_UNPROVEN_FORMAL_PROPERTY",
        "reason": "Reflexivity, symmetry, and especially transitivity require separate validation.",
        "passage_ids": ["PASS-CE-REC-0.1-034", "PASS-CE-REC-0.1-036"],
    },
    {
        "boundary_id": "CB-COMPOBS-008",
        "formulation": "Matching implementation partitions establishes behavioral or scientific equivalence.",
        "decision": "REJECT_AS_OUTSIDE_NODE_BOUNDARY",
        "reason": "It establishes bounded software conformance only; held-out consequence tests remain required.",
        "passage_ids": ["PASS-CE-REC-0.1-038", "PASS-CE-REC-0.1-039", "PASS-CE-REC-0.1-040"],
    },
    {
        "boundary_id": "CB-COMPOBS-009",
        "formulation": "The node establishes holographic physics, a fundamental rewrite ontology, or Structural Observability superiority over telemetry.",
        "decision": "REJECT_AS_OUTSIDE_NODE_BOUNDARY",
        "reason": "Those claims require distinct mechanisms, experiments, and evidence and are not licensed by this internal adjudication.",
        "passage_ids": ["PASS-CE-REC-0.1-001", "PASS-CE-REC-0.1-008"],
    },
]

CITATION_ROLES = {
    "CIT-CE-001": "COMPUTATIONAL_IRREDUCIBILITY_AND_PCE_PRIMARY_ANCHOR_WITH_LOCATOR_GAP",
    "CIT-CE-002": "COARSE_GRAINING_AND_REDUCIBILITY_PRECEDENT",
    "CIT-CE-003": "COARSE_GRAINING_AND_REDUCIBILITY_PRECEDENT",
    "CIT-CE-004": "PREDICTIVE_EQUIVALENCE_PRIMARY_PRECEDENT",
    "CIT-CE-005": "PREDICTIVE_RATE_DISTORTION_METHOD",
    "CIT-CE-006": "TASK_RELEVANT_COMPRESSION_METHOD",
    "CIT-CE-007": "COMPUTATIONALLY_USABLE_INFORMATION_METHOD",
    "CIT-CE-008": "DECODER_RELATIVE_INFORMATION_METHOD",
    "CIT-CE-009": "INVARIANT_SUBSPACE_FOUNDATION",
    "CIT-CE-010": "FINITE_INVARIANT_REPRESENTATION_METHOD",
    "CIT-CE-011": "LUMPABILITY_AND_QUOTIENT_CLOSURE_PRECEDENT",
    "CIT-CE-012": "COMPUTATIONAL_DEPTH_AND_COMPLEXITY_CONTEXT",
    "CIT-CE-013": "CLASSICAL_SIMILITUDE_FOUNDATION",
    "CIT-CE-014": "SCALING_AND_SIMILARITY_FOUNDATION",
    "CIT-CE-015": "ENGINEERING_STRUCTURAL_SIMILITUDE_METHOD",
    "CIT-CE-016": "HIERARCHY_AND_NEAR_DECOMPOSABILITY_CONTEXT",
    "CIT-CE-017": "GROUPOID_FORMALISM_PRIMARY_ANCHOR",
    "CIT-CE-018": "GLUING_FORMALISM_REFERENCE",
    "CIT-CE-019": "CELLULAR_SHEAF_FORMALISM_REFERENCE",
    "CIT-CE-020": "SENSOR_INTEGRATION_SHEAF_REFERENCE",
}

EXTERNAL_REVIEW_ROLES = [
    ("EXT-ROLE-COMPOBS-01", "PRIMARY_DEFINITIONAL_ANCHOR", "Locate exact primary treatments of computational irreducibility and the Principle of Computational Equivalence; resolve the Wolfram locator gap."),
    ("EXT-ROLE-COMPOBS-02", "QUERY_AND_RESOURCE_RELATIVITY", "Appraise work on usable information, decoder-relative information, bounded computation, and resource-bounded prediction."),
    ("EXT-ROLE-COMPOBS-03", "PREDICTIVE_EQUIVALENCE", "Appraise computational mechanics and predictive rate-distortion as precedents and limits for future-distribution equivalence."),
    ("EXT-ROLE-COMPOBS-04", "QUOTIENT_CLOSURE", "Appraise lumpability, bisimulation, congruence, and exact reduced dynamics, including counterexamples to naive partitions."),
    ("EXT-ROLE-COMPOBS-05", "STRUCTURAL_SIMILITUDE", "Appraise exact and approximate similitude, consequence preservation, scaling limits, and failures of transitivity."),
    ("EXT-ROLE-COMPOBS-06", "EMPIRICAL_SHORTCUT_METHODOLOGY", "Find methods for fair baseline, amortized construction cost, verification cost, held-out testing, and negative-result language."),
    ("EXT-ROLE-COMPOBS-07", "RIVAL_AND_NULL", "Seek counter-sources showing when apparent reducibility comes from leakage, lookup, restricted domains, or representation choice."),
    ("EXT-ROLE-COMPOBS-08", "FORMAL_TERMINOLOGY", "Verify groupoid, category, quotient, and algebra terminology; use subalgebra only if its carrier and operations are explicitly defined and closed."),
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected object: {path}")
    return value


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"expected object line: {path}")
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
    for generated_lock in ("manifest.json", "adjudication.lock.json"):
        (PACKAGE / generated_lock).unlink(missing_ok=True)

    recovery_state = read_json(RECOVERY / "recovery-state.json")
    passages = read_jsonl(RECOVERY / "exact-passages.jsonl")
    passage_by_id = {row["passage_id"]: row for row in passages}
    taxonomy = read_jsonl(RECOVERY / "equivalence-taxonomy.jsonl")
    routes = read_jsonl(RECOVERY / "candidate-node-routes.jsonl")
    citations = read_jsonl(RECOVERY / "inherited-citations.jsonl")
    intake_nodes = read_jsonl(INTAKE / "proposed-nodes.jsonl")
    graph = read_json(SEED / "claim-graph-spine-data.json")
    graph_nodes = {row["node_id"]: row for row in graph["nodes"]}

    if recovery_state.get("status") != "INTERNAL_SOURCE_RECOVERY_COMPLETE_EXTERNAL_APPRAISAL_NOT_STARTED":
        raise RuntimeError("recovery package is not at the expected gate")
    if set(ANCHOR_DECISIONS) - set(passage_by_id):
        raise RuntimeError("anchor decision references an unknown passage")
    if set(VOCABULARY_DECISIONS) != {row["equivalence_id"] for row in taxonomy}:
        raise RuntimeError("vocabulary decision set does not match recovered taxonomy")
    if set(ROUTE_DECISIONS) != {row["node_id"] for row in routes}:
        raise RuntimeError("route decision set does not match recovered routes")
    if set(CITATION_ROLES) != {row["citation_id"] for row in citations}:
        raise RuntimeError("citation role set does not match inherited citations")
    if any(row["node_id"] == NODE_ID for row in graph["nodes"]):
        raise RuntimeError("proposed node already exists in the frozen v0.4 graph")
    intake_node = next(row for row in intake_nodes if row["node_id"] == NODE_ID)

    anchors = []
    for passage_id, (role, reason) in ANCHOR_DECISIONS.items():
        parent = passage_by_id[passage_id]
        anchors.append({
            "anchor_id": f"ANCHOR-COMPOBS-{len(anchors) + 1:03d}",
            "node_id": NODE_ID,
            "passage_id": passage_id,
            "source_id": parent["source_id"],
            "source_path": parent["source_path"],
            "source_sha256": parent["source_sha256"],
            "line_start": parent["line_start"],
            "line_end": parent["line_end"],
            "passage_text_sha256": parent["text_sha256"],
            "anchor_role": role,
            "selection_reason": reason,
            "selection_status": "SELECTED_AS_INTERNAL_DECISION_BASIS_NOT_EXTERNAL_SUPPORT",
            "warrant_status": "NO_WARRANT",
            "score_effect": "NONE",
        })

    vocabulary = []
    for parent in taxonomy:
        decision = VOCABULARY_DECISIONS[parent["equivalence_id"]]
        vocabulary.append({
            "equivalence_id": parent["equivalence_id"],
            "parent_label": parent["label"],
            "parent_definition": parent["definition"],
            **decision,
            "passage_ids": parent["passage_ids"],
            "do_not_conflate_with": parent["do_not_conflate_with"],
            "adjudication_status": "AUTHOR_ADJUDICATED_INTERNAL_VOCABULARY_NO_EXTERNAL_WARRANT",
            "warrant_status": "NO_WARRANT",
            "score_effect": "NONE",
        })

    route_by_id = {row["node_id"]: row for row in routes}
    route_decisions = []
    for node_id in sorted(ROUTE_DECISIONS):
        disposition, suggested_relation, rationale = ROUTE_DECISIONS[node_id]
        if node_id == NODE_ID:
            node_title = "Computational Observability Is Relational and Budget-Indexed"
            parent_node_status = "PROPOSED_NOT_IN_V0.4_GRAPH"
        else:
            node_title = graph_nodes[node_id]["title"]
            parent_node_status = "EXISTING_V0.4_NODE_UNCHANGED"
        route_decisions.append({
            "route_decision_id": f"ROUTE-DEC-COMPOBS-{len(route_decisions) + 1:03d}",
            "node_id": node_id,
            "node_title": node_title,
            "parent_node_status": parent_node_status,
            "disposition": disposition,
            "suggested_future_relation": suggested_relation,
            "rationale": rationale,
            "passage_ids": route_by_id[node_id]["passage_ids"],
            "edge_status": "NO_GRAPH_EDGE_CREATED_OR_PROPOSED_IN_THIS_PACKAGE",
            "external_appraisal_status": "NOT_STARTED",
            "warrant_status": "NO_WARRANT",
            "score_effect": "NONE",
        })

    citation_routing = []
    for parent in citations:
        citation_routing.append({
            "citation_id": parent["citation_id"],
            "citation_key": parent["citation_key"],
            "citation": parent["citation"],
            "candidate_review_role": CITATION_ROLES[parent["citation_id"]],
            "source_id": parent["source_id"],
            "passage_ids": parent["passage_ids"],
            "routing_decision": "CARRY_FORWARD_AS_UNAPPRAISED_READING_LIST_CANDIDATE",
            "identity_verification_status": "NOT_REVERIFIED_IN_THIS_SLICE",
            "external_full_text_appraisal_status": "NOT_APPRAISED",
            "selection_status": "NOT_SELECTED_AS_SUPPORT",
            "warrant_status": "NO_WARRANT",
            "score_effect": "NONE",
        })

    external_review_plan = [
        {
            "review_role_id": role_id,
            "role": role,
            "question": question,
            "minimum_primary_anchor_target": 1,
            "minimum_method_or_formal_target": 1,
            "minimum_rival_or_null_target": 1 if role in {"EMPIRICAL_SHORTCUT_METHODOLOGY", "RIVAL_AND_NULL", "STRUCTURAL_SIMILITUDE"} else 0,
            "search_status": "NOT_STARTED",
            "full_text_appraisal_status": "NOT_STARTED",
            "warrant_status": "NO_WARRANT",
        }
        for role_id, role, question in EXTERNAL_REVIEW_ROLES
    ]

    claim_boundary_rows = [
        {
            **row,
            "adjudication_status": "AUTHOR_ADJUDICATED_INTERNAL_BOUNDARY_NO_EXTERNAL_WARRANT",
            "warrant_status": "NO_WARRANT",
            "score_effect": "NONE",
        }
        for row in CLAIM_BOUNDARIES
    ]

    node = {
        "node_id": NODE_ID,
        "title": "Computational Observability Is Relational and Budget-Indexed",
        "prior_title": intake_node["title"],
        "decision": "ADOPT_AS_ONE_PROPOSED_NODE_PENDING_EXTERNAL_APPRAISAL",
        "proposal_status": "AUTHOR_ADJUDICATED_PROPOSAL_NOT_IN_V0.4_GRAPH",
        "claim_type": "D/M/Boundary",
        "family": "COMPOBS",
        "evidence_stage": "E0_FORMAL_SYNTHESIS_E1_BOUNDED_CONTRACT_AND_FINITE_SOFTWARE_CONFORMANCE",
        "exact_claim": "For a declared dynamical system, observer frame, query, horizon, loss and tolerance, evaluation domain, admissible algorithm class, baseline, full resource-accounting model, and verifier, computational observability asks whether the query can be recovered or predicted from that frame at the required fidelity and within the declared budget. A failed search licenses only a bounded no-observed-shortcut conclusion for that frozen relation; it does not establish global computational irreducibility.",
        "formal_signature": {
            "system_dynamics": "F",
            "observer_projection": "pi",
            "query": "q",
            "horizon": "h",
            "loss_and_tolerance": "L, epsilon",
            "evaluation_domain_or_distribution": "D",
            "admissible_algorithm_class": "A",
            "baseline": "B",
            "resource_profile_and_cost_model": "K, C",
            "verification_procedure": "V",
        },
        "positive_candidate_rule": "A reducibility pocket is a positive candidate only when the frozen fidelity, coverage, control, full-cost, and verification gates pass on the declared evaluation domain.",
        "negative_rule": "Use no_observed_shortcut for the tested frame, query, horizon, algorithm class, domain, tolerance, and resource profile; do not infer absolute irreducibility.",
        "nearest_existing_nodes": ["OBS-3", "OBS-7", "OBS-2", "ABS-1", "SIM-1", "SIM-4", "TRN-2", "INF-4"],
        "context_only_nodes": ["ACT-2", "FND-1", "TRN-1"],
        "equivalence_vocabulary_ids": [f"CE-TAX-{index:02d}" for index in range(1, 10)],
        "anchor_passage_ids": list(ANCHOR_DECISIONS),
        "not_claimed": [
            "global computational reducibility or irreducibility",
            "a universal shortcut around computational irreducibility",
            "Structural Observability superiority over telemetry",
            "Structural Similitude as a universal equivalence relation",
            "holographic physics or a fundamental rewrite ontology",
            "scientific validity from implementation partition agreement",
            "external validity, operational authority, or publication readiness",
        ],
        "required_external_evidence": [row[1] for row in EXTERNAL_REVIEW_ROLES],
        "warrant_status": "NO_WARRANT",
        "score_effect": "NONE",
    }

    terminology = {
        "subject": "computational-equivalence subalgebra terminology",
        "decision": "DO_NOT_ADOPT_AS_CURRENT_CANONICAL_TERM",
        "preferred_term": "equivalence groupoid as a distinguished substructure",
        "scope": "Use the preferred term only for exact reversible partial frame arrows on their declared domains. Keep query equivalence, predictive equivalence, Structural Similitude acceptance, and implementation conformance separately typed.",
        "reopen_condition": "Subalgebra may be reconsidered only after specifying its carrier, operations, closure laws, identities, and relation to the existing category and equivalence groupoid.",
        "passage_ids": ["PASS-CE-REC-0.1-021", "PASS-CE-REC-0.1-023"],
        "resolution_status": "INTERNAL_TERMINOLOGY_DECISION_COMPLETE_EXTERNAL_FORMAL_APPRAISAL_PENDING",
        "warrant_status": "NO_WARRANT",
    }

    unresolved = [
        {
            "unresolved_id": "UNRES-COMPOBS-001",
            "subject": "Exact Principle of Computational Equivalence primary locator",
            "status": "UNRESOLVED_EXTERNAL_SOURCE_LOCATOR",
            "required_next_action": "Verify the exact primary work and locator; do not substitute the inherited NKS irreducibility pages without direct confirmation.",
            "warrant_status": "NO_WARRANT",
            "score_effect": "NONE",
        },
        {
            "unresolved_id": "UNRES-COMPOBS-002",
            "subject": "External support and rival appraisal for the proposed node",
            "status": "EXTERNAL_FULL_TEXT_APPRAISAL_NOT_STARTED",
            "required_next_action": "Run the eight-role bounded search, read the primary sources, and appraise exact claim fit, limitations, rivals, and nulls.",
            "warrant_status": "NO_WARRANT",
            "score_effect": "NONE",
        },
        {
            "unresolved_id": "UNRES-COMPOBS-003",
            "subject": "Graph integration and evidence effects",
            "status": "BLOCKED_PENDING_EXTERNAL_APPRAISAL_AND_SEPARATE_HUMAN_REVIEW",
            "required_next_action": "Only after appraisal, build typed edge proposals and a separate human review package before any graph, warrant, score, brittleness, or fault change.",
            "warrant_status": "NO_WARRANT",
            "score_effect": "NONE",
        },
    ]

    parent_bindings = [{"path": path, "sha256": digest} for path, digest in PARENT_HASHES.items()]
    decision_record = {
        "artifact": "computational-observability-node-boundary-decision-v0.1",
        "decision_date": DATE,
        "decision_authority": "USER_PROCEED_AFTER_EXPLICIT_SINGLE_NODE_RECOMMENDATION",
        "decision": "ONE_COMPUTATIONAL_OBSERVABILITY_NODE_WITH_NINE_TYPED_EQUIVALENCE_DISTINCTIONS",
        "node_id": NODE_ID,
        "node_count": 1,
        "equivalence_vocabulary_count": 9,
        "direct_neighbor_candidate_count": 8,
        "context_only_route_count": 3,
        "terminology_decision": terminology["decision"],
        "graph_mutation_status": "NOT_EXECUTED",
        "authority_boundary": AUTHORITY_BOUNDARY,
        "next_gate": NEXT_GATE,
    }
    contract = {
        "artifact": "computational-observability-node-adjudication-contract-v0.1",
        "version": "v0.1",
        "created_at": DATE,
        "status": STATUS,
        "scope": "Materialize the accepted single-node boundary and nine-part typed equivalence vocabulary from the hash-bound internal recovery without external appraisal or graph mutation.",
        "parent_bindings": parent_bindings,
        "rules": [
            "One proposed computational-observability node; no proliferation into nine graph nodes.",
            "Keep PCE, cost equivalence, observer, query, predictive, quotient, similitude, groupoid, and implementation meanings distinct.",
            "Do not call thresholded Structural Similitude an equivalence relation unless its relation properties are separately established.",
            "Do not promote implementation partition conformance to behavioral or scientific equivalence.",
            "Treat internal passages and inherited citations as decision inputs and reading candidates, not external support.",
            "Do not mutate the v0.4 graph, typed edges, warrants, scores, brittleness, faults, monograph, or publication state.",
        ],
        "authority_boundary": AUTHORITY_BOUNDARY,
        "next_gate": NEXT_GATE,
    }
    counts = {
        "proposed_nodes": 1,
        "equivalence_vocabulary_entries": len(vocabulary),
        "selected_internal_anchors": len(anchors),
        "claim_boundaries": len(claim_boundary_rows),
        "node_route_decisions": len(route_decisions),
        "direct_neighbor_candidates": sum(row["disposition"] == "CANDIDATE_NEIGHBOR_FOR_EXTERNAL_REVIEW" for row in route_decisions),
        "context_only_routes": sum(row["disposition"] == "CONTEXT_ONLY_NO_DIRECT_EDGE" for row in route_decisions),
        "inherited_citations_routed": len(citation_routing),
        "external_review_roles": len(external_review_plan),
        "unresolved_items": len(unresolved),
        "external_full_text_appraisals": 0,
        "graph_edges_created": 0,
        "warrants": 0,
        "score_changes": 0,
        "fault_closures": 0,
    }
    state = {
        "artifact": "computational-observability-node-adjudication-state-v0.1",
        "status": STATUS,
        "counts": counts,
        "node_boundary_status": "ONE_PROPOSED_NODE_AUTHOR_ADJUDICATED_NOT_IN_GRAPH",
        "taxonomy_status": "NINE_TYPED_DISTINCTIONS_AUTHOR_ADJUDICATED",
        "subalgebra_term_status": "NOT_ADOPTED_EQUIVALENCE_GROUPOID_SUBSTRUCTURE_PREFERRED",
        "wolfram_locator_status": "UNRESOLVED",
        "authority_boundary": AUTHORITY_BOUNDARY,
        "next_gate": NEXT_GATE,
    }

    report = """# Computational Observability Node Adjudication v0.1

## Decision

The author-approved boundary is one proposed node: **Computational Observability Is Relational and Budget-Indexed**. The nine recovered meanings of equivalence remain typed vocabulary and do not become nine graph nodes.

The node asks a bounded question: for a declared system, frame, query, horizon, tolerance, evaluation domain, algorithm class, baseline, complete cost model, and verifier, is there a faithful shortcut within budget? A failed search supports only `no_observed_shortcut` for that frozen relation—not global irreducibility.

## Formal corrections

- Structural Similitude is called an acceptance relation unless reflexivity, symmetry, and transitivity are separately established.
- Matching implementation partitions is software conformance, not behavioral or scientific equivalence.
- The phrase `computational-equivalence subalgebra` is not adopted. The current exact OFS term is `equivalence groupoid as a distinguished substructure`.
- The Principle of Computational Equivalence remains an external background thesis with an unresolved exact primary locator.

## Boundary

This package does not insert the node into v0.4, create graph or source edges, grant warrants, change scores or brittleness, close faults, edit monograph prose, or begin external full-text appraisal.

The next gate is `EXECUTE_COMPOBS_1_EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL`.
"""
    readme = """# Computational Observability Node Adjudication v0.1

This locked package materializes the accepted one-node boundary for computational observability and the nine-part typed equivalence vocabulary recovered from the internal corpus.

## Result

- one author-adjudicated proposed node, still outside the v0.4 graph;
- nine separately typed equivalence meanings;
- sixteen exact internal decision anchors;
- nine explicit claim-boundary decisions;
- twelve route decisions: eight candidate neighbors, three context-only routes, and the proposed node itself;
- twenty inherited citations routed only as unappraised reading-list candidates; and
- eight external-review roles for the next slice.

No external source has been appraised or selected as support. No edge, warrant, score, brittleness, fault, monograph, commit, push, or publication state changed.

See `adjudication-report.md` for the plain-language decision and `proposed-node.json` for the exact node boundary.
"""

    write_json(PACKAGE / "adjudication-contract.json", contract)
    write_json(PACKAGE / "adjudication-state.json", state)
    write_json(PACKAGE / "decision-record.json", decision_record)
    write_json(PACKAGE / "proposed-node.json", node)
    write_json(PACKAGE / "terminology-decision.json", terminology)
    write_jsonl(PACKAGE / "exact-anchor-selection.jsonl", anchors)
    write_jsonl(PACKAGE / "equivalence-vocabulary-decisions.jsonl", vocabulary)
    write_jsonl(PACKAGE / "claim-boundaries.jsonl", claim_boundary_rows)
    write_jsonl(PACKAGE / "node-boundary-routes.jsonl", route_decisions)
    write_jsonl(PACKAGE / "citation-routing.jsonl", citation_routing)
    write_jsonl(PACKAGE / "external-review-plan.jsonl", external_review_plan)
    write_jsonl(PACKAGE / "unresolved-items.jsonl", unresolved)
    (PACKAGE / "adjudication-report.md").write_text(report, encoding="utf-8")
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    expected_files = sorted(
        path.name
        for path in PACKAGE.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "adjudication.lock.json"}
    )
    manifest_files = [{"file": name, "sha256": sha256(PACKAGE / name)} for name in expected_files]
    manifest = {
        "artifact": "computational-observability-node-adjudication-manifest-v0.1",
        "generated_at": DATE,
        "status": STATUS,
        "parent_bindings": parent_bindings,
        "files": manifest_files,
        "counts": counts,
        "authority_boundary": AUTHORITY_BOUNDARY,
        "next_gate": NEXT_GATE,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "artifact": "computational-observability-node-adjudication-lock-v0.1",
        "locked_date": DATE,
        "status": STATUS,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "artifact_hashes": {row["file"]: row["sha256"] for row in manifest_files},
        "parent_bindings": parent_bindings,
        "counts": counts,
        "authority_boundary": AUTHORITY_BOUNDARY,
        "next_gate": NEXT_GATE,
    }
    write_json(PACKAGE / "adjudication.lock.json", lock)
    print(PACKAGE)


if __name__ == "__main__":
    build()

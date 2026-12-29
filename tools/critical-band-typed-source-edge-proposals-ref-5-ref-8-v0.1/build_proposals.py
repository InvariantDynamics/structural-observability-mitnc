#!/usr/bin/env python3
"""Build locked REF-5 / REF-8 typed source-edge proposals for human review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
APPRAISAL = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-external-appraisal-ref-5-ref-8-v0.1"
)
ADJUDICATION = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-ref-5-ref-8-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-proposals-ref-5-ref-8-v0.1"
)

PACKAGE_ID = "critical-band-typed-source-edge-proposals-ref-5-ref-8-v0.1"
STATUS = "TYPED_SOURCE_EDGE_PROPOSALS_COMPLETE_HUMAN_REVIEW_NOT_STARTED"
NEXT_GATE = "HUMAN_REF_5_REF_8_TYPED_SOURCE_EDGE_REVIEW_DECISION"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/manifest.json":
        "e8e10055be999147295e5909c807cbd4c676784807eb45349f5af8e90edfd297",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/appraisal.lock.json":
        "023143b3095548cf379369f383c971144cdf1c89bbbf793b1666761494788629",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/claim-boundaries-readback.jsonl":
        "f77fa8b684419031eda7161e9cf1d5fcff25043cc4447d013187bd217b10ebba",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/discovered-source-registry.jsonl":
        "93f191fd79fe71567d55936e6520cf3c17e3fc7333ed60b7ec12b669a7088cd7",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/full-text-source-appraisals.jsonl":
        "3a1a0714d7863c521a0d09e4f48fa815773b627b84d30870c12fa2100cc43a37",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/source-excerpts.jsonl":
        "e761d71075d50e229d4a1134b8356ccaaf1a9e2bfaf596fce924768f9020e70c",
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-ref-5-ref-8-v0.1/selected-internal-anchors.jsonl":
        "81a27533bdeccf174f96e29224eb057551c238fc99cd7086d6823b6a66689cc8",
}

EDGE_CLASSES = {
    "BOUNDED_CONCEPTUAL_PRECEDENT": {
        "meaning": "The source directly supports only the named conceptual distinction, not the complete internal node.",
        "positive_support": True,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDED_ARCHITECTURE_PRECEDENT": {
        "meaning": "The source directly supports only the named architectural mechanism under its own system assumptions.",
        "positive_support": True,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDED_METHOD_SUPPORT": {
        "meaning": "The source directly supports only the named method subrelation and its declared assumptions.",
        "positive_support": True,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDARY_OR_LIMITATION": {
        "meaning": "The source establishes a limit, rival, conditionality, or transfer requirement and is not positive support.",
        "positive_support": False,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "GOVERNANCE_BOUNDARY": {
        "meaning": "The source illustrates a scoped governance or authority boundary and is not scientific efficacy support.",
        "positive_support": False,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "DEFERRED_NO_EDGE": {
        "meaning": "The appraised source stays in the reading list but no claim-source edge is proposed in this gate.",
        "positive_support": False,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
}

AUTHORITY = {
    "literature_search_executed_by_parent": True,
    "full_text_appraisal_executed_by_parent": True,
    "edge_proposals_built": True,
    "human_edge_review_completed": False,
    "typed_source_edges_created": False,
    "external_source_selected_as_support": False,
    "edge_warrants_created": False,
    "node_warrants_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "claim_graph_seed_modified": False,
    "monograph_edited": False,
    "commit_created": False,
    "pushed": False,
}

CLAIM_FRAGMENTS = [
    {
        "claim_fragment_id": "REF5-FRAGMENT-01",
        "node_id": "REF-5",
        "text": "A desired reference command can be distinct from the command modified to remain admissible under declared state and control constraints.",
        "internal_anchor_ids": ["ANCHOR-SUP-REF-5-02", "ANCHOR-MAP-REF-5-04"],
        "full_node_claim": False,
        "excluded_scope": "Does not establish the four-class reference taxonomy or separate target from observation and forecast in every domain.",
    },
    {
        "claim_fragment_id": "REF5-FRAGMENT-02",
        "node_id": "REF-5",
        "text": "A reference is not feasible, safe, or admissible merely because it is desired.",
        "internal_anchor_ids": ["ANCHOR-SUP-REF-5-02", "ANCHOR-MAP-REF-5-04"],
        "full_node_claim": False,
        "excluded_scope": "Does not derive a specific target or prove that any particular modified command is safe.",
    },
    {
        "claim_fragment_id": "REF5-FRAGMENT-03",
        "node_id": "REF-5",
        "text": "For a declared dynamical system and constraint set, admissibility can be represented as a region of states whose future outputs remain within those constraints.",
        "internal_anchor_ids": ["ANCHOR-SUP-REF-5-02"],
        "full_node_claim": False,
        "excluded_scope": "Does not provide a domain-independent construction of Omega* or prove that regions are always preferable to points.",
    },
    {
        "claim_fragment_id": "REF5-FRAGMENT-04",
        "node_id": "REF-5",
        "text": "A viability-derived safe region is conditional on declared dynamics, constraints, and uncertainty bounds; model-bound failure can invalidate the safety claim.",
        "internal_anchor_ids": ["ANCHOR-SUP-REF-5-02", "ANCHOR-MAP-REF-5-04"],
        "full_node_claim": False,
        "excluded_scope": "Does not certify a REF-5 target region for any operational domain.",
    },
    {
        "claim_fragment_id": "REF8-FRAGMENT-01",
        "node_id": "REF-8",
        "text": "Candidate finite-horizon control sequences can be ranked from the current state by an objective subject to declared dynamics and state, control, and terminal constraints.",
        "internal_anchor_ids": ["ANCHOR-SUP-REF-8-02"],
        "full_node_claim": False,
        "excluded_scope": "Does not establish REF-8 counterfactual semantics, calibration, or causal validity.",
    },
    {
        "claim_fragment_id": "REF8-FRAGMENT-02",
        "node_id": "REF-8",
        "text": "A receding-horizon method may execute only the first action of an optimized sequence and then re-evaluate from the next observed state.",
        "internal_anchor_ids": ["ANCHOR-SUP-REF-8-02", "ANCHOR-MAP-REF-8-07"],
        "full_node_claim": False,
        "excluded_scope": "Does not authorize the action, guarantee safety, or prove that iterative optimization is implemented in REF-8.",
    },
    {
        "claim_fragment_id": "REF8-FRAGMENT-03",
        "node_id": "REF-8",
        "text": "Uncertainty and risk can enter constrained trajectory ranking through probabilistic models and chance constraints with an explicitly declared violation tolerance.",
        "internal_anchor_ids": ["ANCHOR-SUP-REF-8-02"],
        "full_node_claim": False,
        "excluded_scope": "Does not make the uncertainty model adequate or the ranked action safe or authorized.",
    },
    {
        "claim_fragment_id": "REF8-FRAGMENT-04",
        "node_id": "REF-8",
        "text": "A learned model used for performance ranking need not be the model used for robustness and constraint checks; their warrants can remain separate.",
        "internal_anchor_ids": ["ANCHOR-SUP-REF-8-02", "ANCHOR-MAP-REF-8-07"],
        "full_node_claim": False,
        "excluded_scope": "Does not prove that a two-model architecture is sufficient, calibrated, or implemented in REF-8.",
    },
    {
        "claim_fragment_id": "REF8-FRAGMENT-05",
        "node_id": "REF-8",
        "text": "Model-and-simulation output does not itself grant action authority; intended-use criteria, credibility assessment, and an authorized decision process remain separate.",
        "internal_anchor_ids": ["ANCHOR-SUP-REF-8-02", "ANCHOR-MAP-REF-8-06", "ANCHOR-MAP-REF-8-07", "ANCHOR-MAP-REF-8-08"],
        "full_node_claim": False,
        "excluded_scope": "NASA governance is a scoped example, not a universal legal rule or scientific validation of REF-8.",
    },
]

EDGE_PROPOSALS = [
    {
        "proposal_id": "REF58-EDGE-PROP-0001",
        "review_item_id": "REF58-TEDGE-REV-01",
        "claim_fragment_id": "REF5-FRAGMENT-01",
        "node_id": "REF-5",
        "external_source_id": "EXT-REF5-GARONE-2017",
        "source_excerpt_id": "EXCERPT-REF5-GARONE-01",
        "source_locator": "PDF p.3, Introduction",
        "proposed_relation_type": "BOUNDED_CONCEPTUAL_PRECEDENT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Garone et al. directly distinguish desired r(t) from constraint-modified v(t), supporting only the desired-versus-admissible command distinction.",
        "limitation": "The paper does not define oracle, empirical, counterfactual, and desired reference classes or distinguish target from observation and forecast generally.",
        "prohibited_inferences": ["REF-5 is scientifically validated.", "A desired target is feasible, safe, empirically realized, or authorized."],
        "rejection_conditions": ["Reject if the relation is interpreted as support for the complete REF-5 taxonomy.", "Reject if desired and modified command are treated as identical objects."],
    },
    {
        "proposal_id": "REF58-EDGE-PROP-0002",
        "review_item_id": "REF58-TEDGE-REV-02",
        "claim_fragment_id": "REF5-FRAGMENT-02",
        "node_id": "REF-5",
        "external_source_id": "EXT-REF5-GARONE-2017",
        "source_excerpt_id": "EXCERPT-REF5-GARONE-01",
        "source_locator": "PDF pp.3-4, Introduction and Figure 1 discussion",
        "proposed_relation_type": "BOUNDARY_OR_LIMITATION",
        "polarity": "NON_POSITIVE_BOUNDARY",
        "scope_statement": "The need to modify a desired command to avoid predicted constraint violation bounds any inference that desire implies admissibility.",
        "limitation": "This is a control-domain limitation precedent, not a general proof about every normative target.",
        "prohibited_inferences": ["Reference modification proves safety under model error.", "A governor grants action authority."],
        "rejection_conditions": ["Reject if counted as positive support for the full REF-5 claim.", "Reject if model, state estimate, and constraint assumptions are omitted."],
    },
    {
        "proposal_id": "REF58-EDGE-PROP-0003",
        "review_item_id": "REF58-TEDGE-REV-03",
        "claim_fragment_id": "REF5-FRAGMENT-03",
        "node_id": "REF-5",
        "external_source_id": "EXT-REF5-GILBERT-TAN-1991",
        "source_excerpt_id": "EXCERPT-REF5-GILBERT-01",
        "source_locator": "PDF pp.1-2, printed pp.1008-1009, equations 1.7-1.8",
        "proposed_relation_type": "BOUNDED_METHOD_SUPPORT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Gilbert and Tan provide a constructive linear-systems precedent for representing admissibility as a maximal set of initial states satisfying future output constraints.",
        "limitation": "The result is tied to declared linear dynamics and constraint structure and is not a universal Omega* derivation.",
        "prohibited_inferences": ["The REF-5 region has been computed.", "Output admissibility implies utility optimality, empirical realization, or authority."],
        "rejection_conditions": ["Reject if generalized beyond the paper's system and constraint assumptions.", "Reject if the source is used to prove the entire typed-reference taxonomy."],
    },
    {
        "proposal_id": "REF58-EDGE-PROP-0004",
        "review_item_id": "REF58-TEDGE-REV-04",
        "claim_fragment_id": "REF5-FRAGMENT-04",
        "node_id": "REF-5",
        "external_source_id": "EXT-REF5-FISAC-2019",
        "source_excerpt_id": "EXCERPT-REF5-FISAC-01",
        "source_locator": "PDF pp.5-6, Section III and model-bound caveats",
        "proposed_relation_type": "BOUNDED_METHOD_SUPPORT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Fisac et al. provide a viability-theoretic method precedent in which a safe set is a discriminating kernel conditional on a bounded disturbance model.",
        "limitation": "The safety result fails if the disturbance bound does not contain actual model error and remains conditional on the stated dynamics and constraints.",
        "prohibited_inferences": ["The source certifies a REF-5 operational target.", "A computed safe set is unconditionally safe."],
        "rejection_conditions": ["Reject if the model-bound condition is removed.", "Reject if domain transfer is asserted without a declared system model and constraints."],
    },
    {
        "proposal_id": "REF58-EDGE-PROP-0005",
        "review_item_id": "REF58-TEDGE-REV-05",
        "claim_fragment_id": "REF8-FRAGMENT-01",
        "node_id": "REF-8",
        "external_source_id": "EXT-REF8-MAYNE-2000",
        "source_excerpt_id": "EXCERPT-REF8-MAYNE-01",
        "source_locator": "PDF pp.1-2, Sections 1.1-1.2 and equations 1.5-1.9",
        "proposed_relation_type": "BOUNDED_ARCHITECTURE_PRECEDENT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Mayne et al. provide a constrained finite-horizon sequence-ranking architecture with an objective, current-state initialization, and state, control, and terminal constraints.",
        "limitation": "MPC sequences are not REF-8 typed counterfactual trajectories and the source does not establish target semantics, model calibration, jurisdiction, or action authority.",
        "prohibited_inferences": ["REF-8 is implemented or validated.", "An MPC optimum is causally correct, safe, or authorized."],
        "rejection_conditions": ["Reject if baseline/counterfactual semantics are attributed to the source.", "Reject if declared dynamics, objective, or constraints are omitted."],
    },
    {
        "proposal_id": "REF58-EDGE-PROP-0006",
        "review_item_id": "REF58-TEDGE-REV-06",
        "claim_fragment_id": "REF8-FRAGMENT-02",
        "node_id": "REF-8",
        "external_source_id": "EXT-REF8-MAYNE-2000",
        "source_excerpt_id": "EXCERPT-REF8-MAYNE-01",
        "source_locator": "PDF pp.1-2, Sections 1.1-1.2",
        "proposed_relation_type": "BOUNDED_METHOD_SUPPORT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "The receding-horizon apply-first-and-replan loop is a bounded method precedent for iterative navigation from updated state evidence.",
        "limitation": "The paper describes control execution, while REF-8 remains simulation-only and lacks implementation evidence.",
        "prohibited_inferences": ["The proposal authorizes executing a REF-8 action.", "Replanning removes model mismatch or uncertainty."],
        "rejection_conditions": ["Reject if the simulation-only boundary is removed.", "Reject if iterative recomputation is treated as a safety guarantee."],
    },
    {
        "proposal_id": "REF58-EDGE-PROP-0007",
        "review_item_id": "REF58-TEDGE-REV-07",
        "claim_fragment_id": "REF8-FRAGMENT-03",
        "node_id": "REF-8",
        "external_source_id": "EXT-REF8-MESBAH-2016",
        "source_excerpt_id": "EXCERPT-REF8-MESBAH-01",
        "source_locator": "PDF pp.2-3, printed pp.30-31",
        "proposed_relation_type": "BOUNDED_METHOD_SUPPORT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Mesbah provides a bounded method precedent for incorporating probabilistic uncertainty and declared chance constraints into repeated constrained optimization.",
        "limitation": "Chance constraints can permit a specified violation probability and depend on adequate uncertainty characterization.",
        "prohibited_inferences": ["A chance-constrained result is a safety certificate.", "The source supplies jurisdiction or action authority."],
        "rejection_conditions": ["Reject if risk tolerance is left implicit.", "Reject if uncertainty-model adequacy is assumed rather than assessed."],
    },
    {
        "proposal_id": "REF58-EDGE-PROP-0008",
        "review_item_id": "REF58-TEDGE-REV-08",
        "claim_fragment_id": "REF8-FRAGMENT-04",
        "node_id": "REF-8",
        "external_source_id": "EXT-REF8-ASWANI-2013",
        "source_excerpt_id": "EXCERPT-REF8-ASWANI-01",
        "source_locator": "PDF p.1, Abstract and Introduction; PDF p.10 invariant-set discussion",
        "proposed_relation_type": "BOUNDED_METHOD_SUPPORT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Aswani et al. provide a bounded two-model precedent: a learned model ranks performance while a separate bounded approximate model carries robustness checks.",
        "limitation": "Guarantees remain conditional on uncertainty bounds, invariant-set construction, excitation, and the paper's system assumptions.",
        "prohibited_inferences": ["A learned counterfactual model carries safety warrant by itself.", "The two-model pattern proves REF-8 calibration or causal validity."],
        "rejection_conditions": ["Reject if performance and safety-model warrants are collapsed.", "Reject if the uncertainty-bound assumptions are omitted."],
    },
    {
        "proposal_id": "REF58-EDGE-PROP-0009",
        "review_item_id": "REF58-TEDGE-REV-09",
        "claim_fragment_id": "REF8-FRAGMENT-05",
        "node_id": "REF-8",
        "external_source_id": "EXT-REF8-NASA-STD-7009B",
        "source_excerpt_id": "EXCERPT-REF8-NASA-01",
        "source_locator": "PDF p.8, Scope and Purpose; PDF p.21, M&S 43",
        "proposed_relation_type": "GOVERNANCE_BOUNDARY",
        "polarity": "NON_POSITIVE_BOUNDARY",
        "scope_statement": "NASA-STD-7009B illustrates that model-and-simulation use is conditioned on intended-use acceptance criteria, credibility assessment, and delegated technical-authority approval.",
        "limitation": "This is a NASA governance example, not a universal authority rule and not scientific support for REF-8 performance, safety, or effectiveness.",
        "prohibited_inferences": ["NASA-STD-7009B applies universally outside its scope.", "Simulation credibility grants jurisdiction or action authority."],
        "rejection_conditions": ["Reject if counted as scientific efficacy support.", "Reject if NASA's scoped governance context is erased."],
    },
]

DEFERRED_ROUTES = [
    {
        "deferred_id": "REF58-NOEDGE-0001",
        "review_item_id": "REF58-TEDGE-REV-10",
        "node_id": "REF-8",
        "external_source_id": "EXT-REF8-KOLLER-2019",
        "proposed_relation_type": "DEFERRED_NO_EDGE",
        "polarity": "NONE",
        "reason": "Safe-return and recursive-feasibility material is useful supplemental reading, but the parent appraisal did not route it as core REF-8 role support.",
        "future_activation_condition": "Define a narrower recursive-feasibility or safe-return claim fragment and complete an explicit transfer argument to REF-8.",
    },
    {
        "deferred_id": "REF58-NOEDGE-0002",
        "review_item_id": "REF58-TEDGE-REV-11",
        "node_id": "REF-8",
        "external_source_id": "EXT-UNRES-7834871CAF4F",
        "intake_id": "INTAKE-EXTEDGE-01572",
        "proposed_relation_type": "DEFERRED_NO_EDGE",
        "polarity": "NONE",
        "reason": "Geomstats supplies geometric computation primitives but not target-relative constrained trajectory ranking or an action-authority boundary.",
        "future_activation_condition": "Define a narrower geometric-computation claim and identify the exact operation being transferred.",
    },
    {
        "deferred_id": "REF58-NOEDGE-0003",
        "review_item_id": "REF58-TEDGE-REV-12",
        "node_id": "REF-8",
        "external_source_id": "EXT-DOI-10-48550-ARXIV-2605-05115",
        "intake_id": "INTAKE-EXTEDGE-01573",
        "proposed_relation_type": "DEFERRED_NO_EDGE",
        "polarity": "NONE",
        "reason": "Manifold Steering concerns neural activation interventions and natural-behavior geometry, not the complete REF-8 constrained cost-to-go architecture.",
        "future_activation_condition": "Define an adjacent neural-steering claim and preserve the distinction between representation geometry and target-relative decision geometry.",
    },
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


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

    sources = {row["source_id"]: row for row in read_jsonl(APPRAISAL / "discovered-source-registry.jsonl")}
    appraisals = {row["source_id"]: row for row in read_jsonl(APPRAISAL / "full-text-source-appraisals.jsonl")}
    excerpts = {row["excerpt_id"]: row for row in read_jsonl(APPRAISAL / "source-excerpts.jsonl")}
    inherited = read_jsonl(APPRAISAL / "inherited-candidate-appraisals.jsonl")
    anchors = {row["anchor_id"]: row for row in read_jsonl(ADJUDICATION / "selected-internal-anchors.jsonl")}

    if {row["claim_fragment_id"] for row in CLAIM_FRAGMENTS} != {row["claim_fragment_id"] for row in EDGE_PROPOSALS}:
        raise RuntimeError("every claim fragment must have exactly one proposal")
    for proposal in EDGE_PROPOSALS:
        if proposal["external_source_id"] not in sources or proposal["external_source_id"] not in appraisals:
            raise RuntimeError(f"proposal source is not appraised: {proposal['proposal_id']}")
        if proposal["source_excerpt_id"] not in excerpts:
            raise RuntimeError(f"proposal excerpt is missing: {proposal['proposal_id']}")
    for fragment in CLAIM_FRAGMENTS:
        for anchor_id in fragment["internal_anchor_ids"]:
            if anchor_id not in anchors:
                raise RuntimeError(f"claim fragment anchor is missing: {anchor_id}")

    proposal_rows = []
    for proposal in EDGE_PROPOSALS:
        fragment = next(row for row in CLAIM_FRAGMENTS if row["claim_fragment_id"] == proposal["claim_fragment_id"])
        edge_class = EDGE_CLASSES[proposal["proposed_relation_type"]]
        proposal_rows.append({
            **proposal,
            "internal_anchor_ids": fragment["internal_anchor_ids"],
            "claim_fragment_text": fragment["text"],
            "positive_support": edge_class["positive_support"],
            "full_node_claim_supported": False,
            "proposal_disposition": "ELIGIBLE_FOR_INDEPENDENT_HUMAN_REVIEW",
            "decision_status": "PENDING_HUMAN_REVIEW",
            "typed_edge_created": False,
            "edge_warrant_created": False,
            "node_warrant_changed": False,
        })

    deferred_rows = [{
        **row,
        "positive_support": False,
        "full_node_claim_supported": False,
        "proposal_disposition": "PRESERVE_NO_EDGE_PENDING_HUMAN_REVIEW",
        "decision_status": "PENDING_HUMAN_REVIEW",
        "typed_edge_created": False,
        "edge_warrant_created": False,
        "node_warrant_changed": False,
    } for row in DEFERRED_ROUTES]

    excluded = [row for row in inherited if row["decision"].startswith("EXCLUDE")]
    source_readback = []
    for source_id in sorted(sources):
        source_readback.append({
            "source_id": source_id,
            "node_ids": sources[source_id]["node_ids"],
            "title": sources[source_id]["title"],
            "full_text_sha256": sources[source_id]["full_text_sha256"],
            "parent_appraisal_decision": appraisals[source_id]["decision"],
            "parent_appraisal_limitation": appraisals[source_id]["limitation"],
            "active_proposal_ids": [row["proposal_id"] for row in proposal_rows if row["external_source_id"] == source_id],
            "deferred_route_ids": [row["deferred_id"] for row in deferred_rows if row["external_source_id"] == source_id],
            "support_status": "NO_TYPED_EDGE_NO_WARRANT",
        })

    review_items = []
    for row in proposal_rows:
        review_items.append({
            "review_item_id": row["review_item_id"],
            "item_type": "ACTIVE_EDGE_PROPOSAL",
            "proposal_id": row["proposal_id"],
            "node_id": row["node_id"],
            "source_id": row["external_source_id"],
            "claim_fragment_id": row["claim_fragment_id"],
            "proposed_outcome": row["proposed_relation_type"],
            "permitted_dispositions": ["ACCEPT_PROPOSED", "REVISE", "REJECT"],
            "review_status": "PENDING",
            "reviewer_disposition": "PENDING",
            "reviewer_notes": "",
        })
    for row in deferred_rows:
        review_items.append({
            "review_item_id": row["review_item_id"],
            "item_type": "DEFERRED_NO_EDGE",
            "deferred_id": row["deferred_id"],
            "node_id": row["node_id"],
            "source_id": row["external_source_id"],
            "proposed_outcome": "DEFERRED_NO_EDGE",
            "permitted_dispositions": ["ACCEPT_PROPOSED", "REVISE", "REJECT"],
            "review_status": "PENDING",
            "reviewer_disposition": "PENDING",
            "reviewer_notes": "",
        })
    review_items.sort(key=lambda row: row["review_item_id"])

    fault_readback = read_jsonl(ADJUDICATION / "fault-routing-readback.jsonl")
    for row in fault_readback:
        row["proposal_gate_effect"] = "No status or disposition change; edge proposals await independent human review."
        row["status_change_authorized"] = False
        row["fault_closed"] = False

    counts = {
        "selected_nodes": 2,
        "claim_fragments": 9,
        "active_edge_proposals": 9,
        "positive_bounded_proposals": 7,
        "non_positive_boundary_proposals": 2,
        "deferred_no_edge_routes": 3,
        "review_items": 12,
        "pending_review_items": 12,
        "excluded_inherited_candidates": 6,
        "source_appraisal_readbacks": 8,
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrant_changes": 0,
        "brittleness_recalculations": 0,
        "fault_status_changes": 0,
        "fault_closures": 0,
    }
    contract = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "scope": "Build nine narrow REF-5 / REF-8 claim-source edge proposals and three explicit no-edge routes for independent human review.",
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "edge_classes": EDGE_CLASSES,
        "decision_rules": [
            "Review every item independently.",
            "ACCEPT_PROPOSED accepts only the exact claim fragment, relationship class, polarity, limitation, prohibited inferences, and rejection conditions recorded for that item.",
            "For a DEFERRED_NO_EDGE item, ACCEPT_PROPOSED preserves no edge.",
            "REVISE must name a change to the claim fragment, source binding, relation class, polarity, locator, limitation, prohibited inference, or rejection condition.",
            "REJECT creates no edge and requires a rationale.",
            "Completing review opens a separate integration gate and does not itself create a typed edge or warrant.",
            "No proposal supports a full node claim or changes node warrant, brittleness, or fault status.",
        ],
        "authority": AUTHORITY,
    }
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "overall_disposition": "PENDING_HUMAN_REVIEW",
        "terminology_status": "PRA_EXPANSION_UNRESOLVED_DO_NOT_INVENT",
        "authority": AUTHORITY,
    }
    decision_template = {
        "package_id": PACKAGE_ID,
        "review_package_manifest_sha256": "BIND_AFTER_REVIEW_PACKAGE_FREEZE",
        "review_status": "NOT_REVIEWED",
        "items": [{
            "review_item_id": row["review_item_id"],
            "disposition": "PENDING",
            "notes": "",
            "change_requests": [],
        } for row in review_items],
        "overall_disposition": "PENDING",
        "authority": {
            "human_edge_review_completed": False,
            "typed_source_edges_created": False,
            "edge_warrants_created": False,
            "node_warrants_changed": False,
            "brittleness_recalculated": False,
            "faults_closed": False,
        },
    }

    checklist_lines = [
        "# REF-5 / REF-8 Typed Source-Edge Review Checklist",
        "",
        "For each item, record `ACCEPT_PROPOSED`, `REVISE`, or `REJECT`. Acceptance is limited to the exact scope and limitations in the machine-readable review item and creates no edge.",
        "",
    ]
    proposals_by_review = {row["review_item_id"]: row for row in proposal_rows}
    deferred_by_review = {row["review_item_id"]: row for row in deferred_rows}
    for item in review_items:
        if item["item_type"] == "ACTIVE_EDGE_PROPOSAL":
            proposal = proposals_by_review[item["review_item_id"]]
            label = f"{proposal['proposal_id']} — {proposal['node_id']} / {proposal['claim_fragment_id']} / {proposal['proposed_relation_type']} / {proposal['external_source_id']}"
        else:
            deferred = deferred_by_review[item["review_item_id"]]
            label = f"{deferred['deferred_id']} — {deferred['node_id']} / DEFERRED_NO_EDGE / {deferred['external_source_id']}"
        checklist_lines.extend([
            f"## {item['review_item_id']}",
            "",
            label,
            "",
            "- Disposition: `PENDING`",
            "- Notes:",
            "",
        ])
    checklist_lines.extend([
        "## Overall decision",
        "",
        "- Overall disposition: `PENDING`",
        "- Review completion does not create typed edges or warrants.",
        "",
    ])

    readme = f"""# Critical-Band Typed Source-Edge Proposals: REF-5 and REF-8 v0.1

This locked package turns the completed literature appraisals into independently reviewable relationship proposals. It does not integrate any relationship into the Epistemic Array.

## Result

- Nine active proposals bind nine narrow internal claim fragments to seven full-text external sources.
- Seven proposals are bounded positive precedents; two are non-positive limitation or governance boundaries.
- Three supplemental sources remain explicit `DEFERRED_NO_EDGE` routes.
- All twelve review items remain `PENDING`.

## Authority boundary

No typed edge, edge warrant, node-warrant change, brittleness recalculation, fault change, claim-graph mutation, monograph edit, commit, or push occurred. `PRA` remains unresolved and unexpanded.

The next gate is `{NEXT_GATE}`.
"""
    report = """# REF-5 / REF-8 Typed Source-Edge Proposal Report

## Proposed structure

REF-5 receives four narrow proposals: desired-versus-admissible command distinction, desire-does-not-imply-feasibility boundary, admissible-set derivation, and viability under model uncertainty.

REF-8 receives five narrow proposals: constrained finite-horizon ranking, apply-first-and-replan procedure, probabilistic risk constraints, separation of performance and safety models, and a non-scientific simulation-governance boundary.

## Deferred sources

Koller et al., Geomstats, and Manifold Steering remain useful reading but receive no active edge proposal in this gate. Activating any of them requires a narrower claim and an explicit transfer argument.

## Review rule

An accepted human review would approve only the proposed relationship description. A later, separately authorized integration artifact would still be required to create typed edges, followed by a separate edge-warrant review.
"""

    write_json(PACKAGE / "edge-proposal-contract.json", contract)
    write_json(PACKAGE / "edge-proposal-state.json", state)
    write_jsonl(PACKAGE / "claim-fragments.jsonl", CLAIM_FRAGMENTS)
    write_jsonl(PACKAGE / "typed-source-edge-proposals.jsonl", proposal_rows)
    write_jsonl(PACKAGE / "deferred-no-edge-routes.jsonl", deferred_rows)
    write_jsonl(PACKAGE / "source-appraisal-readback.jsonl", source_readback)
    write_jsonl(PACKAGE / "excluded-candidate-readback.jsonl", excluded)
    write_jsonl(PACKAGE / "fault-routing-readback.jsonl", fault_readback)
    write_jsonl(PACKAGE / "review-items.jsonl", review_items)
    write_json(PACKAGE / "decision-record.template.json", decision_template)
    (PACKAGE / "review-checklist.md").write_text("\n".join(checklist_lines), encoding="utf-8")
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    (PACKAGE / "proposal-report.md").write_text(report, encoding="utf-8")

    content_names = [
        "README.md",
        "claim-fragments.jsonl",
        "decision-record.template.json",
        "deferred-no-edge-routes.jsonl",
        "edge-proposal-contract.json",
        "edge-proposal-state.json",
        "excluded-candidate-readback.jsonl",
        "fault-routing-readback.jsonl",
        "proposal-report.md",
        "review-checklist.md",
        "review-items.jsonl",
        "source-appraisal-readback.jsonl",
        "typed-source-edge-proposals.jsonl",
    ]
    manifest = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "files": {name: sha256(PACKAGE / name) for name in content_names},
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
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "edge-proposals.lock.json", lock)


if __name__ == "__main__":
    build()

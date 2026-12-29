#!/usr/bin/env python3
"""Build locked computational-observability source-edge proposals for review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
APPRAISAL = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-external-appraisal-v0.1"
)
ADJUDICATION = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-adjudication-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-proposals-v0.1"
)

PACKAGE_ID = "computational-observability-typed-source-edge-proposals-v0.1"
STATUS = "TYPED_SOURCE_EDGE_PROPOSALS_COMPLETE_HUMAN_REVIEW_NOT_STARTED"
NEXT_GATE = "HUMAN_COMPOBS_1_TYPED_SOURCE_EDGE_REVIEW_DECISION"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/manifest.json":
        "d57809a532d07224d98ec8e2231ec09d99623bca844f42d1fda7a982d4fc86cf",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/appraisal.lock.json":
        "a60fcaec2bbffbaaf310ec00b18dec0b4576497c8df02516cd126ab8823e232e",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/claim-boundaries-readback.jsonl":
        "ea5c22f4d1f41d65fb76d7d54d3592edc2bd8b581010b59fb2690dee60084338",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/source-registry.jsonl":
        "00fe5699139667b4371debe9d29d629561c16732bb02c5d8d6ed9fc48d54b5c2",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/full-text-source-appraisals.jsonl":
        "874c936b524c25dbc58a53be366deced59150204975decdaf3f050bbb25beb40",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/source-excerpts.jsonl":
        "2044b08619b0ceb58ad715750461c08a288422641933627f1c0bd43c053d24fb",
    "projects/structural-observability-theory/research-monograph/computational-observability-node-adjudication-v0.1/exact-anchor-selection.jsonl":
        "b53424018d8ed531e6e39b53eaacbdf8b7caee4d3cb22de000860a31dfaaa991",
    "projects/structural-observability-theory/research-monograph/computational-observability-node-adjudication-v0.1/equivalence-vocabulary-decisions.jsonl":
        "054bc2d009820e0f4a489d4ac5d7fb44f58ea458ef9daba74ccdcbfe12134ca2",
    "projects/structural-observability-theory/research-monograph/computational-observability-node-adjudication-v0.1/proposed-node.json":
        "bd3e710131b656830b39663f99384135fccc629392258680c0bc5c1f261df66c",
}

EDGE_CLASSES = {
    "BOUNDED_FORMAL_PRECEDENT": {
        "meaning": "The source supports only the named formal relation under its own assumptions.",
        "positive_support": True,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDED_METHOD_SUPPORT": {
        "meaning": "The source supports only the named method or validation obligation.",
        "positive_support": True,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDED_ENGINEERING_PRECEDENT": {
        "meaning": "The source supports only the named engineering relation in its declared domain.",
        "positive_support": True,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDARY_OR_LIMITATION": {
        "meaning": "The source limits an inference or identifies a required distinction; it is not positive node support.",
        "positive_support": False,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "RIVAL_OR_NULL_BOUNDARY": {
        "meaning": "The source supplies a rival, counterexample, or domain-dependence boundary; it is not positive node support.",
        "positive_support": False,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "BACKGROUND_CONTEXT_BOUNDARY": {
        "meaning": "The source supplies background context without establishing the proposed node.",
        "positive_support": False,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "DEFERRED_NO_EDGE": {
        "meaning": "The appraised source remains in the reading list but receives no proposed claim edge in this gate.",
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
    "claim_graph_modified": False,
    "scores_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "commit_created": False,
    "pushed": False,
}


def proposal(
    index: int,
    boundary_id: str,
    source_id: str,
    excerpt_id: str,
    relation: str,
    text: str,
    anchors: list[str],
    scope: str,
    limitation: str,
    prohibited: list[str],
    rejection: list[str],
    excluded_scope: str,
    vocabulary_ids: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "proposal_id": f"COMPOBS-EDGE-PROP-{index:04d}",
        "review_item_id": f"COMPOBS-TEDGE-REV-{index:02d}",
        "claim_fragment_id": f"COMPOBS-FRAGMENT-{index:02d}",
        "boundary_id": boundary_id,
        "vocabulary_ids": vocabulary_ids or [],
        "node_id": "PROPOSED-COMPOBS-1",
        "external_source_id": source_id,
        "source_excerpt_id": excerpt_id,
        "proposed_relation_type": relation,
        "text": text,
        "internal_anchor_ids": anchors,
        "scope_statement": scope,
        "limitation": limitation,
        "prohibited_inferences": prohibited,
        "rejection_conditions": rejection,
        "excluded_scope": excluded_scope,
    }


PROPOSALS = [
    proposal(
        1,
        "CB-COMPOBS-001",
        "EXT-COMPOBS-XU-ETAL-2020",
        "EXCERPT-COMPOBS-04",
        "BOUNDED_FORMAL_PRECEDENT",
        "Information usable by a bounded predictor is relative to a declared predictive family; this is a formal precedent for the algorithm-class term in computational observability.",
        ["ANCHOR-COMPOBS-010", "ANCHOR-COMPOBS-011"],
        "Xu et al. make usable information relative to the predictors an agent is allowed to use.",
        "V-information is directional, task-relative, and predictive-family-relative; it does not specify the complete computational-observability tuple or establish ontic reducibility.",
        ["The full COMPOBS-1 node is externally warranted.", "Predictor-relative usability is a system-intrinsic property."],
        ["Reject if the predictive family is omitted.", "Reject if the relation is generalized from usable information to global reducibility."],
        "Does not establish horizon, baseline, verifier, full cost accounting, or a reducibility pocket.",
        ["CE-TAX-04"],
    ),
    proposal(
        2,
        "CB-COMPOBS-001",
        "EXT-COMPOBS-SHALIZI-CRUTCHFIELD-2001",
        "EXCERPT-COMPOBS-03",
        "BOUNDED_FORMAL_PRECEDENT",
        "Predictive equivalence can be defined by equality of conditional future distributions for histories in a declared stochastic process.",
        ["ANCHOR-COMPOBS-001", "ANCHOR-COMPOBS-008"],
        "Shalizi and Crutchfield define causal states through equal conditional distributions over futures and prove predictive optimality properties.",
        "The result assumes a stationary stochastic-process setting and does not impose a computational budget, algorithm class, or empirical cost comparison.",
        ["Predictive equivalence implies quotient closure.", "Predictive sufficiency proves a computational shortcut."],
        ["Reject if equality is weakened to an unspecified similarity.", "Reject if stationary-process assumptions and the absence of a cost claim are removed."],
        "Does not establish intervention validity, Structural Similitude, or the complete COMPOBS-1 node.",
        ["CE-TAX-05"],
    ),
    proposal(
        3,
        "CB-COMPOBS-002",
        "EXT-COMPOBS-WOLPERT-MACREADY-1997",
        "EXCERPT-COMPOBS-12",
        "RIVAL_OR_NULL_BOUNDARY",
        "Algorithm advantage is conditional on a problem domain or distribution; one bounded result cannot establish global computational reducibility or irreducibility.",
        ["ANCHOR-COMPOBS-002", "ANCHOR-COMPOBS-012"],
        "The no-free-lunch result supplies a rigorous domain-dependence counterweight to global promotion from one experimental comparison.",
        "The theorem uses finite search spaces, oracle-based performance, and averaging over broad problem classes; it does not deny domain-specific advantage.",
        ["All algorithms perform equally on a structured application domain.", "A failed shortcut search proves absolute irreducibility."],
        ["Reject if the theorem's averaging model is omitted.", "Reject if used as positive support for COMPOBS-1."],
        "Does not determine whether any declared COMPOBS-1 trial has a shortcut.",
        ["CE-TAX-02"],
    ),
    proposal(
        4,
        "CB-COMPOBS-003",
        "EXT-COMPOBS-WOLFRAM-2002",
        "EXCERPT-COMPOBS-01",
        "BACKGROUND_CONTEXT_BOUNDARY",
        "Computational irreducibility supplies the no-general-shortcut background against which bounded reducibility pockets must be stated; it does not prove COMPOBS-1 or a universal escape from irreducibility.",
        ["ANCHOR-COMPOBS-001"],
        "Wolfram states the computational-irreducibility background and the Principle of Computational Equivalence on the resolved official pages.",
        "These are broad proposed principles, not a theorem under the node's frozen algorithm class, cost model, evaluation domain, and verifier.",
        ["Structural Observability defeats computational irreducibility.", "The Principle of Computational Equivalence is identical to COMPOBS-1."],
        ["Reject if treated as proof of the node.", "Reject if the background principle is converted into a universal shortcut claim."],
        "Context only; no positive support for a reducibility pocket or node warrant.",
        ["CE-TAX-01"],
    ),
    proposal(
        5,
        "CB-COMPOBS-003",
        "EXT-COMPOBS-BRUNTON-ETAL-2016",
        "EXCERPT-COMPOBS-15",
        "RIVAL_OR_NULL_BOUNDARY",
        "Useful observable representations do not imply that a finite, globally closed representation containing the state exists for a broad nonlinear system class.",
        ["ANCHOR-COMPOBS-001", "ANCHOR-COMPOBS-006"],
        "Brunton et al. provide an explicit limitation on global finite Koopman-invariant subspaces containing the state.",
        "The counterexample concerns a specific exact Koopman representation criterion; it does not rule out local, approximate, task-specific, or other reduced models.",
        ["No finite approximation can ever be useful.", "Koopman counterexamples prove absolute computational irreducibility."],
        ["Reject if exact global closure is conflated with approximate local prediction.", "Reject if counted as positive support for COMPOBS-1."],
        "Does not evaluate Structural Observability or any frozen reducibility trial.",
    ),
    proposal(
        6,
        "CB-COMPOBS-004",
        "EXT-COMPOBS-DUBOIS-ETAL-2020",
        "EXCERPT-COMPOBS-05",
        "BOUNDARY_OR_LIMITATION",
        "Recoverability can depend on the declared decoder family, so prediction failure under one representation or model class does not by itself establish computational irreducibility.",
        ["ANCHOR-COMPOBS-009", "ANCHOR-COMPOBS-011"],
        "Dubois et al. make sufficiency and minimality relative to a selected decoder family and supervised task.",
        "The guarantees belong to the paper's supervised-learning game and assumptions; decoder mismatch is only one alternative explanation for failure.",
        ["Every prediction failure is caused by decoder mismatch.", "Decoder-relative sufficiency establishes causal or dynamical closure."],
        ["Reject if decoder and task identity are omitted.", "Reject if used to infer that irreducibility is impossible."],
        "Does not exclude observation loss, optimization failure, distribution shift, or genuine hardness.",
        ["CE-TAX-04"],
    ),
    proposal(
        7,
        "CB-COMPOBS-005",
        "EXT-COMPOBS-BENNETT-1988",
        "EXCERPT-COMPOBS-07",
        "BOUNDARY_OR_LIMITATION",
        "Concise description and the computation time required to generate or recover an object are distinct quantities; compact representation alone does not establish a predictive shortcut.",
        ["ANCHOR-COMPOBS-001", "ANCHOR-COMPOBS-005"],
        "Bennett's logical-depth framework explicitly separates short descriptions from execution time.",
        "Logical depth is machine-relative and defined for finite objects; it is not the operational COMPOBS-1 cost model or a direct predictive benchmark.",
        ["Logical depth proves a particular system is irreducible.", "Compression ratio is equivalent to end-to-end computational savings."],
        ["Reject if description length and runtime are collapsed.", "Reject if logical depth is presented as the node's empirical verifier."],
        "Does not determine the cost of any observer-frame construction, inference, update, storage, or verification path.",
        ["CE-TAX-02"],
    ),
    proposal(
        8,
        "CB-COMPOBS-006",
        "EXT-COMPOBS-ISRAELI-GOLDENFELD-2006",
        "EXCERPT-COMPOBS-02",
        "BOUNDED_METHOD_SUPPORT",
        "A projected state has well-defined exact reduced dynamics only when projection and update satisfy the required consistency or commutation condition.",
        ["ANCHOR-COMPOBS-003", "ANCHOR-COMPOBS-004", "ANCHOR-COMPOBS-014"],
        "Israeli and Goldenfeld explicitly impose a commuting projection and reduced update; failure makes the projected update multivalued.",
        "The exact construction is local, finite, and centered on one-dimensional cellular automata.",
        ["Every observer partition has closed dynamics.", "Exact closure in cellular automata proves general computational reducibility."],
        ["Reject if the commutation condition is omitted.", "Reject if the cellular-automaton result is generalized without a transfer argument."],
        "Does not establish approximate closure, intervention validity, or a shortcut for arbitrary dynamics.",
        ["CE-TAX-06"],
    ),
    proposal(
        9,
        "CB-COMPOBS-006",
        "EXT-COMPOBS-KEMENY-SNELL-1960",
        "EXCERPT-COMPOBS-06",
        "BOUNDED_FORMAL_PRECEDENT",
        "For finite Markov chains, a partition supports well-defined reduced Markov dynamics only when the lumpability condition holds.",
        ["ANCHOR-COMPOBS-003", "ANCHOR-COMPOBS-004", "ANCHOR-COMPOBS-014"],
        "Kemeny and Snell give necessary and sufficient exact lumpability conditions for a partitioned finite Markov chain.",
        "The result is specific to finite Markov chains and exact lumpability.",
        ["Observer equivalence automatically implies lumpability.", "Markov lumpability proves general causal closure."],
        ["Reject if finite-chain assumptions are erased.", "Reject if arbitrary observational equivalence is treated as sufficient."],
        "Does not establish closure for deterministic, continuous, non-Markovian, or approximate systems without new work.",
        ["CE-TAX-06"],
    ),
    proposal(
        10,
        "CB-COMPOBS-007",
        "EXT-COMPOBS-SIMITSES-1998",
        "EXCERPT-COMPOBS-08",
        "BOUNDED_ENGINEERING_PRECEDENT",
        "Structural similitude is conditional on preserving declared relevant parameters and governing equations; partial similarity is weaker than complete similarity.",
        ["ANCHOR-COMPOBS-007", "ANCHOR-COMPOBS-015"],
        "Simitses supplies an engineering precedent for complete and partial structural similitude under explicit model relations.",
        "The report concerns scaled structural models and explicitly does not eliminate prototype testing.",
        ["Structural Similitude is universal behavioral identity.", "Size reduction alone establishes similitude."],
        ["Reject if relevant parameters and governing equations are omitted.", "Reject if partial similarity is promoted to complete or scientific equivalence."],
        "Does not prove that the internal thresholded acceptance relation is reflexive, symmetric, or transitive.",
        ["CE-TAX-07"],
    ),
    proposal(
        11,
        "CB-COMPOBS-007",
        "EXT-COMPOBS-GIRARD-PAPPAS-2011",
        "EXCERPT-COMPOBS-13",
        "BOUNDARY_OR_LIMITATION",
        "Approximate behavioral comparison is indexed by an observation metric, transition-matching conditions, and a declared precision; that formalism does not license treating any thresholded acceptance rule as an equivalence relation.",
        ["ANCHOR-COMPOBS-015"],
        "Girard and Pappas define approximate bisimulation through metric observation error, matched transitions, and precision.",
        "The source does not directly analyze the internal Structural Similitude rule or prove its transitivity or failure of transitivity.",
        ["Approximate bisimulation and Structural Similitude are identical.", "Any fixed threshold automatically defines an equivalence relation."],
        ["Reject if metric and transition-matching obligations are omitted.", "Reject if a transitivity conclusion is attributed directly to the source."],
        "Does not establish formal properties of the internal acceptance relation without a separate proof.",
        ["CE-TAX-07"],
    ),
    proposal(
        12,
        "CB-COMPOBS-007",
        "EXT-COMPOBS-WEINSTEIN-1996",
        "EXCERPT-COMPOBS-09",
        "BOUNDED_FORMAL_PRECEDENT",
        "Exact reversible frame equivalence may use groupoid terminology only when the carrier has identities, composition, and inverses on the declared domains.",
        ["ANCHOR-COMPOBS-013"],
        "Weinstein defines a groupoid as a category in which every morphism has an inverse and relates groupoids to generalized equivalence.",
        "Arbitrary observer mappings, reductions, learned alignments, and approximate relations need not be invertible groupoid morphisms.",
        ["All observer transformations form a groupoid.", "Groupoid terminology proves computational reducibility."],
        ["Reject if identity, composition, or inverse structure is absent.", "Reject if applied to irreversible or approximate arrows without qualification."],
        "Supports terminology only, not a node warrant or a computational shortcut.",
        ["CE-TAX-08"],
    ),
    proposal(
        13,
        "CB-COMPOBS-008",
        "EXT-COMPOBS-DWORK-ETAL-2015",
        "EXCERPT-COMPOBS-14",
        "BOUNDED_METHOD_SUPPORT",
        "Adaptive reuse of validation data can overfit the holdout, so implementation agreement or repeatedly inspected validation results require controlled held-out confirmation before scientific generalization.",
        ["ANCHOR-COMPOBS-016"],
        "Dwork et al. supply a formal empirical-validity precedent for why adaptive holdout reuse can manufacture apparent performance.",
        "The result concerns statistical generalization under stated sampling and algorithmic assumptions, not dynamical closure or reducibility.",
        ["A fresh holdout automatically proves behavioral equivalence.", "Implementation partition agreement is scientific validation."],
        ["Reject if adaptive reuse is not relevant to the claimed validation path.", "Reject if the statistical result is presented as a reducibility theorem."],
        "Does not replace consequence-level controls, leakage checks, domain transfer, or independent replication.",
        ["CE-TAX-09"],
    ),
]


DEFERRED_CONFIG = [
    ("EXT-COMPOBS-ISRAELI-GOLDENFELD-2004", "The 2004 result overlaps the exact 2006 coarse-graining source but lacks a separate excerpt anchor in the parent package.", "Add an exact locator-backed fragment that distinguishes the 2004 predictability claim from the 2006 closure construction."),
    ("EXT-COMPOBS-MARZEN-CRUTCHFIELD-2016", "Predictive rate-distortion is relevant but lacks a parent excerpt anchor and adds assumptions beyond the selected Shalizi precedent.", "Define an approximate predictive-equivalence fragment with explicit distortion, memory, and process assumptions, then freeze an excerpt."),
    ("EXT-COMPOBS-TISHBY-ETAL-1999", "The information bottleneck is decoder-agnostic and does not model the node's algorithm class or full cost model.", "Define a narrower relevance-variable compression fragment and freeze an exact locator without implying computational savings."),
    ("EXT-COMPOBS-KOOPMAN-1931", "The foundational infinite-dimensional operator result is context for observables, not a finite closed representation or shortcut claim.", "Define a Koopman-observable context fragment that cannot be mistaken for finite closure or reducibility."),
    ("EXT-COMPOBS-BUCKINGHAM-1914", "Dimensional similarity is foundational context but does not establish behavioral, predictive, or intervention equivalence.", "Define a dimensionless-relation fragment and provide a transfer argument to the internal similitude acceptance rule."),
    ("EXT-COMPOBS-BARENBLATT-2003", "Only publisher-preview material was available, so the source cannot support a locator-backed edge in this gate.", "Acquire and appraise the relevant full text, then define a complete-versus-incomplete-similarity fragment."),
    ("EXT-COMPOBS-SIMON-1962", "Near-decomposability is contextual and not a formal computational-equivalence, closure, or shortcut result.", "Define an adjacent hierarchy or decomposition claim instead of routing it directly to COMPOBS-1."),
    ("EXT-COMPOBS-STACKS-00AK", "Sheaf gluing conditions are precise but no adjudicated COMPOBS-1 fragment requires a sheaf construction.", "Define an explicit local-to-global compatibility claim and keep it separate from reducibility and the withheld subalgebra term."),
    ("EXT-COMPOBS-HANSEN-GHRIST-2018", "Cellular-sheaf consistency supports terminology but does not define the proposed computational subalgebra or a reducibility theorem.", "Specify the carrier, operations, closure, and exact sheaf-valued relation before proposing an edge."),
    ("EXT-COMPOBS-ROBINSON-2016", "Sensor-integration sheaves do not establish global recoverability, dynamic closure, or computational reducibility.", "Define a narrower heterogeneous-sensor consistency fragment with a direct internal anchor."),
    ("EXT-COMPOBS-TARJAN-1985", "Only publisher metadata and abstract were available, and amortized analysis alone does not instantiate the node's complete cost model.", "Acquire full text and define exactly which construction, inference, update, storage, and verification costs are amortized."),
    ("EXT-COMPOBS-LARSEN-SKOU-1989", "The preliminary probabilistic-testing report is supplemental and lacks a parent excerpt anchor for a distinct claim fragment.", "Define a testing-language-relative equivalence fragment and appraise it against the final journal treatment."),
]


BOUNDARY_ROUTING = {
    "CB-COMPOBS-001": [1, 2],
    "CB-COMPOBS-002": [3],
    "CB-COMPOBS-003": [4, 5],
    "CB-COMPOBS-004": [6],
    "CB-COMPOBS-005": [7],
    "CB-COMPOBS-006": [8, 9],
    "CB-COMPOBS-007": [10, 11, 12],
    "CB-COMPOBS-008": [13],
    "CB-COMPOBS-009": [],
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    boundaries = read_jsonl(APPRAISAL / "claim-boundaries-readback.jsonl")
    sources = read_jsonl(APPRAISAL / "source-registry.jsonl")
    appraisals = read_jsonl(APPRAISAL / "full-text-source-appraisals.jsonl")
    excerpts = read_jsonl(APPRAISAL / "source-excerpts.jsonl")
    anchors = read_jsonl(ADJUDICATION / "exact-anchor-selection.jsonl")
    vocabulary = read_jsonl(ADJUDICATION / "equivalence-vocabulary-decisions.jsonl")
    source_by_id = {row["source_id"]: row for row in sources}
    appraisal_by_id = {row["source_id"]: row for row in appraisals}
    excerpt_by_id = {row["excerpt_id"]: row for row in excerpts}
    boundary_by_id = {row["boundary_id"]: row for row in boundaries}
    anchor_ids = {row["anchor_id"] for row in anchors}
    vocabulary_ids = {row["equivalence_id"] for row in vocabulary}

    active_sources = {row["external_source_id"] for row in PROPOSALS}
    deferred_sources = {row[0] for row in DEFERRED_CONFIG}
    if active_sources & deferred_sources:
        raise RuntimeError("active and deferred source rosters overlap")
    if active_sources | deferred_sources != set(source_by_id):
        raise RuntimeError("active and deferred routes do not partition the appraised sources")

    claim_fragments: list[dict[str, Any]] = []
    typed_proposals: list[dict[str, Any]] = []
    positive_classes = {name for name, row in EDGE_CLASSES.items() if row["positive_support"]}
    for row in PROPOSALS:
        if row["boundary_id"] not in boundary_by_id:
            raise RuntimeError(f"unknown boundary: {row['boundary_id']}")
        if not set(row["internal_anchor_ids"]).issubset(anchor_ids):
            raise RuntimeError(f"unknown internal anchor: {row['proposal_id']}")
        if not set(row["vocabulary_ids"]).issubset(vocabulary_ids):
            raise RuntimeError(f"unknown vocabulary id: {row['proposal_id']}")
        excerpt = excerpt_by_id[row["source_excerpt_id"]]
        if excerpt["source_id"] != row["external_source_id"]:
            raise RuntimeError(f"excerpt/source mismatch: {row['proposal_id']}")
        claim_fragments.append(
            {
                "claim_fragment_id": row["claim_fragment_id"],
                "node_id": row["node_id"],
                "boundary_id": row["boundary_id"],
                "vocabulary_ids": row["vocabulary_ids"],
                "text": row["text"],
                "internal_anchor_ids": row["internal_anchor_ids"],
                "full_node_claim": False,
                "excluded_scope": row["excluded_scope"],
            }
        )
        relation = row["proposed_relation_type"]
        positive = relation in positive_classes
        typed_proposals.append(
            {
                "proposal_id": row["proposal_id"],
                "review_item_id": row["review_item_id"],
                "claim_fragment_id": row["claim_fragment_id"],
                "boundary_id": row["boundary_id"],
                "vocabulary_ids": row["vocabulary_ids"],
                "node_id": row["node_id"],
                "external_source_id": row["external_source_id"],
                "source_excerpt_id": row["source_excerpt_id"],
                "source_locator": excerpt["locator"],
                "proposed_relation_type": relation,
                "polarity": "POSITIVE_BOUNDED" if positive else "NON_POSITIVE_BOUNDARY",
                "scope_statement": row["scope_statement"],
                "limitation": row["limitation"],
                "prohibited_inferences": row["prohibited_inferences"],
                "rejection_conditions": row["rejection_conditions"],
                "internal_anchor_ids": row["internal_anchor_ids"],
                "claim_fragment_text": row["text"],
                "positive_support": positive,
                "full_node_claim_supported": False,
                "proposal_disposition": "ELIGIBLE_FOR_INDEPENDENT_HUMAN_REVIEW",
                "decision_status": "PENDING_HUMAN_REVIEW",
                "typed_edge_created": False,
                "edge_warrant_created": False,
                "node_warrant_changed": False,
            }
        )

    deferred: list[dict[str, Any]] = []
    for offset, (source_id, reason, activation) in enumerate(DEFERRED_CONFIG, start=14):
        deferred.append(
            {
                "deferred_id": f"COMPOBS-NOEDGE-{offset - 13:04d}",
                "review_item_id": f"COMPOBS-TEDGE-REV-{offset:02d}",
                "node_id": "PROPOSED-COMPOBS-1",
                "external_source_id": source_id,
                "proposed_relation_type": "DEFERRED_NO_EDGE",
                "polarity": "NONE",
                "reason": reason,
                "future_activation_condition": activation,
                "positive_support": False,
                "full_node_claim_supported": False,
                "proposal_disposition": "PRESERVE_NO_EDGE_PENDING_HUMAN_REVIEW",
                "decision_status": "PENDING_HUMAN_REVIEW",
                "typed_edge_created": False,
                "edge_warrant_created": False,
                "node_warrant_changed": False,
            }
        )

    boundary_coverage = []
    for boundary in boundaries:
        boundary_id = boundary["boundary_id"]
        indices = BOUNDARY_ROUTING[boundary_id]
        proposal_ids = [f"COMPOBS-EDGE-PROP-{index:04d}" for index in indices]
        boundary_coverage.append(
            {
                "boundary_id": boundary_id,
                "node_id": "PROPOSED-COMPOBS-1",
                "parent_formulation": boundary["formulation"],
                "parent_decision": boundary["decision"],
                "active_proposal_ids": proposal_ids,
                "coverage_status": (
                    "ACTIVE_PROPOSAL_COVERED_PENDING_HUMAN_REVIEW"
                    if proposal_ids
                    else "PRESERVED_INTERNAL_BOUNDARY_NO_EXTERNAL_EDGE_PROPOSED"
                ),
                "reason": (
                    "At least one locator-backed source relation is proposed for independent review."
                    if proposal_ids
                    else "No appraised source directly compares Structural Observability with telemetry or establishes holographic physics or a rewrite ontology."
                ),
                "typed_edge_created": False,
                "warrant_status": "NO_WARRANT",
            }
        )

    review_items = []
    for row in typed_proposals:
        review_items.append(
            {
                "review_item_id": row["review_item_id"],
                "item_type": "ACTIVE_EDGE_PROPOSAL",
                "proposal_id": row["proposal_id"],
                "node_id": row["node_id"],
                "source_id": row["external_source_id"],
                "boundary_id": row["boundary_id"],
                "claim_fragment_id": row["claim_fragment_id"],
                "proposed_outcome": row["proposed_relation_type"],
                "permitted_dispositions": ["ACCEPT_PROPOSED", "REVISE", "REJECT"],
                "review_status": "PENDING",
                "reviewer_disposition": "PENDING",
                "reviewer_notes": "",
            }
        )
    for row in deferred:
        review_items.append(
            {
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
            }
        )

    source_readback = []
    active_by_source = {row["external_source_id"]: row["proposal_id"] for row in typed_proposals}
    deferred_by_source = {row["external_source_id"]: row["deferred_id"] for row in deferred}
    for source in sources:
        source_id = source["source_id"]
        appraisal = appraisal_by_id[source_id]
        source_readback.append(
            {
                "source_id": source_id,
                "node_id": "PROPOSED-COMPOBS-1",
                "full_text_status": appraisal["full_text_status"],
                "full_text_sha256": source["full_text_sha256"],
                "parent_appraisal_decision": appraisal["decision"],
                "proposal_route": (
                    "ACTIVE_EDGE_PROPOSAL_PENDING_HUMAN_REVIEW"
                    if source_id in active_by_source
                    else "DEFERRED_NO_EDGE_PENDING_HUMAN_REVIEW"
                ),
                "proposal_or_deferred_id": active_by_source.get(source_id, deferred_by_source.get(source_id)),
                "support_status": "NO_TYPED_EDGE_NO_WARRANT",
                "typed_edge_created": False,
                "warrant_status": "NO_WARRANT",
            }
        )

    counts = {
        "selected_nodes": 1,
        "claim_boundaries_read_back": 9,
        "claim_fragments": 13,
        "active_edge_proposals": 13,
        "positive_bounded_proposals": 7,
        "non_positive_boundary_proposals": 6,
        "deferred_no_edge_routes": 12,
        "review_items": 25,
        "pending_review_items": 25,
        "appraised_source_readbacks": 25,
        "boundaries_with_active_proposals": 8,
        "boundaries_without_active_proposals": 1,
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrant_changes": 0,
        "graph_mutations": 0,
        "score_changes": 0,
        "brittleness_recalculations": 0,
        "fault_status_changes": 0,
        "fault_closures": 0,
    }
    contract = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "scope": "Build thirteen narrow COMPOBS-1 claim-source proposals and twelve explicit no-edge routes for independent human review.",
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "edge_classes": EDGE_CLASSES,
        "decision_rules": [
            "Review every item independently.",
            "ACCEPT_PROPOSED accepts only the exact fragment, source, relation class, polarity, limitation, prohibited inferences, and rejection conditions recorded for that item.",
            "For DEFERRED_NO_EDGE, ACCEPT_PROPOSED preserves no edge.",
            "REVISE must name the field and replacement language.",
            "REJECT creates no edge and requires a rationale.",
            "Completing review opens a separate integration gate and does not itself create an edge or warrant.",
            "No proposal supports the full node or changes a node warrant, graph, score, brittleness, fault, monograph, or release state.",
        ],
        "authority": AUTHORITY,
    }
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "overall_disposition": "PENDING_HUMAN_REVIEW",
        "pce_locator_status": "RESOLVED_TO_OFFICIAL_NKS_PAGES_715_717",
        "subalgebra_terminology_status": "WITHHELD_PENDING_EXPLICIT_CARRIER_OPERATIONS_AND_CLOSURE",
        "authority": AUTHORITY,
    }
    decision_template = {
        "package_id": PACKAGE_ID,
        "review_package_manifest_sha256": "BIND_AFTER_REVIEW_PACKAGE_FREEZE",
        "review_status": "NOT_REVIEWED",
        "items": [
            {
                "review_item_id": row["review_item_id"],
                "disposition": "PENDING",
                "notes": "",
                "change_requests": [],
            }
            for row in review_items
        ],
        "overall_disposition": "PENDING",
        "authority": {
            "human_edge_review_completed": False,
            "typed_source_edges_created": False,
            "edge_warrants_created": False,
            "node_warrants_changed": False,
            "graph_modified": False,
            "scores_changed": False,
            "brittleness_recalculated": False,
            "faults_closed": False,
        },
    }

    rows = []
    for item in review_items:
        if item["item_type"] == "ACTIVE_EDGE_PROPOSAL":
            detail = next(row for row in typed_proposals if row["proposal_id"] == item["proposal_id"])
            label = f"{detail['boundary_id']} / {detail['proposed_relation_type']} / {detail['external_source_id']}"
        else:
            detail = next(row for row in deferred if row["deferred_id"] == item["deferred_id"])
            label = f"DEFERRED_NO_EDGE / {detail['external_source_id']}"
        rows.append(f"- [ ] `{item['review_item_id']}` — {label} — choose `ACCEPT_PROPOSED`, `REVISE`, or `REJECT`.")
    checklist = """# Computational Observability Typed Source-Edge Review Checklist

Review each line independently. Accepting an active proposal accepts only its narrow wording and leaves edge creation for a separate integration artifact. Accepting a deferred item preserves no edge.

""" + "\n".join(rows) + "\n"

    active_summary = "\n".join(
        f"- `{row['review_item_id']}`: `{row['external_source_id']}` -> `{row['boundary_id']}` as `{row['proposed_relation_type']}` ({row['polarity']})."
        for row in typed_proposals
    )
    no_edge_summary = "\n".join(
        f"- `{row['review_item_id']}`: `{row['external_source_id']}` remains `DEFERRED_NO_EDGE`."
        for row in deferred
    )
    readme = f"""# Computational Observability Typed Source-Edge Proposals v0.1

This locked package converts the completed 25-source external appraisal into thirteen narrow source-to-claim proposals and twelve explicit no-edge routes for human review.

## Active proposals

{active_summary}

## No-edge routes

{no_edge_summary}

## Important boundary

Eight of the nine adjudicated claim boundaries have at least one locator-backed proposal. `CB-COMPOBS-009` deliberately has none: this literature does not compare Structural Observability with telemetry and does not establish holographic physics or a fundamental rewrite ontology.

Every decision remains pending. No typed edge, support selection, edge warrant, node warrant, graph change, score change, brittleness calculation, fault change, monograph edit, commit, or push has occurred.

The next gate is `{NEXT_GATE}`.
"""
    proposal_details = "\n\n".join(
        "\n".join(
            [
                f"### {row['review_item_id']}",
                "",
                f"- Source: {source_by_id[row['external_source_id']]['citation']}",
                f"- Boundary: `{row['boundary_id']}`",
                f"- Proposed relation: `{row['proposed_relation_type']}` (`{row['polarity']}`)",
                f"- Proposed link: {row['scope_statement']}",
                f"- Limitation: {row['limitation']}",
                "- Do not infer: " + "; ".join(row["prohibited_inferences"]),
                "- Reject if: " + "; ".join(row["rejection_conditions"]),
            ]
        )
        for row in typed_proposals
    )
    deferred_details = "\n\n".join(
        "\n".join(
            [
                f"### {row['review_item_id']}",
                "",
                f"- Source: {source_by_id[row['external_source_id']]['citation']}",
                "- Proposed outcome: `DEFERRED_NO_EDGE`",
                f"- Reason: {row['reason']}",
                f"- Activation condition: {row['future_activation_condition']}",
            ]
        )
        for row in deferred
    )
    report = f"""# Computational Observability Typed Source-Edge Proposal Report

## Bottom line

The proposed external structure is plural rather than monolithic. Seven items are narrow positive precedents for predictor-relative information, predictive equivalence, quotient closure, engineering similitude, exact groupoid terminology, and held-out validation. Six items are non-positive background, rival, or limitation edges that prevent global promotion. Twelve other sources remain explicit no-edge routes.

## Most important review questions

1. Does each source directly support only the recorded fragment?
2. Is the polarity correct, especially for Wolfram, Wolpert-Macready, Brunton, Bennett, Dubois, and Girard-Pappas?
3. Are the domain assumptions and prohibited inferences strong enough?
4. Should any deferred source receive a new, separately anchored claim fragment?
5. Should `CB-COMPOBS-009` remain without an external edge? The proposed answer is yes.

## Formal terminology boundary

Weinstein is proposed only for exact groupoid terminology. Stacks and Hansen-Ghrist remain no-edge because the internal computational subalgebra still lacks an explicit carrier, operations, and closure proof.

## Active proposal details

{proposal_details}

## Deferred no-edge details

{deferred_details}
"""

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "edge-proposal-contract.json", contract)
    write_json(PACKAGE / "edge-proposal-state.json", state)
    write_jsonl(PACKAGE / "claim-boundaries-readback.jsonl", boundaries)
    write_jsonl(PACKAGE / "claim-fragments.jsonl", claim_fragments)
    write_jsonl(PACKAGE / "typed-source-edge-proposals.jsonl", typed_proposals)
    write_jsonl(PACKAGE / "deferred-no-edge-routes.jsonl", deferred)
    write_jsonl(PACKAGE / "boundary-coverage.jsonl", boundary_coverage)
    write_jsonl(PACKAGE / "source-appraisal-readback.jsonl", source_readback)
    write_jsonl(PACKAGE / "review-items.jsonl", review_items)
    write_json(PACKAGE / "decision-record.template.json", decision_template)
    (PACKAGE / "review-checklist.md").write_text(checklist, encoding="utf-8")
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    (PACKAGE / "proposal-report.md").write_text(report, encoding="utf-8")

    content_names = [
        "README.md",
        "boundary-coverage.jsonl",
        "claim-boundaries-readback.jsonl",
        "claim-fragments.jsonl",
        "decision-record.template.json",
        "deferred-no-edge-routes.jsonl",
        "edge-proposal-contract.json",
        "edge-proposal-state.json",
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

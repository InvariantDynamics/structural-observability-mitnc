#!/usr/bin/env python3
"""Build locked MOF-1 / MOF-2 / MOF-3 source-edge proposals for review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
APPRAISAL = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1"
)
ADJUDICATION = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1"
)

PACKAGE_ID = "critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1"
STATUS = "TYPED_SOURCE_EDGE_PROPOSALS_COMPLETE_HUMAN_REVIEW_NOT_STARTED"
NEXT_GATE = "HUMAN_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_REVIEW_DECISION"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "1a23de24f0a483ed4b1d9c2babde8d5ff97e749ea6c6e847adf4c8ba2330fd6d",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/appraisal.lock.json":
        "2c57cda093483cc2ffdee4380fa1b89353336135228d9456b8138b8e96b13629",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/claim-boundaries-readback.jsonl":
        "950d6bef269896507a636c4255f801698106ff190d210e9f10e251457e18b132",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/discovered-source-registry.jsonl":
        "454317f0c675cf0c28c33a1ccf0f86eb0a0a5ea5991db6b43e9851736855eb62",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/full-text-source-appraisals.jsonl":
        "28858423ae13191ccb9af711e07380002a418ec66b3352ca36db599b057d1b2d",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/source-excerpts.jsonl":
        "25f06d582ba83e7747b4e440dd8d1d9af6a806ab316301eb530495eb2a8b4a1f",
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1/selected-internal-anchors.jsonl":
        "196143ebcafa1d2f8a4e2ca6e587cd90ac89bea6e580b70e9b9ba048a7661562",
}

EDGE_CLASSES = {
    "BOUNDED_CONCEPTUAL_PRECEDENT": {
        "meaning": "The source supports only the named conceptual distinction under its own domain assumptions.",
        "positive_support": True,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDED_ARCHITECTURE_PRECEDENT": {
        "meaning": "The source supports only the named architecture or relation under its own system assumptions.",
        "positive_support": True,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDED_METHOD_SUPPORT": {
        "meaning": "The source supports only the named measurement or estimation method and declared assumptions.",
        "positive_support": True,
        "may_support_full_node_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDED_EMPIRICAL_PRECEDENT": {
        "meaning": "The source reports only the named task-specific empirical or simulated result with its controls and limits.",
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
        "claim_fragment_id": "MOF1-FRAGMENT-01",
        "node_id": "MOF-1",
        "text": "In a declared distributed LTI observer, local detectability and directed neighbor information jointly determine reconstructibility; communication connectivity alone is insufficient.",
        "internal_anchor_ids": ["ANCHOR-MAP-MOF-1-02", "ANCHOR-SUP-MOF-1-02"],
        "full_node_claim": False,
        "excluded_scope": "Does not define the complete typed MOF-formation relation or its schema, incentive, authority, intervention, and uncertainty dimensions.",
    },
    {
        "claim_fragment_id": "MOF1-FRAGMENT-02",
        "node_id": "MOF-1",
        "text": "A directed sensor network may use non-reciprocal communication and explicit link augmentation so that each sensor can retrieve an augmented system state.",
        "internal_anchor_ids": ["ANCHOR-MAP-MOF-1-02", "ANCHOR-SUP-MOF-1-02"],
        "full_node_claim": False,
        "excluded_scope": "Does not make communication cost an epistemic distance or establish mutual observability outside the declared linear sensor model.",
    },
    {
        "claim_fragment_id": "MOF2-FRAGMENT-01",
        "node_id": "MOF-2",
        "text": "A distinguishability distance can be defined from measurement statistics rather than physical separation, conditional on the states and measurement construction.",
        "internal_anchor_ids": ["ANCHOR-SUP-MOF-2-02", "ANCHOR-MAP-MOF-2-01", "ANCHOR-MAP-MOF-2-03"],
        "full_node_claim": False,
        "excluded_scope": "Does not validate an internal MOF formula, observer-to-observer distance, or a universal mathematical metric.",
    },
    {
        "claim_fragment_id": "MOF2-FRAGMENT-02",
        "node_id": "MOF-2",
        "text": "Local inferability can be quantified using singular values and a condition number of a declared observation map when coordinates, outputs, and noise treatment are specified.",
        "internal_anchor_ids": ["ANCHOR-SUP-MOF-2-02", "ANCHOR-MAP-MOF-2-01"],
        "full_node_claim": False,
        "excluded_scope": "Does not establish equivalence to the schematic, inferability-derived, or negative-log MOF distances.",
    },
    {
        "claim_fragment_id": "MOF2-FRAGMENT-03",
        "node_id": "MOF-2",
        "text": "A task-conditioned estimation criterion can be constructed from Bayesian Fisher information under a specified model, sensor budget, and correlated-noise structure.",
        "internal_anchor_ids": ["ANCHOR-SUP-MOF-2-02", "ANCHOR-MAP-MOF-2-01"],
        "full_node_claim": False,
        "excluded_scope": "Does not turn Fisher information into a universal epistemic distance or remove dependence on model and noise assumptions.",
    },
    {
        "claim_fragment_id": "MOF2-FRAGMENT-04",
        "node_id": "MOF-2",
        "text": "Distinct observability criteria need not be interchangeable; their interpretation can depend on measurement quality, process uncertainty, dynamics, parameterization, and task cost.",
        "internal_anchor_ids": ["ANCHOR-SUP-MOF-2-02", "ANCHOR-SUP-MOF-2-03"],
        "full_node_claim": False,
        "excluded_scope": "Does not compare or prove inequivalence among the three internal MOF constructions directly.",
    },
    {
        "claim_fragment_id": "MOF3-FRAGMENT-01",
        "node_id": "MOF-3",
        "text": "For a declared observation map, poor local conditioning can amplify state-inversion sensitivity to observation noise.",
        "internal_anchor_ids": ["ANCHOR-SUP-MOF-3-02", "ANCHOR-MAP-MOF-3-01"],
        "full_node_claim": False,
        "excluded_scope": "Does not operationalize generic MOF steepness, inconsistency, intelligibility, curvature, or navigation difficulty.",
    },
    {
        "claim_fragment_id": "MOF3-FRAGMENT-02",
        "node_id": "MOF-3",
        "text": "In simulated UAV self-calibration, a declared observability objective can be compared with covariance, random, and heuristic trajectory baselines using calibration and position RMSE.",
        "internal_anchor_ids": ["ANCHOR-SUP-MOF-3-02", "ANCHOR-SUP-MOF-3-03"],
        "full_node_claim": False,
        "excluded_scope": "Does not establish a general steepness-to-difficulty law, external validity, or superiority over complete telemetry.",
    },
    {
        "claim_fragment_id": "MOF3-FRAGMENT-03",
        "node_id": "MOF-3",
        "text": "A small task-specific trajectory comparison cannot establish a general benefit of observability-aware navigation when measurement quality, trajectory cost, dynamics, and parameterization remain rivals.",
        "internal_anchor_ids": ["ANCHOR-SUP-MOF-3-02", "ANCHOR-SUP-MOF-3-03"],
        "full_node_claim": False,
        "excluded_scope": "Does not negate every bounded observability-aware method result; it limits generalization from the appraised comparison.",
    },
    {
        "claim_fragment_id": "MOF3-FRAGMENT-04",
        "node_id": "MOF-3",
        "text": "In range-only localization, a task-specific observability index can be compared with EKF error and covariance across commanded paths, including bounded surface-vehicle experiments.",
        "internal_anchor_ids": ["ANCHOR-SUP-MOF-3-02", "ANCHOR-SUP-MOF-3-03"],
        "full_node_claim": False,
        "excluded_scope": "Does not test generic MOF steepness, observer intelligibility, or unrestricted navigation difficulty.",
    },
    {
        "claim_fragment_id": "MOF3-FRAGMENT-05",
        "node_id": "MOF-3",
        "text": "For a declared spatiotemporal estimation model, condition-number path planning can be compared with path baselines using convergence and Kalman estimation error.",
        "internal_anchor_ids": ["ANCHOR-SUP-MOF-3-02", "ANCHOR-SUP-MOF-3-03"],
        "full_node_claim": False,
        "excluded_scope": "Does not establish a definite timescale law or remove dependence on model accuracy, hyperparameters, sampling, and speed.",
    },
]

EDGE_PROPOSALS = [
    {
        "proposal_id": "MOF123-EDGE-PROP-0001",
        "review_item_id": "MOF123-TEDGE-REV-01",
        "claim_fragment_id": "MOF1-FRAGMENT-01",
        "node_id": "MOF-1",
        "external_source_id": "EXT-MOF1-MITRA-SUNDARAM-2018",
        "source_excerpt_id": "EXCERPT-01",
        "source_locator": "PDF pp.2 and 7-8, system model and multi-sensor observable decomposition",
        "proposed_relation_type": "BOUNDED_ARCHITECTURE_PRECEDENT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Mitra and Sundaram separate each sensor's local detectable subspace from directed neighbor exchange and require both for distributed reconstruction.",
        "limitation": "The result concerns a declared LTI sensor network and does not instantiate the richer typed MOF-formation tuple.",
        "prohibited_inferences": ["Connectivity alone establishes MOF-formation.", "MOF-1 is scientifically validated as a complete node."],
        "rejection_conditions": ["Reject if generalized beyond the source's LTI and detectability assumptions.", "Reject if local measurement structure is omitted."],
    },
    {
        "proposal_id": "MOF123-EDGE-PROP-0002",
        "review_item_id": "MOF123-TEDGE-REV-02",
        "claim_fragment_id": "MOF1-FRAGMENT-02",
        "node_id": "MOF-1",
        "external_source_id": "EXT-MOF1-ALEXANDRU-2017",
        "source_excerpt_id": "EXCERPT-02",
        "source_locator": "PDF pp.1, 3, and 8-9, directed communication and link augmentation",
        "proposed_relation_type": "BOUNDED_ARCHITECTURE_PRECEDENT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Alexandru et al. model non-reciprocal sensor communication and explicit link additions needed for local augmented-state retrieval.",
        "limitation": "The source is structural observability for a linear augmented system; its communication cost is not a general epistemic distance.",
        "prohibited_inferences": ["Non-reciprocal messaging alone establishes mutual observability.", "The source operationalizes schema, incentive, authority, or intervention dimensions."],
        "rejection_conditions": ["Reject if directed communication is treated as the full MOF object.", "Reject if the declared linear-system assumptions are erased."],
    },
    {
        "proposal_id": "MOF123-EDGE-PROP-0003",
        "review_item_id": "MOF123-TEDGE-REV-03",
        "claim_fragment_id": "MOF2-FRAGMENT-01",
        "node_id": "MOF-2",
        "external_source_id": "EXT-MOF2-WOOTTERS-1981",
        "source_excerpt_id": "EXCERPT-05",
        "source_locator": "PDF pp.1-4, statistical-distance construction",
        "proposed_relation_type": "BOUNDED_CONCEPTUAL_PRECEDENT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Wootters constructs distance from the statistical fluctuations governing distinguishability of quantum preparations rather than physical proximity.",
        "limitation": "The construction is quantum and measurement-specific and is not an observer-frame MOF distance.",
        "prohibited_inferences": ["The source validates any internal MOF distance formula.", "Every epistemic relation is symmetric or metric."],
        "rejection_conditions": ["Reject if the quantum measurement construction is presented as domain-independent.", "Reject if mathematical metric properties are imported into MOF without proof."],
    },
    {
        "proposal_id": "MOF123-EDGE-PROP-0004",
        "review_item_id": "MOF123-TEDGE-REV-04",
        "claim_fragment_id": "MOF2-FRAGMENT-02",
        "node_id": "MOF-2",
        "external_source_id": "EXT-MOF23-KRENER-IDE-2009",
        "source_excerpt_id": "EXCERPT-06",
        "source_locator": "PDF pp.2-3, local singular values, unobservability index, and scaling requirements",
        "proposed_relation_type": "BOUNDED_METHOD_SUPPORT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Krener and Ide define local unobservability and estimation-conditioning quantities from singular values of a declared observation map.",
        "limitation": "The numerical meaning depends on coordinates, state and output scaling, noise, horizon, model, and operating point.",
        "prohibited_inferences": ["The method equals the internal MOF negative-log distance.", "The condition number is a universal epistemic distance."],
        "rejection_conditions": ["Reject if scaling and noise qualifications are omitted.", "Reject if the result is used to prove internal formula equivalence."],
    },
    {
        "proposal_id": "MOF123-EDGE-PROP-0005",
        "review_item_id": "MOF123-TEDGE-REV-05",
        "claim_fragment_id": "MOF2-FRAGMENT-03",
        "node_id": "MOF-2",
        "external_source_id": "EXT-MOF2-LIU-2016",
        "source_excerpt_id": "EXCERPT-08",
        "source_locator": "PDF pp.1-4 and 9-12, Bayesian Fisher information and sensor-selection evaluations",
        "proposed_relation_type": "BOUNDED_METHOD_SUPPORT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Liu et al. optimize sensor selection against inverse Bayesian Fisher information under sensor-budget and correlated-noise constraints.",
        "limitation": "This is a parameter-estimation objective under a specified model, not a universal observer distance.",
        "prohibited_inferences": ["Fisher information supplies the canonical MOF distance.", "A selected sensor set establishes observer-frame equivalence or authority."],
        "rejection_conditions": ["Reject if model and correlated-noise assumptions are omitted.", "Reject if estimation quality is renamed spatial or universal epistemic distance."],
    },
    {
        "proposal_id": "MOF123-EDGE-PROP-0006",
        "review_item_id": "MOF123-TEDGE-REV-06",
        "claim_fragment_id": "MOF2-FRAGMENT-04",
        "node_id": "MOF-2",
        "external_source_id": "EXT-MOF23-GREBE-2021",
        "source_excerpt_id": "EXCERPT-09",
        "source_locator": "PDF pp.2 and 5-8, observability criteria, assumptions, and comparison limits",
        "proposed_relation_type": "BOUNDARY_OR_LIMITATION",
        "polarity": "NON_POSITIVE_BOUNDARY",
        "scope_statement": "Grebe et al. compare multiple observability criteria and show that model, uncertainty, parameterization, measurement quality, and trajectory cost affect interpretation.",
        "limitation": "The paper does not directly compare the three internal MOF formulas or prove their inequivalence.",
        "prohibited_inferences": ["All observability criteria are interchangeable.", "One comparison selects a universal MOF metric."],
        "rejection_conditions": ["Reject if counted as positive support for a specific internal formula.", "Reject if the authors' generalization caution is removed."],
    },
    {
        "proposal_id": "MOF123-EDGE-PROP-0007",
        "review_item_id": "MOF123-TEDGE-REV-07",
        "claim_fragment_id": "MOF3-FRAGMENT-01",
        "node_id": "MOF-3",
        "external_source_id": "EXT-MOF23-KRENER-IDE-2009",
        "source_excerpt_id": "EXCERPT-06",
        "source_locator": "PDF pp.2-3 and 5-6, conditioning and vortex sensor-location example",
        "proposed_relation_type": "BOUNDED_METHOD_SUPPORT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Krener and Ide link small singular values and large condition numbers of a declared observation map to inversion sensitivity under observation noise.",
        "limitation": "The relation concerns local conditioning, not generic MOF steepness, inconsistency, intelligibility, or navigation.",
        "prohibited_inferences": ["Poor conditioning is Riemannian curvature.", "The source validates the general MOF-3 hypothesis."],
        "rejection_conditions": ["Reject if the observation map, operating point, or noise context is omitted.", "Reject if conditioning is renamed field steepness without an operator definition."],
    },
    {
        "proposal_id": "MOF123-EDGE-PROP-0008",
        "review_item_id": "MOF123-TEDGE-REV-08",
        "claim_fragment_id": "MOF3-FRAGMENT-02",
        "node_id": "MOF-3",
        "external_source_id": "EXT-MOF3-PREISS-2016",
        "source_excerpt_id": "EXCERPT-10",
        "source_locator": "PDF pp.4-5 and 7-8, objective, baselines, and 50-run simulation",
        "proposed_relation_type": "BOUNDED_EMPIRICAL_PRECEDENT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Preiss et al. compare an observability-aware UAV self-calibration trajectory with covariance, random, and heuristic baselines over repeated simulations.",
        "limitation": "The result is simulated, task-specific, and tied to one observability objective and calibration model.",
        "prohibited_inferences": ["The result proves generic navigation difficulty or intelligibility.", "The result establishes superiority over complete telemetry or external validity."],
        "rejection_conditions": ["Reject if simulation is presented as field evidence.", "Reject if the declared baselines and task outcomes are omitted."],
    },
    {
        "proposal_id": "MOF123-EDGE-PROP-0009",
        "review_item_id": "MOF123-TEDGE-REV-09",
        "claim_fragment_id": "MOF3-FRAGMENT-03",
        "node_id": "MOF-3",
        "external_source_id": "EXT-MOF23-GREBE-2021",
        "source_excerpt_id": "EXCERPT-09",
        "source_locator": "PDF pp.6-8, six-trial comparison, measurement-quality sensitivity, and caveats",
        "proposed_relation_type": "BOUNDARY_OR_LIMITATION",
        "polarity": "NON_POSITIVE_BOUNDARY",
        "scope_statement": "Grebe et al. show in one calibration comparison that measurement quality, method choice, and trajectory cost can alter observed performance and limit generalization.",
        "limitation": "Six simulations in one calibration setting neither validate nor refute the general MOF-3 relation.",
        "prohibited_inferences": ["Any improvement is caused by generic field steepness.", "One null or mixed task result settles all observability-aware methods."],
        "rejection_conditions": ["Reject if rival mechanisms are omitted.", "Reject if the source is treated as direct evidence for observer-relative intelligibility."],
    },
    {
        "proposal_id": "MOF123-EDGE-PROP-0010",
        "review_item_id": "MOF123-TEDGE-REV-10",
        "claim_fragment_id": "MOF3-FRAGMENT-04",
        "node_id": "MOF-3",
        "external_source_id": "EXT-MOF3-ARRICHIELLO-2013",
        "source_excerpt_id": "EXCERPT-11",
        "source_locator": "PDF pp.10-11 and 17-22, metric, ASV missions, and EKF read-back",
        "proposed_relation_type": "BOUNDED_EMPIRICAL_PRECEDENT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Arrichiello et al. compare a range-only observability index with EKF error and covariance across commanded trajectories in simulations and surface-vehicle trials.",
        "limitation": "The experiment uses task-specific geometry, an ASV proxy, known transponder position, post-processed EKF, and one index.",
        "prohibited_inferences": ["The experiment tests generic MOF steepness or intelligibility.", "The result establishes a universal navigation law."],
        "rejection_conditions": ["Reject if task and platform limits are removed.", "Reject if covariance or localization error is renamed observer-relative intelligibility."],
    },
    {
        "proposal_id": "MOF123-EDGE-PROP-0011",
        "review_item_id": "MOF123-TEDGE-REV-11",
        "claim_fragment_id": "MOF3-FRAGMENT-05",
        "node_id": "MOF-3",
        "external_source_id": "EXT-MOF3-MEI-2024",
        "source_excerpt_id": "EXCERPT-12",
        "source_locator": "PDF pp.7, 10-16, objective, experiments, and limitations",
        "proposed_relation_type": "BOUNDED_EMPIRICAL_PRECEDENT",
        "polarity": "POSITIVE_BOUNDED",
        "scope_statement": "Mei et al. compare condition-number sensor-path planning with path baselines using convergence and Kalman error on declared synthetic and sea-surface-temperature data.",
        "limitation": "The authors describe the timescale relation as heuristic and report dependence on model accuracy and hyperparameters.",
        "prohibited_inferences": ["The source proves a general steepness-to-difficulty law.", "The source operationalizes observer-relative intelligibility."],
        "rejection_conditions": ["Reject if the heuristic and model-dependence caveats are removed.", "Reject if estimation performance is generalized to unrestricted navigation."],
    },
]

DEFERRED_ROUTES = [
    {
        "deferred_id": "MOF123-NOEDGE-0001",
        "review_item_id": "MOF123-TEDGE-REV-12",
        "node_id": "MOF-1",
        "external_source_id": "EXT-MOF1-KOCAK-2016",
        "proposed_relation_type": "DEFERRED_NO_EDGE",
        "polarity": "NONE",
        "reason": "Weighted directed feedback quality is useful neighboring terminology, but the relation is action-feedback noise rather than observer reconstruction or typed MOF affinity.",
        "future_activation_condition": "Define a narrower feedback-quality relation and justify transfer from online-learning action graphs to an explicit MOF object.",
    },
    {
        "deferred_id": "MOF123-NOEDGE-0002",
        "review_item_id": "MOF123-TEDGE-REV-13",
        "node_id": "MOF-1",
        "external_source_id": "EXT-MOF1-DAS-2019",
        "proposed_relation_type": "DEFERRED_NO_EDGE",
        "polarity": "NONE",
        "reason": "Targeted message content and recipient are relevant neighbors, but successful learned communication does not establish state recoverability, observation, authority, or intervention capacity.",
        "future_activation_condition": "Define a typed communication-only subclaim and keep it separate from observability and reconstruction.",
    },
    {
        "deferred_id": "MOF123-NOEDGE-0003",
        "review_item_id": "MOF123-TEDGE-REV-14",
        "node_id": "MOF-2",
        "external_source_id": "EXT-MOF2-KRIEGESKORTE-2008",
        "proposed_relation_type": "DEFERRED_NO_EDGE",
        "polarity": "NONE",
        "reason": "Representational dissimilarity is a useful nonspatial comparison method, but its symmetric condition-response matrices are not an observability relation or MOF distance.",
        "future_activation_condition": "Define a representation-comparison subclaim and state why symmetry and condition-level dissimilarity transfer to the selected MOF type.",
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
    appraisals = read_jsonl(APPRAISAL / "full-text-source-appraisals.jsonl")
    excerpts = {row["excerpt_id"]: row for row in read_jsonl(APPRAISAL / "source-excerpts.jsonl")}
    inherited = read_jsonl(APPRAISAL / "inherited-candidate-appraisals.jsonl")
    anchors = {row["anchor_id"]: row for row in read_jsonl(ADJUDICATION / "selected-internal-anchors.jsonl")}

    fragment_ids = [row["claim_fragment_id"] for row in CLAIM_FRAGMENTS]
    proposal_fragment_ids = [row["claim_fragment_id"] for row in EDGE_PROPOSALS]
    if len(fragment_ids) != len(set(fragment_ids)) or set(fragment_ids) != set(proposal_fragment_ids):
        raise RuntimeError("every unique claim fragment must have exactly one proposal")
    for proposal in EDGE_PROPOSALS:
        source_id = proposal["external_source_id"]
        if source_id not in sources or not any(row["source_id"] == source_id and row["node_id"] == proposal["node_id"] for row in appraisals):
            raise RuntimeError(f"proposal source-node pair is not appraised: {proposal['proposal_id']}")
        excerpt_id = proposal["source_excerpt_id"]
        if excerpt_id not in excerpts or excerpts[excerpt_id]["source_id"] != source_id:
            raise RuntimeError(f"proposal excerpt binding is invalid: {proposal['proposal_id']}")
    for fragment in CLAIM_FRAGMENTS:
        for anchor_id in fragment["internal_anchor_ids"]:
            if anchor_id not in anchors or anchors[anchor_id]["node_id"] != fragment["node_id"]:
                raise RuntimeError(f"claim fragment anchor is missing or cross-node: {anchor_id}")

    proposal_rows = []
    fragments = {row["claim_fragment_id"]: row for row in CLAIM_FRAGMENTS}
    for proposal in EDGE_PROPOSALS:
        fragment = fragments[proposal["claim_fragment_id"]]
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

    excluded = [row for row in inherited if str(row.get("decision", "")).startswith("EXCLUDE")]
    source_readback = []
    for source_id in sorted(sources):
        source_appraisals = [row for row in appraisals if row["source_id"] == source_id]
        source_readback.append({
            "source_id": source_id,
            "node_ids": sources[source_id]["nodes"],
            "title": sources[source_id]["title"],
            "reading_priority": sources[source_id]["reading_priority"],
            "full_text_sha256": sources[source_id]["full_text_sha256"],
            "parent_appraisals": [{
                "appraisal_id": row["appraisal_id"],
                "node_id": row["node_id"],
                "decision": row["decision"],
                "limitation": row["limitation"],
            } for row in source_appraisals],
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
        row["proposal_gate_effect"] = "No fault binding or status change; proposals await independent human review."
        row["status_change_authorized"] = False
        row["fault_status_changed"] = False
        row["fault_closed"] = False

    counts = {
        "selected_nodes": 3,
        "core_external_sources": 9,
        "claim_fragments": 11,
        "active_edge_proposals": 11,
        "positive_bounded_proposals": 9,
        "non_positive_boundary_proposals": 2,
        "deferred_no_edge_routes": 3,
        "review_items": 14,
        "pending_review_items": 14,
        "excluded_inherited_candidates": 27,
        "source_appraisal_readbacks": 12,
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
        "scope": "Build eleven narrow MOF-1 / MOF-2 / MOF-3 claim-source proposals from nine core sources and three explicit no-edge routes for independent human review.",
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "edge_classes": EDGE_CLASSES,
        "decision_rules": [
            "Review every item independently.",
            "ACCEPT_PROPOSED accepts only the exact claim fragment, relation class, polarity, limitation, prohibited inferences, and rejection conditions recorded for that item.",
            "For a DEFERRED_NO_EDGE item, ACCEPT_PROPOSED preserves no edge.",
            "REVISE must name a change to the claim fragment, source binding, relation class, polarity, locator, limitation, prohibited inference, or rejection condition.",
            "REJECT creates no edge and requires a rationale.",
            "Completing review opens a separate integration gate and does not itself create a typed edge or warrant.",
            "No proposal supports a full node claim or changes node warrant, brittleness, fault status, monograph text, or the claim graph.",
            "MOF-world and MOF-formation remain distinct; internal MOF-2 formulas remain unproven-equivalent; the general MOF-3 claim remains E0 and its internal E2 proxy link unresolved.",
        ],
        "authority": AUTHORITY,
    }
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "overall_disposition": "PENDING_HUMAN_REVIEW",
        "mof1_status": "E0_DEFINITION_FULL_TYPED_RELATION_UNSUPPORTED",
        "mof2_status": "E0_MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT",
        "mof3_status": "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED",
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

    proposals_by_review = {row["review_item_id"]: row for row in proposal_rows}
    deferred_by_review = {row["review_item_id"]: row for row in deferred_rows}
    checklist_lines = [
        "# MOF-1 / MOF-2 / MOF-3 Typed Source-Edge Review Checklist",
        "",
        "Record `ACCEPT_PROPOSED`, `REVISE`, or `REJECT` for each item. Acceptance covers only the relationship as written and creates no graph edge or warrant.",
        "",
    ]
    for item in review_items:
        checklist_lines.extend([f"## {item['review_item_id']}", ""])
        if item["item_type"] == "ACTIVE_EDGE_PROPOSAL":
            proposal = proposals_by_review[item["review_item_id"]]
            checklist_lines.extend([
                f"- Proposal: `{proposal['proposal_id']}`",
                f"- Node and source: `{proposal['node_id']}` ← `{proposal['external_source_id']}`",
                f"- Relation: `{proposal['proposed_relation_type']}` / `{proposal['polarity']}`",
                f"- Claim fragment: {proposal['claim_fragment_text']}",
                f"- Limit: {proposal['limitation']}",
            ])
        else:
            deferred = deferred_by_review[item["review_item_id"]]
            checklist_lines.extend([
                f"- Route: `{deferred['deferred_id']}`",
                f"- Node and source: `{deferred['node_id']}` ← `{deferred['external_source_id']}`",
                "- Relation: `DEFERRED_NO_EDGE`",
                f"- Reason: {deferred['reason']}",
            ])
        checklist_lines.extend(["- Disposition: `PENDING`", "- Notes:", ""])
    checklist_lines.extend([
        "## Overall decision",
        "",
        "- Overall disposition: `PENDING`",
        "- Review completion does not create typed edges or warrants.",
        "",
    ])

    readme = f"""# Critical-Band Typed Source-Edge Proposals: MOF-1, MOF-2, and MOF-3 v0.1

This locked package turns the completed MOF-family literature appraisal into independently reviewable relationship proposals. It does not integrate any relationship into the Epistemic Array.

## Result

- Eleven active proposals bind narrow internal claim fragments to nine core full-text sources.
- Nine proposals are bounded positive precedents; two are non-positive limitation boundaries.
- Three supplemental sources remain explicit `DEFERRED_NO_EDGE` routes.
- All fourteen review items remain `PENDING`.
- MOF-world and MOF-formation remain distinct, the MOF-2 formulas remain unproven-equivalent, and the general MOF-3 claim remains E0 with its internal E2-proxy link unresolved.

## Authority boundary

No typed edge, edge warrant, node-warrant change, brittleness recalculation, fault change, claim-graph mutation, monograph edit, commit, or push occurred.

The next gate is `{NEXT_GATE}`.
"""
    report = """# MOF-1 / MOF-2 / MOF-3 Typed Source-Edge Proposal Report

## Proposed structure

MOF-1 receives two bounded architecture precedents: local detectability plus directed exchange, and non-reciprocal communication with explicit link augmentation. Neither source supplies the complete typed formation relation.

MOF-2 receives three bounded conceptual or method precedents and one non-positive limitation: statistical distinguishability, observation-map conditioning, task-conditioned Fisher information, and the non-equivalence/generalization caution across observability criteria.

MOF-3 receives four bounded method or empirical precedents and one non-positive limitation: local inversion sensitivity, simulated UAV self-calibration, rival-sensitive task comparison, range-only surface-vehicle localization, and spatiotemporal sensor-path planning. None is a test of generic MOF steepness against observer-relative intelligibility or unrestricted navigation difficulty.

## Deferred sources

Kocák et al., TarMAC, and representational similarity analysis remain useful neighboring reading but receive no active edge in this gate. Activating any requires a narrower claim and explicit transfer argument.

## Review rule

Human acceptance would approve only the exact proposed relationship description. A later, separately authorized integration artifact would still be required to create typed edges, followed by separate edge-warrant review.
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

    print(json.dumps({"package": str(PACKAGE), "status": STATUS, "counts": counts, "next_gate": NEXT_GATE}, indent=2))


if __name__ == "__main__":
    build()

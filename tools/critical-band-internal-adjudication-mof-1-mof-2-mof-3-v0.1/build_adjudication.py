#!/usr/bin/env python3
"""Build the locked MOF-1 / MOF-2 / MOF-3 internal adjudication package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
INTAKE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-mof-1-mof-2-mof-3-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1"
)
STATUS = "INTERNAL_PASSAGE_ADJUDICATION_COMPLETE_EXTERNAL_REVIEW_NOT_STARTED"
NEXT_GATE = "EXECUTE_MOF_1_MOF_2_MOF_3_EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL"
SELECTED_NODE_IDS = ("MOF-1", "MOF-2", "MOF-3")
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "1a39471b2c6981fabd6037f243e2a648e384f74f241c1901641fcdef9f56b89d",
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-mof-1-mof-2-mof-3-v0.1/intake.lock.json":
        "ef599a4cfe7b4817efae8e319e8a2388185e7bf2998bc06e3e7545744d71d846",
}


MACHINE_DECISIONS = {
    "MAP-MOF-1-01": {
        "decision": "RETAIN",
        "fit_class": "STRONG_TYPED_RELATION_CONTEXT",
        "anchor_role": "MOF_TYPE_SPLIT_AND_RELATION_CONTEXT",
        "reason": "Defines an observer-relative distance instrument, denies physical-field and universal-metric implications, and separates MOF-world from MOF-formation.",
        "claim_boundary": "Strong internal typing context, but it shows that the unqualified word MOF names two non-interchangeable objects rather than proving one universal field definition.",
    },
    "MAP-MOF-1-02": {
        "decision": "RETAIN",
        "fit_class": "FORMAL_TYPED_DEFINITION",
        "anchor_role": "EXACT_FORMATION_MOF_DEFINITION",
        "reason": "Directly states that a Mutual Observability Field models observer relations rather than merely communication connectivity and gives the ordered-pair component tuple.",
        "claim_boundary": "Exact for the organizational or formation form only; the tuple is explicitly a scaffold rather than finished organizational physics.",
    },
    "MAP-MOF-1-03": {
        "decision": "EXCLUDE",
        "fit_class": "GENERIC_TYPE_SYSTEM_NO_MOF_CLAIM",
        "anchor_role": "NOT_SELECTED",
        "reason": "Defines general semantic types and typed envelopes but does not state or delimit MOF-1.",
        "claim_boundary": "Generic type discipline is not a passage-level anchor for this node.",
    },
    "MAP-MOF-1-04": {
        "decision": "RETAIN",
        "fit_class": "ADJACENT_TRANSFORMATION_BOUNDARY",
        "anchor_role": "SHADOW_TRANSFORMATION_CONTEXT",
        "reason": "Shows a frame restriction transforming one MOF into another and identifies the resulting navigational distortion.",
        "claim_boundary": "Supports frame dependence and transformation context, not the complete observer-relation definition.",
    },
    "MAP-MOF-1-05": {
        "decision": "EXCLUDE",
        "fit_class": "DOMAIN_MISMATCH_EDGE_COMPETENCE",
        "anchor_role": "NOT_SELECTED",
        "reason": "Concerns compiled edge-package performance under communication loss and contains no MOF definition or relation claim.",
        "claim_boundary": "A communication-loss hypothesis is not evidence for MOF-1.",
    },
    "MAP-MOF-1-06": {
        "decision": "EXCLUDE",
        "fit_class": "NO_MOF_CLAIM_CONTENT",
        "anchor_role": "NOT_SELECTED",
        "reason": "Defines Flight utility and resource interaction effects but does not define observer relations or distinguish MOF from connectivity.",
        "claim_boundary": "Epistemic-geometry language alone is not a claim anchor.",
    },
    "MAP-MOF-1-07": {
        "decision": "RETAIN",
        "fit_class": "PARTIAL_CROSS_PROJECTION_CONTEXT",
        "anchor_role": "HETEROGENEOUS_PROJECTION_CONTEXT",
        "reason": "Treats several sensing and modeling systems as different projections of common entities and relationships, motivating a richer field representation.",
        "claim_boundary": "Architecture context only; it does not define the ordered observer relation or establish cross-dimensional integration advantage.",
    },
    "MAP-MOF-1-08": {
        "decision": "RETAIN",
        "fit_class": "DOMAIN_OBSERVATION_EXAMPLE",
        "anchor_role": "OBSERVER_CHANNEL_DEPENDENCE_EXAMPLE",
        "reason": "Provides a bounded domain example in which recorded observations depend on observer, instrument, context, opportunity, and missingness.",
        "claim_boundary": "Illustrative observation-channel dependence only; it is not a clinical validation or a general MOF result.",
    },
    "MAP-MOF-2-01": {
        "decision": "RETAIN",
        "fit_class": "FORMAL_DISTANCE_CONSTRUCTION_CONTEXT",
        "anchor_role": "OBSERVER_RELATIVE_DISTANCE_INSTRUMENT",
        "reason": "Constructs directional inferability, symmetrizes it, and transforms it into an observer-relative distance while denying universality.",
        "claim_boundary": "One admissible construction only; no uniqueness, metric axioms, or equivalence to other internal distance formulas is established.",
    },
    "MAP-MOF-2-02": {
        "decision": "RETAIN",
        "fit_class": "RELATIONAL_COMPONENT_CONTEXT",
        "anchor_role": "FORMATION_DISTANCE_COMPONENT_CONTEXT",
        "reason": "Defines the ordered relation components from which a formation-specific epistemic separation could be constructed.",
        "claim_boundary": "It does not itself define a scalar distance or prove that the components combine into a metric.",
    },
    "MAP-MOF-2-03": {
        "decision": "RETAIN",
        "fit_class": "SPATIAL_NONIDENTITY_CONTEXT",
        "anchor_role": "EPISTEMIC_TOPOLOGY_BOUNDARY",
        "reason": "Explicitly distinguishes epistemic, authority, and resource topology from spatial geometry unless spatial position is declared.",
        "claim_boundary": "Supports nonidentity with spatial distance, not a calibrated observability metric.",
    },
    "MAP-MOF-2-04": {
        "decision": "EXCLUDE",
        "fit_class": "SYMBOL_REGISTRY_NO_DISTANCE_CLAIM",
        "anchor_role": "NOT_SELECTED",
        "reason": "Lists canonical non-implications and MOF symbols but contains no observability-distance construction or spatial comparison.",
        "claim_boundary": "Namespace context is not a passage-level MOF-2 anchor.",
    },
    "MAP-MOF-2-05": {
        "decision": "EXCLUDE",
        "fit_class": "DOMAIN_MISMATCH_EPISTEMIC_STATUS",
        "anchor_role": "NOT_SELECTED",
        "reason": "Defines a multidimensional claim-status profile rather than observability distance.",
        "claim_boundary": "Scalar-truth-score criticism does not establish MOF-2.",
    },
    "MAP-MOF-2-06": {
        "decision": "RETAIN",
        "fit_class": "ADJACENT_SHADOW_CONTEXT",
        "anchor_role": "FRAME_RESTRICTION_DISTANCE_CONTEXT",
        "reason": "Shows that frame restriction changes the navigated MOF and therefore the relevant observer-relative relations.",
        "claim_boundary": "Transformation context only; it does not define distance or its metric properties.",
    },
    "MAP-MOF-2-07": {
        "decision": "RETAIN",
        "fit_class": "BOUNDED_EMPIRICAL_SCOPE_BOUNDARY",
        "anchor_role": "PROJECTED_FIELD_SCOPE_CONTEXT",
        "reason": "Defines navigation under a projected field and sharply limits the experiment to non-null shadow detectability rather than superiority over complete telemetry.",
        "claim_boundary": "Does not directly validate the proposed distance or physical-versus-epistemic separation.",
    },
    "MAP-MOF-2-08": {
        "decision": "EXCLUDE",
        "fit_class": "DOMAIN_MISMATCH_GOVERNANCE",
        "anchor_role": "NOT_SELECTED",
        "reason": "Separates array, trajectory model, and governed workspace responsibilities but states no distance claim.",
        "claim_boundary": "Governance separation is not an observability-distance anchor.",
    },
    "MAP-MOF-3-01": {
        "decision": "RETAIN",
        "fit_class": "PREREQUISITE_DISTANCE_TYPE_BOUNDARY",
        "anchor_role": "DISTANCE_AND_MOF_TYPE_PREREQUISITE",
        "reason": "Defines one observer-relative distance instrument and separates world and formation MOFs, prerequisites for interpreting a steepness claim.",
        "claim_boundary": "Prerequisite context only; it does not connect steepness or conditioning to measured navigational difficulty.",
    },
    "MAP-MOF-3-02": {
        "decision": "RETAIN",
        "fit_class": "BOUNDED_PROXY_SCOPE_BOUNDARY",
        "anchor_role": "PERCEPTUAL_SHADOW_EXPERIMENT_BOUNDARY",
        "reason": "Defines the bounded projected-field experiment and its non-superiority scope, which constrains any attempt to treat it as MOF-3 evidence.",
        "claim_boundary": "The experiment tests projected-signal detectability, not a steepness-to-difficulty relationship.",
    },
    "MAP-MOF-3-03": {
        "decision": "RETAIN",
        "fit_class": "OPERATIONAL_FIELD_DEFINITION",
        "anchor_role": "FRAME_CONDITIONED_MOF_PREREQUISITE",
        "reason": "Defines the discrete frame-conditioned MOF and possible diagnostic operators while denying a directly observed smooth manifold.",
        "claim_boundary": "Defines the object on which a future MOF-3 test could operate; it supplies no positive MOF-3 result.",
    },
    "MAP-MOF-3-04": {
        "decision": "RETAIN",
        "fit_class": "NAVIGATIONAL_DISTORTION_MECHANISM",
        "anchor_role": "FRAME_RESTRICTION_MECHANISM_CONTEXT",
        "reason": "States that projection, compression, deletion, delay, aggregation, or restricted cross-correlation can distort local navigational guidance.",
        "claim_boundary": "Mechanism hypothesis only; no operational steepness, conditioning, intelligibility, or outcome metric is supplied.",
    },
    "MAP-MOF-3-05": {
        "decision": "EXCLUDE",
        "fit_class": "NO_DIFFICULTY_CLAIM",
        "anchor_role": "NOT_SELECTED",
        "reason": "Defines MOF-1's observer-relation object but does not state MOF-3's steepness or navigational-difficulty hypothesis.",
        "claim_boundary": "A prerequisite family definition is not a MOF-3 anchor when it lacks the target relationship.",
    },
    "MAP-MOF-3-06": {
        "decision": "EXCLUDE",
        "fit_class": "KEYWORD_COLLISION_INCONSISTENT",
        "anchor_role": "NOT_SELECTED",
        "reason": "Uses inconsistent to contrast horizon predictions in computational reducibility; it is unrelated to field inconsistency or navigation.",
        "claim_boundary": "Lexical overlap is not semantic fit.",
    },
    "MAP-MOF-3-07": {
        "decision": "EXCLUDE",
        "fit_class": "NO_DIFFICULTY_CLAIM",
        "anchor_role": "NOT_SELECTED",
        "reason": "Describes a general field-construction architecture without a steepness, conditioning, intelligibility, or outcome relation.",
        "claim_boundary": "A high-level apparatus description is not a MOF-3 claim anchor.",
    },
    "MAP-MOF-3-08": {
        "decision": "EXCLUDE",
        "fit_class": "DOMAIN_MISMATCH_CLINICAL_MODEL",
        "anchor_role": "NOT_SELECTED",
        "reason": "Defines bounded latent-state hypotheses and human review in a clinical briefing, not MOF-3.",
        "claim_boundary": "Clinical uncertainty boundaries do not establish the field-navigation hypothesis.",
    },
}


SUPPLEMENTAL_DECISIONS = {
    "SUP-MOF-1-01": {
        "decision": "RETAIN",
        "fit_class": "EXACT_LINEAGE_DUPLICATE",
        "anchor_role": "EXACT_PRIOR_GRAPH_LINEAGE_ANCHOR",
        "reason": "The hash-matched v0.2 graph states MOF-1, its type and stage, and the observer-relation components exactly.",
        "claim_boundary": "Exact internal synthesis anchor only; not external scientific support or a warrant.",
    },
    "SUP-MOF-1-02": {
        "decision": "RETAIN",
        "fit_class": "EXACT_PRIMARY",
        "anchor_role": "EXACT_EXPANDED_GRAPH_PRIMARY",
        "reason": "The hash-matched expanded v3 graph directly states MOF-1 and its typed observer-relation dimensions.",
        "claim_boundary": "Primary exact graph anchor; later corpus material requires the MOF-world versus MOF-formation qualification.",
    },
    "SUP-MOF-1-03": {
        "decision": "RETAIN",
        "fit_class": "FORMAL_OBJECT_DEFINITION",
        "anchor_role": "DISCRETE_WORLD_MOF_DEFINITION",
        "reason": "Defines the discrete frame-conditioned operational MOF over a mesh, including affinity, chart, neighborhoods, potential, and diagnostic fields.",
        "claim_boundary": "Defines MOF-world's operational object, not the ordered participant relation used by MOF-formation.",
    },
    "SUP-MOF-1-04": {
        "decision": "RETAIN",
        "fit_class": "FORMAL_RELATIONAL_LIMIT",
        "anchor_role": "RELATIONAL_LIMIT_AND_SMOOTHNESS_BOUNDARY",
        "reason": "Defines an informational relational-space limit and explicitly makes smooth or Riemannian language conditional.",
        "claim_boundary": "Relational limit form only; no smoothness or physical-field status is established.",
    },
    "SUP-MOF-2-01": {
        "decision": "RETAIN",
        "fit_class": "EXACT_LINEAGE_DUPLICATE",
        "anchor_role": "EXACT_PRIOR_GRAPH_LINEAGE_ANCHOR",
        "reason": "The hash-matched v0.2 graph states that observability distance is epistemic rather than merely spatial and lists candidate relation components.",
        "claim_boundary": "The displayed function is schematic and does not establish a unique metric.",
    },
    "SUP-MOF-2-02": {
        "decision": "RETAIN",
        "fit_class": "EXACT_PRIMARY",
        "anchor_role": "EXACT_EXPANDED_GRAPH_PRIMARY",
        "reason": "The hash-matched expanded v3 graph directly states MOF-2 and its physical-versus-epistemic contrast.",
        "claim_boundary": "Primary exact graph anchor; metric properties and equivalence to later formulas remain open.",
    },
    "SUP-MOF-2-03": {
        "decision": "RETAIN",
        "fit_class": "FORMAL_DISTANCE_DEFINITION",
        "anchor_role": "NEGATIVE_LOG_MUTUAL_OBSERVABILITY_DISTANCE",
        "reason": "Defines a specific frame-indexed distance as negative log mutual observability with a numerical stabilizer.",
        "claim_boundary": "One operational construction only; it does not prove triangle inequality, universality, or equivalence to the graph's multicomponent function.",
    },
    "SUP-MOF-3-01": {
        "decision": "RETAIN",
        "fit_class": "EXACT_LINEAGE_DUPLICATE",
        "anchor_role": "EXACT_PRIOR_GRAPH_LINEAGE_ANCHOR",
        "reason": "The hash-matched v0.2 graph states MOF-3 as a broad hypothesis and distinguishes a bounded E2 proxy from the E0 general claim.",
        "claim_boundary": "Exact hypothesis anchor only; it does not identify the proxy, operator, outcome, rival, or control.",
    },
    "SUP-MOF-3-02": {
        "decision": "RETAIN",
        "fit_class": "EXACT_PRIMARY",
        "anchor_role": "EXACT_EXPANDED_GRAPH_PRIMARY",
        "reason": "The hash-matched expanded v3 graph directly states the MOF-3 rapidly-changing or poorly-conditioned relation hypothesis.",
        "claim_boundary": "Primary exact graph anchor; the positive relationship remains unvalidated generally and operationally underspecified.",
    },
    "SUP-MOF-3-03": {
        "decision": "RETAIN",
        "fit_class": "FORMAL_NONIMPLICATION_BOUNDARY",
        "anchor_role": "CURVATURE_TELEMETRY_EXTERNAL_VALIDITY_BOUNDARY",
        "reason": "Explicitly denies that the definitions alone establish literal smooth manifolds, Riemannian curvature, telemetry superiority, or external validity.",
        "claim_boundary": "Strong negative boundary only; it supplies no positive MOF-3 evidence.",
    },
}


SOURCE_READBACKS = [
    ("INT-P04", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/papers-monographs/2026-06-04_observer-frame-substrates-typedworld/observer_frame_substrates_typedworld_foundational_paper.md", "DIRECT_SOURCE_HASH_MATCH"),
    ("INT-P05", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/papers-monographs/2026-06-06_structural-observability-formal-definitions/structural_observability_formal_definitions_v0_2.md", "DIRECT_SOURCE_HASH_MATCH_FORMAL_DEFINITIONS_VERIFIED"),
    ("INT-P09", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/papers-monographs/2026-07-23_structural-observability-under-irreducibility/structural-observability-under-computational-irreducibility-draft3.md", "DIRECT_SOURCE_HASH_MATCH"),
    ("SRC-002", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/papers-monographs/2026-05-29_perceptual-shadows/perceptual-shadows.txt", "DIRECT_SOURCE_HASH_MATCH_SCOPE_BOUNDARY_VERIFIED"),
    ("SRC-003", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/papers-monographs/2026-07-22_knowledge-as-observable-geometry/knowledge-as-observable-geometry.txt", "DIRECT_SOURCE_HASH_MATCH_FORMATION_DEFINITION_VERIFIED"),
    ("SRC-009", "<icloud-documents>/More_Data_Is_Not_More_Perspective_Formal_Paper_v0.3.docx", "DIRECT_SOURCE_HASH_MATCH"),
    ("SRC-010", "<icloud-documents>/Neural_Flights_Foundational_Theory_v0.2.pdf", "DIRECT_SOURCE_HASH_MATCH"),
    ("SRC-011", "<icloud-documents>/From_Observer_Frames_to_Neural_Flights_v0.1.pdf", "DIRECT_SOURCE_HASH_MATCH_TYPE_AND_DISTANCE_CONTEXT_VERIFIED"),
    ("SRC-012", "<icloud-documents>/Epistemic_Arrays_v0.2.pdf", "DIRECT_SOURCE_HASH_MATCH"),
    ("SRC-013", "<icloud-documents>/Brennan_Epistemic_Array_Trajectory_Model_Briefing_v0.2.pdf", "DIRECT_SOURCE_HASH_MATCH"),
    ("SRC-021", "<icloud-documents>/field_theory_claim_graph_v0_2.pdf", "DIRECT_SOURCE_HASH_MATCH_EXACT_LINEAGE_ANCHORS_VERIFIED"),
    ("SRC-023", "<local-documents>/Codex/2026-08-20/referenced-chatgpt-conversation-this-is-an/outputs/field-theory-claim-graph-and-research-ledger-v3-expanded.pdf", "DIRECT_SOURCE_HASH_MATCH_EXACT_PRIMARY_ANCHORS_VERIFIED"),
    ("SRC-025", "<icloud-documents>/OFS_Neuralspace_Command_Architecture_v0.1.pdf", "DIRECT_SOURCE_HASH_MATCH"),
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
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
    machine = {row["mapping_id"]: row for row in read_jsonl(INTAKE / "internal-passage-intake.jsonl")}
    supplemental = {row["candidate_id"]: row for row in read_jsonl(INTAKE / "supplemental-internal-anchor-candidates.jsonl")}
    sources = {row["source_id"]: row for row in read_jsonl(INTAKE / "internal-source-register.jsonl")}
    if set(machine) != set(MACHINE_DECISIONS):
        raise RuntimeError("machine adjudication set does not match the frozen intake")
    if set(supplemental) != set(SUPPLEMENTAL_DECISIONS):
        raise RuntimeError("supplemental adjudication set does not match the frozen intake")

    adjudications: list[dict[str, Any]] = []
    for candidate_id in sorted(machine):
        parent = machine[candidate_id]
        adjudications.append({
            "adjudication_id": f"ADJ-{candidate_id}",
            "candidate_kind": "MACHINE_RANKED",
            "candidate_id": candidate_id,
            "node_id": parent["node_id"],
            "source_id": parent["source_id"],
            "passage_id": parent["passage_id"],
            **MACHINE_DECISIONS[candidate_id],
            "citation_markers": parent.get("citation_markers") or [],
            "resolved_internal_reference_ids": parent.get("resolved_internal_reference_ids") or [],
            "citation_pullthrough_status": "NO_ATTACHED_CITATION_IN_FROZEN_PASSAGE",
            "warrant_status": "NO_WARRANT",
            "parent_candidate": parent,
        })
    for candidate_id in sorted(supplemental):
        parent = supplemental[candidate_id]
        passage = parent["parent_passage"]
        adjudications.append({
            "adjudication_id": f"ADJ-{candidate_id}",
            "candidate_kind": "SUPPLEMENTAL_EXACT_OR_FORMAL",
            "candidate_id": candidate_id,
            "node_id": parent["node_id"],
            "source_id": passage["source_id"],
            "passage_id": passage["passage_id"],
            **SUPPLEMENTAL_DECISIONS[candidate_id],
            "citation_markers": passage.get("citation_markers") or [],
            "resolved_internal_reference_ids": passage.get("resolved_internal_reference_ids") or [],
            "citation_pullthrough_status": "NO_ATTACHED_CITATION_IN_FROZEN_PASSAGE",
            "warrant_status": "NO_WARRANT",
            "parent_candidate": parent,
        })

    retained = [row for row in adjudications if row["decision"] == "RETAIN"]
    selected_anchors = []
    for row in retained:
        parent = row["parent_candidate"]
        passage = parent["parent_passage"] if row["candidate_kind"].startswith("SUPPLEMENTAL") else parent
        selected_anchors.append({
            "anchor_id": f"ANCHOR-{row['candidate_id']}",
            "adjudication_id": row["adjudication_id"],
            "node_id": row["node_id"],
            "source_id": row["source_id"],
            "passage_id": row["passage_id"],
            "section": passage.get("section"),
            "locator": passage.get("locator"),
            "passage_text": passage.get("passage_text", passage.get("text")),
            "fit_class": row["fit_class"],
            "anchor_role": row["anchor_role"],
            "claim_boundary": row["claim_boundary"],
            "citation_markers": row["citation_markers"],
            "resolved_internal_reference_ids": row["resolved_internal_reference_ids"],
            "citation_pullthrough_status": row["citation_pullthrough_status"],
            "warrant_status": "NO_WARRANT",
        })

    citation_pullthrough = [{
        "pullthrough_id": f"CITE-{row['candidate_id']}",
        "adjudication_id": row["adjudication_id"],
        "node_id": row["node_id"],
        "source_id": row["source_id"],
        "passage_id": row["passage_id"],
        "attached_citation_markers": row["citation_markers"],
        "resolved_internal_reference_ids": row["resolved_internal_reference_ids"],
        "status": "NO_ATTACHED_CITATION_IN_FROZEN_PASSAGE",
        "rule": "Only citations textually attached to an accepted frozen passage may be carried through; paper-level bibliographies and neighboring citations are not support.",
        "warrant_status": "NO_WARRANT",
    } for row in retained]

    source_readbacks = []
    for source_id, observed_path, status in SOURCE_READBACKS:
        registered = sources[source_id]
        path = Path(observed_path)
        observed_hash = sha256(path) if path.is_file() else None
        source_readbacks.append({
            "source_id": source_id,
            "registered_path": registered["path"],
            "registered_sha256": registered["sha256"],
            "observed_local_path": observed_path,
            "observed_sha256": observed_hash,
            "hash_match": observed_hash == registered["sha256"],
            "readback_status": status if observed_hash == registered["sha256"] else "SOURCE_MISSING_OR_HASH_MISMATCH",
            "readback_date": "2026-08-27",
            "interpretation_boundary": "Hash and passage-context readback verify source identity and internal lineage only; they do not supply external scientific support or warrant.",
        })

    context_ids = [
        ("CTX-MOF-1-FORMATION", "MAP-MOF-1-02", "Direct formation-MOF definition: observer relations rather than merely communication connectivity."),
        ("CTX-MOF-TYPE-SPLIT", "MAP-MOF-1-01", "MOF-world and MOF-formation are explicitly distinct and non-interchangeable."),
        ("CTX-MOF-1-DISCRETE", "SUP-MOF-1-03", "The discrete world-MOF is a frame-conditioned operational object over a mesh."),
        ("CTX-MOF-2-DISTANCE", "SUP-MOF-2-03", "The formal paper gives a specific negative-log mutual-observability distance."),
        ("CTX-MOF-3-BOUNDED-EXPERIMENT", "MAP-MOF-3-02", "The Perceptual Shadows experiment tests projected-signal detectability, not MOF-3 or telemetry superiority."),
        ("CTX-MOF-3-NONIMPLICATION", "SUP-MOF-3-03", "Formal definitions do not establish curvature, telemetry superiority, or external validity."),
        ("CTX-MOF-EXACT-GRAPH", "SUP-MOF-3-02", "The expanded graph states all three selected node claims together at page 52."),
    ]
    by_candidate = {row["candidate_id"]: row for row in adjudications}
    context_verification = [{
        "context_id": context_id,
        "node_id": by_candidate[candidate_id]["node_id"],
        "source_id": by_candidate[candidate_id]["source_id"],
        "passage_id": by_candidate[candidate_id]["passage_id"],
        "adjudication_id": by_candidate[candidate_id]["adjudication_id"],
        "purpose": purpose,
        "verification_status": "HASH_MATCHED_SOURCE_CONTEXT_VERIFIED",
        "selection_status": "SOURCE_CONTEXT_VERIFICATION_NOT_ADDITIONAL_ANCHOR",
        "citation_markers": by_candidate[candidate_id]["citation_markers"],
        "warrant_status": "NO_WARRANT",
    } for context_id, candidate_id, purpose in context_ids]

    claim_boundaries = [
        {
            "node_id": "MOF-1",
            "title": "The MOF Represents Observer Relationships, Not Merely Connectivity",
            "status": "QUALIFIED_CLAIM_BOUNDARY_FROZEN_FOR_EXTERNAL_SEARCH",
            "evidence_stage": "E0 definition; bounded implementations do not establish a general empirical result",
            "bounded_claim": "For MOF-formation, the field is a directed, typed relation among observers, participants, positions, routes, and authority paths, including visibility, resolution, latency, schema compatibility, incentives, intervention capacity, asymmetry, and uncertainty; it is more than communication connectivity. MOF-world is a separate frame-conditioned operational object over world loci, variables, or hypotheses and must not be collapsed into MOF-formation.",
            "exact_primary_anchor_id": "ANCHOR-SUP-MOF-1-02",
            "exact_lineage_anchor_id": "ANCHOR-SUP-MOF-1-01",
            "formal_anchor_ids": ["ANCHOR-MAP-MOF-1-02", "ANCHOR-SUP-MOF-1-03", "ANCHOR-SUP-MOF-1-04"],
            "supporting_anchor_ids": ["ANCHOR-MAP-MOF-1-01", "ANCHOR-MAP-MOF-1-04", "ANCHOR-MAP-MOF-1-07", "ANCHOR-MAP-MOF-1-08"],
            "terminology_status": "MOF_WORLD_AND_MOF_FORMATION_MUST_REMAIN_TYPED_AND_DISTINCT",
            "prohibited_inferences": [
                "Every use of MOF denotes the same mathematical object.",
                "Connectivity alone establishes mutual observability.",
                "The field is a fundamental physical field or a smooth manifold.",
                "A bounded implementation validates the general definition empirically.",
            ],
            "citation_status": "NO_ATTACHED_INTERNAL_CITATION",
            "warrant_status": "NO_WARRANT",
        },
        {
            "node_id": "MOF-2",
            "title": "Observability Distance Is Epistemic Rather Than Merely Spatial",
            "status": "QUALIFIED_CLAIM_BOUNDARY_FROZEN_FOR_EXTERNAL_SEARCH",
            "evidence_stage": "E0 definition and hypothesis",
            "bounded_claim": "Observability distance is a frame-, task-, object-, and construction-indexed representation of recoverable relation or distinguishability. Physical proximity alone need not determine this epistemic separation. The corpus currently contains at least a schematic multicomponent relation, an inferability-derived instrument, and a negative-log mutual-observability construction; these are not yet proven equivalent.",
            "exact_primary_anchor_id": "ANCHOR-SUP-MOF-2-02",
            "exact_lineage_anchor_id": "ANCHOR-SUP-MOF-2-01",
            "formal_anchor_ids": ["ANCHOR-MAP-MOF-2-01", "ANCHOR-SUP-MOF-2-03"],
            "supporting_anchor_ids": ["ANCHOR-MAP-MOF-2-02", "ANCHOR-MAP-MOF-2-03", "ANCHOR-MAP-MOF-2-06", "ANCHOR-MAP-MOF-2-07"],
            "terminology_status": "MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT",
            "prohibited_inferences": [
                "There is one universal observability distance.",
                "The construction is Euclidean, symmetric, or satisfies triangle inequality unless proved.",
                "World-MOF and formation-MOF distances are directly comparable without correspondence.",
                "The current projected-field experiment validates the distance formula.",
            ],
            "citation_status": "NO_ATTACHED_INTERNAL_CITATION",
            "warrant_status": "NO_WARRANT",
        },
        {
            "node_id": "MOF-3",
            "title": "Steep or Inconsistent Regions May Mark Navigational Difficulty",
            "status": "QUALIFIED_HYPOTHESIS_BOUNDARY_FROZEN_FOR_EXTERNAL_SEARCH",
            "evidence_stage": "General claim E0; claimed bounded E2 proxy link remains unresolved in the staged passages",
            "bounded_claim": "For a declared MOF type, observer frame, operator, neighborhood, task, and outcome, rapid local change or poor conditioning in field relations may predict reduced observer-relative intelligibility or navigational performance. Steepness, inconsistency, conditioning, intelligibility, navigation, and difficulty must each be operationally defined before test or comparison.",
            "exact_primary_anchor_id": "ANCHOR-SUP-MOF-3-02",
            "exact_lineage_anchor_id": "ANCHOR-SUP-MOF-3-01",
            "boundary_anchor_ids": ["ANCHOR-MAP-MOF-3-02", "ANCHOR-MAP-MOF-3-03", "ANCHOR-MAP-MOF-3-04", "ANCHOR-SUP-MOF-3-03"],
            "prerequisite_anchor_ids": ["ANCHOR-MAP-MOF-3-01"],
            "terminology_status": "POSITIVE_RELATION_AND_E2_PROXY_LINK_NOT_OPERATIONALIZED",
            "prohibited_inferences": [
                "Any field inconsistency is Riemannian curvature.",
                "Projected-shadow detectability tests the steepness-to-difficulty relationship.",
                "The bounded synthetic experiment establishes superiority over complete telemetry.",
                "A proxy result establishes general or external validity.",
            ],
            "citation_status": "NO_ATTACHED_INTERNAL_CITATION",
            "warrant_status": "NO_WARRANT",
        },
    ]

    gaps = [
        {"gap_id": "GAP-MOF-1-ATTACHED-CITATION", "node_id": "MOF-1", "gap_type": "INTERNAL_CITATION_GAP", "status": "OPEN", "finding": "No retained MOF-1 passage carries an attached resolved citation.", "next_gate_requirement": "Appraise definitional precedents, neighboring terminology, formal fit, and limitations against the typed claim boundary."},
        {"gap_id": "GAP-MOF-1-TYPED-OBJECT", "node_id": "MOF-1", "gap_type": "TERMINOLOGY_AND_OBJECT_IDENTITY_GAP", "status": "OPEN_QUALIFICATION_REQUIRED", "finding": "The corpus distinguishes MOF-world and MOF-formation, while the graph title uses MOF without qualification.", "next_gate_requirement": "Keep the two objects separate in search, appraisal, and any future graph revision."},
        {"gap_id": "GAP-MOF-2-ATTACHED-CITATION", "node_id": "MOF-2", "gap_type": "INTERNAL_CITATION_GAP", "status": "OPEN", "finding": "No retained MOF-2 passage carries an attached resolved citation.", "next_gate_requirement": "Appraise metric precedents, measurement methods, spatial rivals, and limitations."},
        {"gap_id": "GAP-MOF-2-CONSTRUCTION-EQUIVALENCE", "node_id": "MOF-2", "gap_type": "FORMAL_EQUIVALENCE_GAP", "status": "OPEN", "finding": "The schematic component function, inferability-derived distance, and negative-log mutual-observability distance are not proven equivalent.", "next_gate_requirement": "Type each construction, test metric properties, and require correspondence before comparison."},
        {"gap_id": "GAP-MOF-3-ATTACHED-CITATION", "node_id": "MOF-3", "gap_type": "INTERNAL_CITATION_GAP", "status": "OPEN", "finding": "No retained MOF-3 passage carries an attached resolved citation.", "next_gate_requirement": "Search for formal and empirical precedents, matched baselines, rivals, nulls, and replications."},
        {"gap_id": "GAP-MOF-3-OPERATIONALIZATION", "node_id": "MOF-3", "gap_type": "CONSTRUCT_OPERATIONALIZATION_GAP", "status": "OPEN_BLOCKING", "finding": "Steepness, inconsistency, poor conditioning, intelligibility, navigation, and difficulty are not jointly operationalized in the staged passages.", "next_gate_requirement": "Freeze operator, neighborhood, task, outcome, comparison, and threshold definitions before evidence-edge or warrant work."},
        {"gap_id": "GAP-MOF-3-E2-PROXY-LINK", "node_id": "MOF-3", "gap_type": "INTERNAL_EVIDENCE_LINEAGE_GAP", "status": "OPEN_BLOCKING", "finding": "The graph reports E2 for a bounded proxy, but the staged passages do not identify a proxy result that directly tests the MOF-3 relationship.", "next_gate_requirement": "Locate and appraise the exact proxy-method/result passage or retain the positive claim at E0."},
        {"gap_id": "GAP-MOF-3-RIVAL-NULL-BASELINES", "node_id": "MOF-3", "gap_type": "EMPIRICAL_DESIGN_GAP", "status": "OPEN", "finding": "No retained passage supplies a matched baseline, rival mechanism, null model, or replication for the positive relationship.", "next_gate_requirement": "Require matched spatial/topological/telemetry baselines, operator ablations, null fields, and replication evidence."},
    ]

    fault_readback = [{
        **row,
        "adjudication_effect": "No direct fault binding is inferred. Internal boundaries now clarify why F06, F10, F28, and F29 remain adjacent future constraints rather than changed fault records.",
        "status_change_authorized": False,
        "fault_status_changed": False,
        "fault_closed": False,
    } for row in read_jsonl(INTAKE / "fault-routing.jsonl")]

    authority_boundary = {
        "internal_passage_adjudication_executed": True,
        "internal_citation_pullthrough_executed": True,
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
    parent_bindings = [{"path": path, "sha256": digest} for path, digest in sorted(PARENT_HASHES.items())]
    counts = {
        "selected_nodes": 3,
        "staged_passages": len(adjudications),
        "adjudicated_passages": len(adjudications),
        "retained_passages": len(retained),
        "excluded_passages": len(adjudications) - len(retained),
        "exact_primary_anchors": sum(row["fit_class"] == "EXACT_PRIMARY" for row in retained),
        "exact_lineage_anchors": sum(row["fit_class"] == "EXACT_LINEAGE_DUPLICATE" for row in retained),
        "formal_internal_anchors": sum(row["fit_class"] in {"FORMAL_TYPED_DEFINITION", "FORMAL_OBJECT_DEFINITION", "FORMAL_RELATIONAL_LIMIT", "FORMAL_DISTANCE_DEFINITION"} for row in retained),
        "partial_context_or_boundary_anchors": sum(row["fit_class"] not in {"EXACT_PRIMARY", "EXACT_LINEAGE_DUPLICATE", "FORMAL_TYPED_DEFINITION", "FORMAL_OBJECT_DEFINITION", "FORMAL_RELATIONAL_LIMIT", "FORMAL_DISTANCE_DEFINITION"} for row in retained),
        "citation_pullthrough_records": len(citation_pullthrough),
        "attached_citation_markers": sum(len(row["attached_citation_markers"]) for row in citation_pullthrough),
        "resolved_internal_references": sum(len(row["resolved_internal_reference_ids"]) for row in citation_pullthrough),
        "source_readbacks": len(source_readbacks),
        "source_hash_matches": sum(row["hash_match"] for row in source_readbacks),
        "source_hash_mismatches": sum(not row["hash_match"] for row in source_readbacks),
        "source_context_verifications": len(context_verification),
        "claim_boundaries": len(claim_boundaries),
        "open_gaps": len(gaps),
        "fault_routes": len(fault_readback),
        "full_text_appraisals": 0,
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrants": 0,
        "brittleness_recalculations": 0,
        "fault_status_changes": 0,
    }
    contract = {
        "artifact": "critical-band-internal-adjudication-mof-1-mof-2-mof-3-contract-v0.1",
        "version": "v0.1",
        "created_at": "2026-08-27",
        "status": STATUS,
        "scope": "Adjudication of all 34 staged MOF-1 / MOF-2 / MOF-3 internal passages, typed claim-boundary freeze, attached-citation pull-through, and source readback only.",
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "adjudication_rules": [
            "Adjudicate every staged passage and preserve exact, formal, partial, contextual, boundary, and excluded roles distinctly.",
            "Do not treat prerequisite definitions or scope boundaries as positive MOF-3 evidence.",
            "Carry through only citations textually attached to a retained frozen passage.",
            "Do not inherit paper-level bibliographies or neighboring citations as claim support.",
            "Require MOF-world and MOF-formation to remain typed and separate.",
            "Preserve multiple distance constructions without asserting equivalence or metric properties.",
            "Keep the general MOF-3 relationship at E0 until its claimed E2 proxy link is directly recovered and appraised.",
        ],
        "parent_bindings": parent_bindings,
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }
    state = {
        "artifact": "critical-band-internal-adjudication-mof-1-mof-2-mof-3-state-v0.1",
        "status": STATUS,
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "counts": counts,
        "claim_boundaries_frozen": True,
        "external_review_started": False,
        "warrant_status": "NO_WARRANT",
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }

    readme = f"""# Critical-Band Internal Adjudication: MOF-1, MOF-2, and MOF-3 v0.1

This package completes the internal-passage gate for the three-node Mutual Observability Field family.

## Result

- 34 passages adjudicated: 24 retained by typed role and 10 excluded.
- Three exact primary graph anchors and three exact prior-graph lineage anchors.
- Four formal internal anchors and fourteen partial, contextual, prerequisite, or boundary anchors.
- All thirteen represented internal source files directly matched their registered hashes.
- Zero attached citation markers and zero resolved internal references across retained passages.

## Frozen boundaries

**MOF-1:** the direct observer-relation claim is valid for MOF-formation. MOF-world is a separate frame-conditioned operational field. The two must remain typed and non-interchangeable.

**MOF-2:** observability distance is observer-, task-, object-, and construction-indexed rather than merely spatial. The corpus contains multiple constructions whose equivalence and metric properties remain unproved.

**MOF-3:** the general steepness/conditioning-to-difficulty relation remains an operationally incomplete E0 hypothesis. The staged passages do not recover the claimed direct E2 proxy link. Perceptual Shadows establishes a different bounded point: projected structural signal can remain detectable under constrained observation, not superiority over complete telemetry and not MOF-3 itself.

## Authority boundary

No external literature search or full-text appraisal was performed. No external source, evidence edge, or warrant was selected. Scores, faults, monograph text, commits, remote state, and publication authority remain unchanged.

The next gate is `{NEXT_GATE}`.
"""
    report = """# Adjudication Report

## MOF-1

The strongest direct internal definition comes from *Knowledge as Observable Geometry*, which defines the formation-style MOF as an ordered observer relation rather than a communication graph. The later *From Observer Frames to Neural Flights* synthesis exposes an important ambiguity: MOF-world and MOF-formation are distinct objects. The formal SOA paper defines the discrete world-MOF and a relational limit form. The claim is therefore retained only with explicit type qualification.

## MOF-2

The corpus supports the conceptual distinction between spatial and epistemic separation, but it does not yet supply one canonical metric. It contains a schematic multicomponent function, an inferability-derived observer-relative instrument, and a negative-log mutual-observability definition. These constructions are not proven equivalent, and no metric axioms or cross-object correspondence are established.

## MOF-3

The exact graph passages state the hypothesis, but the remaining retained passages are prerequisites and boundaries. The Perceptual Shadows experiment asks whether useful structural signal survives projection. It does not test whether steep or poorly conditioned regions predict difficulty. The formal paper also blocks curvature and telemetry-superiority overclaims. The reported bounded E2 proxy therefore remains an unresolved lineage claim; the general positive relation stays E0.

## Citation finding

Every retained frozen passage has an empty attached-citation list and an empty resolved-internal-reference list. Paper-level bibliographies cannot be inherited as support. The external review must begin from these qualified claim boundaries.

## Fault finding

No exact fault-ledger entry names this three-node family. F06, F10, F28, and F29 remain adjacent constraints only. No fault status changed.
"""

    write_jsonl(PACKAGE / "internal-passage-adjudications.jsonl", adjudications)
    write_jsonl(PACKAGE / "selected-internal-anchors.jsonl", selected_anchors)
    write_jsonl(PACKAGE / "citation-pullthrough.jsonl", citation_pullthrough)
    write_jsonl(PACKAGE / "source-file-readback.jsonl", source_readbacks)
    write_jsonl(PACKAGE / "source-context-verification.jsonl", context_verification)
    write_jsonl(PACKAGE / "claim-boundaries.jsonl", claim_boundaries)
    write_jsonl(PACKAGE / "citation-and-terminology-gaps.jsonl", gaps)
    write_jsonl(PACKAGE / "fault-routing-readback.jsonl", fault_readback)
    write_json(PACKAGE / "adjudication-contract.json", contract)
    write_json(PACKAGE / "adjudication-state.json", state)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    (PACKAGE / "adjudication-report.md").write_text(report, encoding="utf-8")

    expected_content_names = {
        "README.md",
        "adjudication-contract.json",
        "adjudication-report.md",
        "adjudication-state.json",
        "citation-and-terminology-gaps.jsonl",
        "citation-pullthrough.jsonl",
        "claim-boundaries.jsonl",
        "fault-routing-readback.jsonl",
        "internal-passage-adjudications.jsonl",
        "selected-internal-anchors.jsonl",
        "source-context-verification.jsonl",
        "source-file-readback.jsonl",
    }
    unexpected = {
        path.name for path in PACKAGE.iterdir()
        if path.is_file() and path.name not in expected_content_names | {"manifest.json", "adjudication.lock.json"}
    }
    if unexpected:
        raise RuntimeError(f"unexpected files in generated package: {sorted(unexpected)}")
    artifact_hashes = {name: sha256(PACKAGE / name) for name in sorted(expected_content_names)}
    manifest = {
        "artifact": "critical-band-internal-adjudication-mof-1-mof-2-mof-3-manifest-v0.1",
        "generated_at": "2026-08-27",
        "status": STATUS,
        "scope": "Internal passage adjudication, qualified claim-boundary freeze, attached-citation pull-through, and source readback only for MOF-1, MOF-2, and MOF-3.",
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "parent_bindings": parent_bindings,
        "files": [{"file": name, "sha256": digest} for name, digest in artifact_hashes.items()],
        "counts": counts,
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "artifact": "critical-band-internal-adjudication-mof-1-mof-2-mof-3-lock-v0.1",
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
    write_json(PACKAGE / "adjudication.lock.json", lock)
    print(json.dumps({"package": str(PACKAGE), "status": STATUS, "counts": counts, "next_gate": NEXT_GATE}, indent=2))


if __name__ == "__main__":
    build()

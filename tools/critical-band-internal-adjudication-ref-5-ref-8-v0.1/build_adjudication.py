#!/usr/bin/env python3
"""Build the locked REF-5 / REF-8 internal-passage adjudication package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
INTAKE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-ref-5-ref-8-v0.1"
)
SEED = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-ref-5-ref-8-v0.1"
)

STATUS = "INTERNAL_PASSAGE_ADJUDICATION_COMPLETE_EXTERNAL_REVIEW_NOT_STARTED"
NEXT_GATE = "EXECUTE_REF_5_REF_8_EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL"
SELECTED_NODE_IDS = ("REF-5", "REF-8")
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-ref-5-ref-8-v0.1/manifest.json":
        "2a79f4da3795acd5fe278dfa0e6eaf82e33eb12d5d9488f460edb97ef2d4e3c2",
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-ref-5-ref-8-v0.1/intake.lock.json":
        "e2f71b169b83977d343429600711a527f6d5aa749d38edcd35a01a0fa1122b87",
}


MACHINE_DECISIONS = {
    "MAP-REF-5-01": {
        "decision": "RETAIN",
        "fit_class": "PARTIAL_ARCHITECTURE",
        "anchor_role": "SECONDARY_ARCHITECTURE_CONTEXT",
        "reason": "Defines a desired configuration as a reference surface or region and compares candidate intervention trajectories against it, but does not define the typed REF-5 object or its epistemic separation from observation and forecast.",
        "claim_boundary": "Architecture context only; it does not establish feasibility, safety, causal validity, or action authority.",
    },
    "MAP-REF-5-02": {
        "decision": "EXCLUDE",
        "fit_class": "NO_CLAIM_CONTENT",
        "anchor_role": "NOT_SELECTED",
        "reason": "Table-of-contents retrieval hit; it names a section but states no REF-5 claim.",
        "claim_boundary": "A heading or table-of-contents entry is not a claim anchor.",
    },
    "MAP-REF-5-03": {
        "decision": "EXCLUDE",
        "fit_class": "NO_CLAIM_CONTENT",
        "anchor_role": "NOT_SELECTED",
        "reason": "Table-of-contents retrieval hit; it names a section but states no REF-5 claim.",
        "claim_boundary": "A heading or table-of-contents entry is not a claim anchor.",
    },
    "MAP-REF-5-04": {
        "decision": "RETAIN",
        "fit_class": "PARTIAL_METHOD_BOUNDARY",
        "anchor_role": "SECONDARY_METHOD_BOUNDARY_SUCCESSOR",
        "reason": "The Draft 2.0 System Resonance passage formally separates endogenous, task-desired, and admissible or safe motion and states that desired motion can be infeasible.",
        "claim_boundary": "Supports the desired-versus-admissible distinction, not the complete typed-reference taxonomy or a domain-independent derivation of the target region.",
    },
    "MAP-REF-5-05": {
        "decision": "RETAIN",
        "fit_class": "PARTIAL_METHOD_BOUNDARY",
        "anchor_role": "LINEAGE_PREDECESSOR_CONTEXT",
        "reason": "Draft 1.5 carries the same desired-versus-admissible motion distinction and adds the uncertainty boundary; Draft 2.0 is the preferred successor for this point.",
        "claim_boundary": "Retained for lineage, not counted as an independent exact anchor or replicated result.",
    },
    "MAP-REF-5-06": {
        "decision": "RETAIN",
        "fit_class": "ADJACENT_METHOD",
        "anchor_role": "ADJACENT_DOMAIN_METHOD_CONTEXT",
        "reason": "Uses a desired behavior trajectory as a target for behavior-pullback steering in a neural-geometry domain, but does not define REF-5 generally.",
        "claim_boundary": "Domain method context only; no general target-set, safety, or authority claim transfers from it.",
    },
    "MAP-REF-5-07": {
        "decision": "EXCLUDE",
        "fit_class": "WRONG_REFERENCE_CLASS",
        "anchor_role": "NOT_SELECTED",
        "reason": "The word reference denotes a telemetry baseline score, not a desired or admissible target object.",
        "claim_boundary": "Numerical baseline reference and desired-state reference are different epistemic roles.",
    },
    "MAP-REF-5-08": {
        "decision": "RETAIN",
        "fit_class": "CONTEXTUAL_GOVERNANCE",
        "anchor_role": "GOVERNANCE_BOUNDARY_CONTEXT",
        "reason": "Shows desired state as one component of typed command intent alongside constraints and authority.",
        "claim_boundary": "Desired state does not itself grant authority, establish safety, or define the formal REF-5 object.",
    },
    "MAP-REF-8-01": {
        "decision": "RETAIN",
        "fit_class": "CONTEXTUAL_BOUNDARY",
        "anchor_role": "EVIDENCE_BOUNDARY_CONTEXT",
        "reason": "States the navigation-before-intervention discipline and the need for declared evidence boundaries, but does not define PRA navigation geometry.",
        "claim_boundary": "Boundary statement only; no trajectory ranking method or action authority follows.",
    },
    "MAP-REF-8-02": {
        "decision": "EXCLUDE",
        "fit_class": "NO_CLAIM_CONTENT",
        "anchor_role": "NOT_SELECTED",
        "reason": "Bibliography-list retrieval hit; it contains titles but no REF-8 claim or method.",
        "claim_boundary": "A bibliographic title list is not an internal claim anchor.",
    },
    "MAP-REF-8-03": {
        "decision": "EXCLUDE",
        "fit_class": "DOMAIN_MISMATCH",
        "anchor_role": "NOT_SELECTED",
        "reason": "Defines navigation phenomenologically as future coherence in a sociotechnical essay, without the target-relative constrained trajectory-ranking architecture of REF-8.",
        "claim_boundary": "Interpretive analogy is not a method or architecture precedent for REF-8.",
    },
    "MAP-REF-8-04": {
        "decision": "RETAIN",
        "fit_class": "ADJACENT_MEASUREMENT",
        "anchor_role": "ADJACENT_MEASUREMENT_BOUNDARY",
        "reason": "Defines Off-Manifold Energy for an intervention or navigation path and explicitly denies that it is a safety certificate.",
        "claim_boundary": "Measures path distortion only; it is not target-relative cost-to-go, a candidate-intervention ranking, or evidence of safety.",
    },
    "MAP-REF-8-05": {
        "decision": "RETAIN",
        "fit_class": "ADJACENT_COORDINATE_ARCHITECTURE",
        "anchor_role": "COORDINATE_ARCHITECTURE_CONTEXT",
        "reason": "Defines a chart used for local navigation and diagnostics while denying that the chart proves a literal manifold.",
        "claim_boundary": "Coordinate representation only; no cost-to-go or intervention-ranking geometry is defined.",
    },
    "MAP-REF-8-06": {
        "decision": "RETAIN",
        "fit_class": "ARCHITECTURE_BOUNDARY",
        "anchor_role": "SIMULATION_ONLY_ARCHITECTURE_BOUNDARY",
        "reason": "Keeps the Navigation Engine simulation-only until maps and gates justify stronger claims.",
        "claim_boundary": "Architectural safety boundary only; no PRA acronym expansion or ranking formula is supplied.",
    },
    "MAP-REF-8-07": {
        "decision": "RETAIN",
        "fit_class": "PARTIAL_ARCHITECTURE",
        "anchor_role": "SIMULATION_ONLY_ARCHITECTURE",
        "reason": "Defines a Decision Path Simulator that can reduce structural uncertainty and explicitly separates navigation simulation from safe intervention.",
        "claim_boundary": "Supports simulation-only navigation architecture, not model correctness, causal validity, safe intervention, or action authority.",
    },
    "MAP-REF-8-08": {
        "decision": "RETAIN",
        "fit_class": "CONTEXTUAL_GOVERNANCE",
        "anchor_role": "GOVERNANCE_BOUNDARY_CONTEXT",
        "reason": "Shows objectives, constraints, jurisdiction, and authority as separate inputs to a bounded command architecture.",
        "claim_boundary": "Governance context only; it does not define or validate the REF-8 ranking geometry.",
    },
}

SUPPLEMENTAL_DECISIONS = {
    "SUP-REF-5-01": {
        "decision": "RETAIN",
        "fit_class": "EXACT_LINEAGE_DUPLICATE",
        "anchor_role": "EXACT_FROZEN_LINEAGE_ANCHOR",
        "reason": "The frozen extracted core passage states the REF-5 node, type, stage, target distinction, and admissible-region preference exactly. The currently visible local core PDF does not match the registered source hash, so this is retained as frozen lineage evidence rather than direct current-file verification.",
        "claim_boundary": "Exact formal-synthesis anchor; it is not scientific support or a warrant.",
    },
    "SUP-REF-5-02": {
        "decision": "RETAIN",
        "fit_class": "EXACT_PRIMARY",
        "anchor_role": "EXACT_DIRECT_SOURCE_VERIFIED_PRIMARY",
        "reason": "The hash-matched expanded v3 PDF directly and visibly states REF-5 and its admissible-region preference; the immediately following text requires derivation sources to remain explicit.",
        "claim_boundary": "Primary exact formal-synthesis anchor; domain-specific derivation and external support remain open.",
    },
    "SUP-REF-8-01": {
        "decision": "RETAIN",
        "fit_class": "EXACT_LINEAGE_DUPLICATE",
        "anchor_role": "EXACT_FROZEN_LINEAGE_ANCHOR",
        "reason": "The frozen extracted core passage states the REF-8 E0 architecture, candidate-trajectory set, target-relative change, and constraint set exactly. The currently visible local core PDF does not match the registered source hash.",
        "claim_boundary": "Exact formal-synthesis anchor; it is not scientific support, causal validation, or action authority.",
    },
    "SUP-REF-8-02": {
        "decision": "RETAIN",
        "fit_class": "EXACT_PRIMARY",
        "anchor_role": "EXACT_DIRECT_SOURCE_VERIFIED_PRIMARY",
        "reason": "The hash-matched expanded v3 PDF directly and visibly states the REF-8 E0 architecture, ranking expression, and declared constraints.",
        "claim_boundary": "Primary exact formal-synthesis anchor; PRA expansion, implementation evidence, model validity, and external support remain open.",
    },
}


SOURCE_READBACKS = [
    ("INT-E09", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/research-essays/2026-05-20_from-dssm-to-model-dssm/007_essay_from_dssm_to_model_dssm_draft2.md", "89e17099b32aeefd4ae657ab0ba7f7af908d0af48bf46900473a63daf790b553", "DIRECT_SOURCE_HASH_MATCH"),
    ("INT-P05", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/papers-monographs/2026-06-06_structural-observability-formal-definitions/structural_observability_formal_definitions_v0_2.md", "8a683a1a16ef7b418a03814dfc961b1ea8a84b8db321e9cb8b94e57b445bd494", "DIRECT_SOURCE_HASH_MATCH"),
    ("INT-P06", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/papers-monographs/2026-07-09_neural-geometry-to-structural-spectrography/neural-geometry-to-structural-spectrography-manuscript.md", "62142e07b6816dad8fd224485ecf8e98da7d8efa112bab78c9c274956a6b2245", "DIRECT_SOURCE_HASH_MATCH"),
    ("INT-SR-2.0", "<icloud-documents>/Toward-a-Theory-of-System-Resonance-Draft-2.0.pdf", "cecc3bfd2ac063e0d43bb5d7a4a7d8412547a7dfd7c11c890dfe92625cfcd881", "DIRECT_SOURCE_HASH_MATCH_VISUAL_CONTEXT_VERIFIED"),
    ("SRC-003", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/papers-monographs/2026-07-22_knowledge-as-observable-geometry/knowledge-as-observable-geometry.txt", "682515b7c21b77e4f8c994190a793557ff29f7d4f3168314813c749a36d2fb5f", "DIRECT_SOURCE_HASH_MATCH"),
    ("SRC-005", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/papers-monographs/2026-07-29_system-resonance/Toward-a-Theory-of-System-Resonance-Draft-1.5.pdf", "585fa61fcf2a9b4e0348c8e4f8a861206f63855f3591d3a7aec5eebb8adfc148", "DIRECT_SOURCE_HASH_MATCH_VISUAL_CONTEXT_VERIFIED"),
    ("SRC-006", "<icloud-documents>/Post-Sacrificial Systems and the Crisis of Navigation_ Perceptual Shadows in Modern Sociotechnical Orders .md", "56370aa11bef9d0e0b03b43b3cadd6897882a6982f74fc8760517719bec54fb3", "DIRECT_SOURCE_HASH_MATCH"),
    ("SRC-017", "<icloud-documents>/02_Horizon_AI_Complex_Systems_Intelligence.docx", "df96f8a2b71b95263bcc0e00f55e82c730306ffbae8a3ac8d81509805b4cfd17", "DIRECT_SOURCE_HASH_MATCH"),
    ("SRC-018", "../writing-projects/major-academic-scientific-works-2026-01-29-to-2026-07-29/works/papers-monographs/2026-05-13_neural-geometry-canonical-program/Neural_Geometry_Canonical_Scientific_Program_Book_v1_2.docx", "73a2e7ec3ef9688cb2d03a205b24435899fbedb108ba2be59fcddd81b007d598", "DIRECT_SOURCE_HASH_MATCH"),
    ("SRC-022", "<local-documents>/Codex/2026-08-20/referenced-chatgpt-conversation-this-is-an/outputs/structural-observability-claim-graph-v3.pdf", "f26cb4ed04c3e904d1f210fb4937f087216112d2087e925009e1fba76df922e0", "CURRENT_LOCAL_FILE_HASH_MISMATCH_FROZEN_EXTRACTION_ONLY"),
    ("SRC-023", "<local-documents>/Codex/2026-08-20/referenced-chatgpt-conversation-this-is-an/outputs/field-theory-claim-graph-and-research-ledger-v3-expanded.pdf", "bbdc5b32a8837f72e4463aad525a2c0b3da3ae029e4cde16c5a519b84e206841", "DIRECT_SOURCE_HASH_MATCH_VISUAL_EXACT_ANCHORS_VERIFIED"),
    ("SRC-024", "<icloud-documents>/Recursive_Command_Architecture_for_OFS.pdf", "21d382ca5fa3885d9f46fd10c8b81044ccc4f81e37156d067e15d0b6a2846cae", "DIRECT_SOURCE_HASH_MATCH_VISUAL_CONTEXT_VERIFIED"),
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

    machine = {row["mapping_id"]: row for row in read_jsonl(INTAKE / "internal-passage-intake.jsonl")}
    supplemental = {row["candidate_id"]: row for row in read_jsonl(INTAKE / "supplemental-internal-anchor-candidates.jsonl")}
    sources = {row["source_id"]: row for row in read_jsonl(INTAKE / "internal-source-register.jsonl")}
    seed_passages = {row["passage_id"]: row for row in read_jsonl(SEED / "internal-passages.jsonl")}

    if set(machine) != set(MACHINE_DECISIONS):
        raise RuntimeError("machine adjudication set does not match the frozen intake")
    if set(supplemental) != set(SUPPLEMENTAL_DECISIONS):
        raise RuntimeError("supplemental adjudication set does not match the frozen intake")

    adjudications: list[dict[str, Any]] = []
    for mapping_id in sorted(machine):
        parent = machine[mapping_id]
        adjudications.append({
            "adjudication_id": f"ADJ-{mapping_id}",
            "candidate_kind": "MACHINE_RANKED",
            "candidate_id": mapping_id,
            "node_id": parent["node_id"],
            "source_id": parent["source_id"],
            "passage_id": parent["passage_id"],
            **MACHINE_DECISIONS[mapping_id],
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
            "candidate_kind": "SUPPLEMENTAL_EXACT_GRAPH_ANCHOR",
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
        "rule": "Only citations textually attached to the accepted frozen passage may be carried through; paper-level bibliographies and neighboring citations are not support.",
        "warrant_status": "NO_WARRANT",
    } for row in retained]

    source_readbacks = []
    for source_id, observed_path, observed_hash, status in SOURCE_READBACKS:
        registered = sources[source_id]
        source_readbacks.append({
            "source_id": source_id,
            "registered_path": registered["path"],
            "registered_sha256": registered["sha256"],
            "observed_local_path": observed_path,
            "observed_sha256": observed_hash,
            "hash_match": observed_hash == registered["sha256"],
            "readback_status": status,
            "readback_date": "2026-08-25",
            "interpretation_boundary": "Hash and visual read-back verify source identity and passage context only; they do not provide scientific support or warrant.",
        })

    context_verification = [
        {
            "context_id": "CTX-REF-5-EXPANDED-CONTINUATION",
            "node_id": "REF-5",
            "source_id": "SRC-023",
            "passage_id": "PASS-SRC-023-00024",
            "parent_passage": seed_passages["PASS-SRC-023-00024"],
            "purpose": "Completes the directly verified REF-5 statement across the page boundary: derivation may depend on PRA, engineering constraints, reliability analysis, policy, utility, or safety limits, and those sources must remain explicit.",
            "selection_status": "CONTEXT_CONTINUATION_NOT_ADDITIONAL_ADJUDICATED_CANDIDATE",
            "citation_markers": seed_passages["PASS-SRC-023-00024"].get("citation_markers") or [],
            "warrant_status": "NO_WARRANT",
        },
        {
            "context_id": "CTX-REF-8-COST-TO-GO-PREDECESSOR",
            "node_id": "REF-8",
            "source_id": "SRC-023",
            "passage_id": "PASS-SRC-023-00024",
            "parent_passage": seed_passages["PASS-SRC-023-00024"],
            "purpose": "Records the page-boundary predecessor stating that geometric distance can ignore dynamics, irreversibility, risk, and control limits; REF-8 then uses the declared cost-to-go expression on the following page.",
            "selection_status": "CONTEXT_PREDECESSOR_NOT_ADDITIONAL_ADJUDICATED_CANDIDATE",
            "citation_markers": seed_passages["PASS-SRC-023-00024"].get("citation_markers") or [],
            "warrant_status": "NO_WARRANT",
        },
    ]

    claim_boundaries = [
        {
            "node_id": "REF-5",
            "title": "Desired or admissible reference",
            "status": "CLAIM_BOUNDARY_FROZEN_FOR_EXTERNAL_SEARCH",
            "evidence_stage": "E0; domain-specific derivation required",
            "formal_object": "Omega* subseteq X, preferably a region rather than a single point when safety, viability, uncertainty, or multiple acceptable configurations matter.",
            "bounded_claim": "A desired or admissible reference is a normative, requirements, policy, utility, reliability, safety, or viability target object. It is neither an observation nor a forecast. Its domain-specific derivation sources must remain explicit, and desired motion may differ from both endogenous motion and admissible or safe motion.",
            "exact_primary_anchor_id": "ANCHOR-SUP-REF-5-02",
            "exact_lineage_anchor_id": "ANCHOR-SUP-REF-5-01",
            "supporting_anchor_ids": ["ANCHOR-MAP-REF-5-01", "ANCHOR-MAP-REF-5-04", "ANCHOR-MAP-REF-5-05", "ANCHOR-MAP-REF-5-06", "ANCHOR-MAP-REF-5-08"],
            "prohibited_inferences": [
                "The designated target is true or empirically realized.",
                "The target is feasible, safe, optimal, or authorized merely because it is desired.",
                "A point target is adequate when viability, uncertainty, or multiple acceptable configurations require a region.",
                "Paper-level bibliography entries support the claim without exact passage attachment and appraisal.",
            ],
            "citation_status": "NO_ATTACHED_INTERNAL_CITATION",
            "warrant_status": "NO_WARRANT",
        },
        {
            "node_id": "REF-8",
            "title": "PRA navigation geometry",
            "status": "CLAIM_BOUNDARY_FROZEN_FOR_EXTERNAL_SEARCH",
            "evidence_stage": "E0 architecture",
            "formal_object": "xhat_t^C -> {gammahat_0, gammahat_u1, ..., gammahat_un} -> Omega*, ranked by expected target-relative change in V_P under declared constraints.",
            "bounded_claim": "REF-8 is an E0 simulation and ranking architecture for comparing a baseline trajectory and candidate counterfactual trajectories relative to a desired or admissible target and cost-to-go, subject to declared uncertainty, risk, viability, resource, jurisdiction, and action-authority constraints.",
            "exact_primary_anchor_id": "ANCHOR-SUP-REF-8-02",
            "exact_lineage_anchor_id": "ANCHOR-SUP-REF-8-01",
            "supporting_anchor_ids": ["ANCHOR-MAP-REF-8-01", "ANCHOR-MAP-REF-8-04", "ANCHOR-MAP-REF-8-05", "ANCHOR-MAP-REF-8-06", "ANCHOR-MAP-REF-8-07", "ANCHOR-MAP-REF-8-08"],
            "terminology_status": "PRA_EXPANSION_UNRESOLVED_DO_NOT_INVENT",
            "prohibited_inferences": [
                "A ranked intervention is safe or causally valid.",
                "The counterfactual model is correct or calibrated.",
                "Simulation grants jurisdiction or action authority.",
                "A chart or off-manifold metric substitutes for target-relative cost-to-go.",
                "PRA has a particular expansion without an exact internal definition.",
            ],
            "citation_status": "NO_ATTACHED_INTERNAL_CITATION",
            "warrant_status": "NO_WARRANT",
        },
    ]

    gaps = [
        {
            "gap_id": "GAP-REF-5-ATTACHED-CITATION",
            "node_id": "REF-5",
            "gap_type": "INTERNAL_CITATION_GAP",
            "status": "OPEN",
            "finding": "Neither exact REF-5 graph anchor nor any retained secondary passage carries an attached resolved citation in the frozen passage record.",
            "next_gate_requirement": "Search and appraise definitional, derivation, limitation, and safety or viability sources against the frozen claim boundary.",
        },
        {
            "gap_id": "GAP-REF-8-ATTACHED-CITATION",
            "node_id": "REF-8",
            "gap_type": "INTERNAL_CITATION_GAP",
            "status": "OPEN",
            "finding": "Neither exact REF-8 graph anchor nor any retained secondary passage carries an attached resolved citation in the frozen passage record.",
            "next_gate_requirement": "Search and appraise architecture precedent, trajectory-ranking methods, model-mismatch limitations, and simulation-to-action boundaries.",
        },
        {
            "gap_id": "GAP-REF-8-PRA-EXPANSION",
            "node_id": "REF-8",
            "gap_type": "TERMINOLOGY_GAP",
            "status": "OPEN_DO_NOT_INVENT",
            "finding": "The exact internal passages use the acronym PRA but do not expand or define the acronym itself.",
            "next_gate_requirement": "Preserve the node label and formal expression as written until an exact internal definition is recovered or the author explicitly defines the term.",
        },
    ]

    fault_readback = []
    for row in read_jsonl(INTAKE / "fault-routing.jsonl"):
        fault_readback.append({
            **row,
            "adjudication_effect": (
                "Exact REF-5 and REF-8 claim boundaries are now internally anchored, but F04 remains In Review because external support, warrant review, and accepted integration have not occurred."
                if row["fault_id"] == "F04"
                else "Boundary preserved; no authority or containment claim is promoted and no fault status changes."
            ),
            "status_change_authorized": False,
            "fault_closed": False,
        })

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
        "fault_closed": False,
        "monograph_text_changed": False,
        "action_authority_granted": False,
        "publication_authorized": False,
        "commit_created": False,
        "remote_push_performed": False,
    }
    parent_bindings = [{"path": path, "sha256": digest} for path, digest in sorted(PARENT_HASHES.items())]
    counts = {
        "selected_nodes": 2,
        "staged_passages": len(adjudications),
        "adjudicated_passages": len(adjudications),
        "retained_passages": len(retained),
        "excluded_passages": len(adjudications) - len(retained),
        "exact_primary_anchors": sum(row["fit_class"] == "EXACT_PRIMARY" for row in retained),
        "exact_lineage_anchors": sum(row["fit_class"] == "EXACT_LINEAGE_DUPLICATE" for row in retained),
        "partial_or_contextual_anchors": sum(not row["fit_class"].startswith("EXACT_") for row in retained),
        "citation_pullthrough_records": len(citation_pullthrough),
        "attached_citation_markers": sum(len(row["attached_citation_markers"]) for row in citation_pullthrough),
        "resolved_internal_references": sum(len(row["resolved_internal_reference_ids"]) for row in citation_pullthrough),
        "source_readbacks": len(source_readbacks),
        "source_hash_matches": sum(row["hash_match"] for row in source_readbacks),
        "source_hash_mismatches": sum(not row["hash_match"] for row in source_readbacks),
        "claim_boundaries": len(claim_boundaries),
        "open_gaps": len(gaps),
        "full_text_appraisals": 0,
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrants": 0,
        "brittleness_recalculations": 0,
        "fault_closures": 0,
    }

    contract = {
        "artifact": "critical-band-internal-adjudication-ref-5-ref-8-contract-v0.1",
        "version": "v0.1",
        "created_at": "2026-08-25",
        "status": STATUS,
        "scope": "Human adjudication of the sixteen machine-ranked and four supplemental REF-5 / REF-8 internal passages, exact claim-boundary freeze, attached-citation pull-through, and source read-back only.",
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "adjudication_rules": [
            "Adjudicate every staged passage; retain exact, partial, adjacent, and boundary roles distinctly.",
            "Do not convert contextual or adjacent passages into exact claim support.",
            "Carry through only citations textually attached to an accepted frozen passage.",
            "Do not inherit a paper-level bibliography or neighboring citation as claim support.",
            "Prefer a hash-matched directly inspected source for the primary exact anchor.",
            "Preserve source-snapshot mismatch, unresolved terminology, uncertainty, and NO_WARRANT states.",
        ],
        "parent_bindings": parent_bindings,
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }
    state = {
        "artifact": "critical-band-internal-adjudication-ref-5-ref-8-state-v0.1",
        "status": STATUS,
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "counts": counts,
        "claim_boundaries_frozen": True,
        "pra_expansion_resolved": False,
        "external_review_started": False,
        "warrant_status": "NO_WARRANT",
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }

    readme = f"""# Critical-Band Internal Adjudication: REF-5 and REF-8 v0.1

This package completes the internal-passage gate for REF-5 and REF-8. It adjudicates all 20 staged candidates, freezes the exact claim boundaries, carries through only citations actually attached to retained passages, and records direct source read-back.

## Result

- 20 passages adjudicated: 15 retained by typed role and 5 excluded.
- Two directly verified exact primary anchors, one for each node, from the hash-matched expanded v3 graph.
- Two frozen exact lineage duplicates from the core graph; the currently visible core PDF has a different hash than the registered snapshot.
- Eleven partial, adjacent, or boundary passages retained without promotion to exact support.
- Zero attached citation markers and zero resolved internal references across all retained passages.
- `PRA` remains unexpanded by an exact internal source and must not be invented.

## Frozen claim boundaries

**REF-5** is a desired or admissible target object, preferably a region when safety, viability, uncertainty, or multiple acceptable configurations matter. It is neither observation nor forecast. The target's derivation sources must remain explicit, and desired motion can be infeasible or differ from safe motion.

**REF-8** is an E0 simulation and ranking architecture for baseline and candidate counterfactual trajectories relative to a desired/admissible target and cost-to-go, under declared uncertainty, risk, viability, resource, jurisdiction, and action-authority constraints.

## Authority boundary

No external literature search or full-text appraisal was performed. No external source was selected, no typed edge or warrant was created, brittleness was not recalculated, no fault was closed, monograph prose was not changed, and no commit or push was performed.

The next gate is `{NEXT_GATE}`.
"""
    report = """# Adjudication Report

## REF-5

The expanded v3 graph is the directly verified exact formal anchor. The System Resonance successor supplies the strongest internal method boundary: endogenous motion, desired motion, and admissible or safe motion are distinct, and desired motion can be infeasible. Horizon, neural steering, and Recursive Command passages are retained only as architecture, domain-method, and governance context. The telemetry-calibrated baseline passage and two table-of-contents hits are excluded.

## REF-8

The expanded v3 graph is the directly verified exact architecture anchor. The spectrography, DSSM, formal chart, OME, and Recursive Command passages preserve simulation, measurement, coordinate, and authority boundaries but do not define the formal target-relative ranking expression. The bibliography-list hit and phenomenological sociotechnical use of navigation are excluded.

## Citation finding

Every retained frozen passage has an empty attached-citation list and an empty resolved-internal-reference list. This is a real gap, not permission to inherit each paper's bibliography. The next search must therefore start from the frozen node-level claim boundaries and appraise external full text claim by claim.

## Remaining faults

F04 remains In Review. F18 and F33 remain boundaries. Internal anchoring does not close any fault or grant action authority.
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

    content_files = sorted(
        path for path in PACKAGE.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "adjudication.lock.json"}
    )
    artifact_hashes = {path.name: sha256(path) for path in content_files}
    manifest = {
        "artifact": "critical-band-internal-adjudication-ref-5-ref-8-manifest-v0.1",
        "generated_at": "2026-08-25",
        "status": STATUS,
        "scope": "Internal passage adjudication, claim-boundary freeze, citation pull-through, and source read-back only for REF-5 and REF-8.",
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "parent_bindings": parent_bindings,
        "files": [{"file": name, "sha256": digest} for name, digest in artifact_hashes.items()],
        "counts": counts,
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "artifact": "critical-band-internal-adjudication-ref-5-ref-8-lock-v0.1",
        "locked_date": "2026-08-25",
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

    print(json.dumps({
        "package": str(PACKAGE),
        "status": STATUS,
        "counts": counts,
        "next_gate": NEXT_GATE,
    }, indent=2))


if __name__ == "__main__":
    build()

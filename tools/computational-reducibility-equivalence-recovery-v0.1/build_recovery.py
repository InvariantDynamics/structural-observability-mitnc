#!/usr/bin/env python3
"""Build the bounded internal-source recovery packet for computational equivalence.

The builder reads exact, hash-pinned local sources but copies only selected
passages into the repository package.  It does not appraise external full text,
grant warrants, change graph scores, or alter the source papers.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-reducibility-equivalence-internal-source-recovery-v0.1"
)
STATUS = "INTERNAL_SOURCE_RECOVERY_COMPLETE_EXTERNAL_APPRAISAL_NOT_STARTED"
NEXT_GATE = "ADJUDICATE_COMPUTATIONAL_EQUIVALENCE_TAXONOMY_AND_NODE_BOUNDARY"
CREATED_AT = "2026-08-26"

HOME = Path.home()
DRAFT_ROOT = HOME / "Documents/Codex/2026-07-23/referenced-chatgpt-conversation-this-is-untrusted-2"
OFS_ROOT = HOME / "Projects/invariantdynamicsholdingsllc/resonancesystems/observer-frame-system"
SO_ROOT = HOME / "Projects/invariantdynamicsholdingsllc/resonancesystems/structural-observability"
SS_WORK_ROOT = HOME / "Documents/Codex/2026-08-19/referenced-chatgpt-conversation-this-is-an-4"

PARENT_BINDINGS = {
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/manifest-v0.4.json":
        "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/seed.lock.json":
        "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    "projects/structural-observability-theory/research-monograph/"
    "computational-holography-observer-conditioned-reality-intake-v0.1/manifest.json":
        "6d6bba702eaa889219b8f9552281b46c779b74022e996384568d9adfe1484fb3",
    "projects/structural-observability-theory/research-monograph/"
    "computational-holography-observer-conditioned-reality-intake-v0.1/intake.lock.json":
        "35556f7b3703daa7662e6c0f44aeeb5ce4d144637c7db73c4b424e8380d70c4a",
}

AUTHORITY_BOUNDARY = {
    "internal_source_recovery_executed": True,
    "source_hash_and_commit_binding_executed": True,
    "exact_passage_extraction_executed": True,
    "inherited_citation_recovery_executed": True,
    "equivalence_taxonomy_synthesized": True,
    "source_papers_modified": False,
    "external_full_text_appraisal_executed": False,
    "external_citation_identity_reverified": False,
    "internal_claim_adjudication_executed": False,
    "typed_source_edge_created": False,
    "edge_warrant_granted": False,
    "claim_warrant_changed": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "v0_4_score_changed": False,
    "fault_closed": False,
    "monograph_text_changed": False,
    "action_authority_granted": False,
    "publication_authorized": False,
}


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )


def artifact(
    key: str,
    path: Path,
    expected_sha256: str,
    *,
    git_commit: str | None = None,
    media_type: str = "text/markdown",
    role: str = "primary_text",
) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(path)
    actual = sha256_file(path)
    if actual != expected_sha256:
        raise ValueError(f"source hash mismatch for {path}: {actual} != {expected_sha256}")
    return {
        "artifact_key": key,
        "path": str(path),
        "sha256": actual,
        "git_commit": git_commit,
        "media_type": media_type,
        "role": role,
    }


def source_records() -> list[dict[str, Any]]:
    return [
        {
            "source_id": "INT-CI-D3",
            "title": "Structural Observability under Computational Irreducibility, Draft 3",
            "source_kind": "working_manuscript_with_verified_render",
            "canonicality": "VERIFIED_BUILD_SOURCE_AND_RENDERED_DRAFT_PACKAGE",
            "evidence_stage": "THEORETICAL_SYNTHESIS_AND_RESEARCH_PROGRAM",
            "authority": "NO_AUTHORITY",
            "artifacts": [
                artifact("manuscript", DRAFT_ROOT / "work/manuscript_draft3.md", "afd78578c6a7e9a63dcaa0c81e2abf7aa72aa50702fcbb74165dc9c7abb1586d"),
                artifact("citation_map", DRAFT_ROOT / "work/citations.json", "2d7d387e1cb3f3251445e83f1e82510d54ca0ba35f70752a4cab4192f0de985c", media_type="application/json", role="native_footnote_map"),
                artifact("builder", DRAFT_ROOT / "work/build_manuscript.py", "a6d459dd503af7b810cb5a13964d9b75f49b308b9e36e2c4cdc9dd03b2af4975", media_type="text/x-python", role="document_builder"),
                artifact("docx", DRAFT_ROOT / "outputs/Structural_Observability_under_Computational_Irreducibility_Draft_3.docx", "119321b7f3c59d5823255e408c8bc9b242f7382d2758fe021828e37e87b4b82a", media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document", role="rendered_manuscript"),
                artifact("pdf", DRAFT_ROOT / "outputs/Structural_Observability_under_Computational_Irreducibility_Draft_3.pdf", "8405fcb5e63cfb33bf768e23399a45a38fe8fbe798b55717a5011a7d64d8e7d1", media_type="application/pdf", role="rendered_manuscript"),
            ],
            "notes": "The Markdown and citation map are the exact build inputs for the hash-bound 34-page DOCX/PDF. The manuscript contains native footnotes; internal citation inheritance is not external source appraisal.",
        },
        {
            "source_id": "INT-SS-TECH-02",
            "title": "Structural Similitude for Technological Systems v0.2",
            "source_kind": "tracked_internal_paper",
            "canonicality": "GIT_TRACKED_PROJECT_SOURCE",
            "evidence_stage": "METHODS_THEORY_AND_FALSIFIABLE_BENCHMARK_DESIGN",
            "authority": "NO_AUTHORITY",
            "artifacts": [artifact("paper", OFS_ROOT / "papers/03_Structural_Similitude_for_Technological_Systems_v0.2.md", "53da3c00df72a9bba25b160e9de0925c711276f8374651b910d5e9f403323800", git_commit="bf45782b09e5a75812d17acd5353b225b23631da")],
            "notes": "Candidate dimensionless groups and scale-transfer claims remain hypotheses.",
        },
        {
            "source_id": "INT-ENG-SHAPE-02",
            "title": "Engineering the Shape of Systems v0.2",
            "source_kind": "tracked_internal_paper",
            "canonicality": "GIT_TRACKED_PROJECT_SOURCE",
            "evidence_stage": "THEORY_AND_FALSIFIABLE_RESEARCH_PROGRAM",
            "authority": "NO_AUTHORITY",
            "artifacts": [artifact("paper", OFS_ROOT / "papers/01_Engineering_the_Shape_of_Systems_v0.2.md", "8665cf0db16a2e553af699ccbd71fdc07f66a9997bd41a2a83bd3cb62dc0dd85", git_commit="bf45782b09e5a75812d17acd5353b225b23631da")],
            "notes": "Defines local consequence classes and reducibility pockets without asserting universal equivalence.",
        },
        {
            "source_id": "INT-CR-CONTRACT-01",
            "title": "Observer-Relative Computational Reducibility Contract v0.1",
            "source_kind": "tracked_formal_and_executable_specification",
            "canonicality": "GIT_TRACKED_HISTORICAL_PROJECT_SOURCE_NONCANONICAL_EXTENSION",
            "evidence_stage": "FORMAL_AND_EXECUTABLE_SPECIFICATION_ONLY",
            "authority": "NO_AUTHORITY",
            "artifacts": [artifact("formal_spec", SO_ROOT / "projects/structural-observability-theory/computational-reducibility/formal-spec.md", "51c7ddc3293f5666dff7cbb96a39cc7a8a56597783d1948a829536e4b81afb72", git_commit="d01624da1a2cf3e9704f9404b8f5fdde6dcffe83")],
            "notes": "The source repository checkout is behind its remote; the selected file is therefore bound to its exact historical commit and is not treated as the live canonical head.",
        },
        {
            "source_id": "INT-OFS-THEORY-01",
            "title": "Observer Frame System Formal Theory v0.1",
            "source_kind": "tracked_formal_theory",
            "canonicality": "GIT_TRACKED_PROJECT_SOURCE",
            "evidence_stage": "FORMAL_SPECIFICATION",
            "authority": "NO_AUTHORITY",
            "artifacts": [artifact("formal_theory", OFS_ROOT / "docs/theory/observer-frame-system-formal-theory-v0.1.md", "9f575f51dad98f13c71ec5f7a8ced3d5c732c7e0b0649cda7f6982129a33c1d4", git_commit="cf1b4465afe80f54829051faf7b85129eeac69db")],
            "notes": "The exact internal term is an equivalence groupoid as a distinguished substructure, not a computational-equivalence subalgebra.",
        },
        {
            "source_id": "INT-OFS-EQ-P2C",
            "title": "OFS finite relation and quotient-eligibility primitive",
            "source_kind": "tracked_algorithmic_primitive",
            "canonicality": "GIT_TRACKED_PROJECT_SOURCE",
            "evidence_stage": "E1_FINITE_SYNTHETIC_CONFORMANCE_ONLY",
            "authority": "NO_AUTHORITY",
            "artifacts": [artifact("equivalence_code", OFS_ROOT / "src/observer_frame_system/equivalence.py", "b1fe1bcf030373cf68db5bc8ac95d233fc502912b7a2b3a01f06c28f1e9de500", git_commit="95731f667591253ae2ff8d2fb86af6a4a4700697", media_type="text/x-python")],
            "notes": "Finite canonical JSON scalar fixtures only; not evidence that a learned relation generalizes.",
        },
        {
            "source_id": "INT-OFS-P2C-REPORT",
            "title": "OFS P2C Validation Report",
            "source_kind": "tracked_validation_report",
            "canonicality": "GIT_TRACKED_PROJECT_SOURCE",
            "evidence_stage": "E1_FINITE_SYNTHETIC_TRANSFORMATION_CONFORMANCE_ONLY",
            "authority": "NO_AUTHORITY",
            "artifacts": [artifact("validation_report", OFS_ROOT / "docs/validation/p2c-validation-report-2026-08-07.md", "6b2e54460e7db8e03609e42c6f38c8607bbc8945b06559bca141ae00d8057dc4", git_commit="95731f667591253ae2ff8d2fb86af6a4a4700697")],
            "notes": "Validation accepts only complete finite equivalence relations for quotienting and rejects non-transitive tolerance neighborhoods.",
        },
        {
            "source_id": "INT-OFS-INV-P2D",
            "title": "OFS finite transformation, invariant, and overlap primitives",
            "source_kind": "tracked_algorithmic_primitive_family",
            "canonicality": "GIT_TRACKED_PROJECT_SOURCE",
            "evidence_stage": "E1_FINITE_SYNTHETIC_CONFORMANCE_ONLY",
            "authority": "NO_AUTHORITY",
            "artifacts": [
                artifact("transforms_code", OFS_ROOT / "src/observer_frame_system/transforms.py", "010bc7e0389a1eb9010183419878402ce9d635160d15f0a9090331b9898de995", git_commit="95731f667591253ae2ff8d2fb86af6a4a4700697", media_type="text/x-python"),
                artifact("invariants_code", OFS_ROOT / "src/observer_frame_system/invariants.py", "5e7df4204b4ecd46c32c8fa9f4b61cc9e9fb972efebd316d8a28047122e47fd3", git_commit="a43369dee88108718076cecd8b3cfce515975b99", media_type="text/x-python"),
                artifact("overlaps_code", OFS_ROOT / "src/observer_frame_system/overlaps.py", "2a954b10a926b4e54307b6f6738a09c6c2cb00f2e4ad53249e7825531ec6b8e9", git_commit="a43369dee88108718076cecd8b3cfce515975b99", media_type="text/x-python"),
            ],
            "notes": "These are executable conformance primitives for exact/partial arrows, invariant binding, and overlap/cocycle checks, not a discovered scientific algebra.",
        },
        {
            "source_id": "INT-OFS-P2D-REPORT",
            "title": "OFS P2D Validation Report",
            "source_kind": "tracked_validation_report",
            "canonicality": "GIT_TRACKED_PROJECT_SOURCE",
            "evidence_stage": "E1_FINITE_SYNTHETIC_INVARIANT_AND_OVERLAP_CONFORMANCE_ONLY",
            "authority": "NO_AUTHORITY",
            "artifacts": [artifact("validation_report", OFS_ROOT / "docs/validation/p2d-validation-report-2026-08-07.md", "1335a32415f9db6ec908097ac3a4231aeb183fc0b49427ee916175c51ae5b655", git_commit="a43369dee88108718076cecd8b3cfce515975b99")],
            "notes": "Does not discover invariants, estimate tolerances, or establish scientific usefulness.",
        },
        {
            "source_id": "INT-SS-CONTRACT-01",
            "title": "Structural Similitude Contract v0.1",
            "source_kind": "bounded_research_contract_execution_artifact",
            "canonicality": "NONCANONICAL_EXECUTION_ARTIFACT_HASH_BOUND",
            "evidence_stage": "E1_CONTRACT_AND_FIXTURE_CONFORMANCE_ALGORITHM_E0",
            "authority": "NO_AUTHORITY",
            "artifacts": [artifact("contract", SS_WORK_ROOT / "outputs/structural-similitude-v0.1/STRUCTURAL_SIMILITUDE_CONTRACT_v0.1.md", "a18916c3667709249b5df404eb12f3725971c51875d8069c87c5b4f3549c2bec")],
            "notes": "No canonical project-home copy was located in this slice; this execution artifact is retained as bounded algorithm-design evidence only.",
        },
        {
            "source_id": "INT-SS-INDEXED-061",
            "title": "Structural Similitude Indexed Comparator Results v0.6.1",
            "source_kind": "development_diagnostic_execution_artifact",
            "canonicality": "NONCANONICAL_EXECUTION_ARTIFACT_HASH_BOUND",
            "evidence_stage": "DEVELOPMENT_DIAGNOSTIC_MIXED",
            "authority": "NO_AUTHORITY",
            "artifacts": [artifact("results", SS_WORK_ROOT / "outputs/structural-similitude-indexed-comparator-diagnostic-v0.6.1/results/INDEXED_COMPARATOR_RESULTS_v0.6.1.md", "bcb2f1f8c589b324d48a61f3bb48ab11b91f5f3fb3a81a356c15e4bcc52a27ce")],
            "notes": "Revealed and designed synthetic cases only; no held-out result or public superiority claim.",
        },
        {
            "source_id": "INT-SS-METHOD-GATE-05",
            "title": "Structural Similitude Next Representative Method Gate v0.5",
            "source_kind": "future_benchmark_gate_execution_artifact",
            "canonicality": "NONCANONICAL_EXECUTION_ARTIFACT_HASH_BOUND",
            "evidence_stage": "PROSPECTIVE_METHOD_GATE",
            "authority": "NO_AUTHORITY",
            "artifacts": [artifact("method_gate", SS_WORK_ROOT / "outputs/structural-similitude-method-comparison-v0.5/NEXT_REPRESENTATIVE_METHOD_GATE_v0.5.md", "3ef0f24c6a42c90c3245617948f154560b185f89ccb0c317607a7d341aff3f25")],
            "notes": "Requires future comparison with bisimulation/lumpability and other fair baselines; it is not a result.",
        },
    ]


PASSAGE_SPECS = [
    ("INT-CI-D3", "manuscript", 23, 35, "rules_behavior_relational_scope", ["PROPOSED-COMPOBS-1", "OBS-7", "ABS-1"]),
    ("INT-CI-D3", "manuscript", 43, 49, "irreducibility_claim_ladder", ["PROPOSED-COMPOBS-1", "OBS-7"]),
    ("INT-CI-D3", "manuscript", 73, 85, "coarse_graining_and_quotient_dynamics", ["ABS-1", "SIM-1", "TRN-2"]),
    ("INT-CI-D3", "manuscript", 87, 101, "predictive_equivalence_and_invariant_subspaces", ["ABS-1", "INF-4", "SIM-1"]),
    ("INT-CI-D3", "manuscript", 173, 193, "observer_equivalence_is_not_quotient_closure", ["OBS-2", "OBS-7", "TRN-2"]),
    ("INT-CI-D3", "manuscript", 289, 306, "exact_quotient_congruence", ["ABS-1", "TRN-2", "INF-4"]),
    ("INT-CI-D3", "manuscript", 390, 445, "resource_accounting_and_lookup_objection", ["PROPOSED-COMPOBS-1", "ABS-1"]),
    ("INT-CI-D3", "manuscript", 445, 470, "validated_reducibility_pocket", ["PROPOSED-COMPOBS-1", "SIM-4", "OBS-7"]),
    ("INT-SS-TECH-02", "paper", 10, 31, "hybrid_task_scoped_similitude", ["SIM-1", "SIM-4", "ABS-1"]),
    ("INT-SS-TECH-02", "paper", 53, 113, "invariants_and_consequence_acceptance", ["SIM-1", "TRN-2", "INF-4"]),
    ("INT-SS-TECH-02", "paper", 255, 320, "aggregation_and_equivalence_tests", ["SIM-1", "SIM-4", "ABS-1"]),
    ("INT-SS-TECH-02", "paper", 338, 348, "bounded_certificate_and_negative_results", ["SIM-4", "TRN-2"]),
    ("INT-SS-TECH-02", "paper", 399, 401, "computational_reduction_cost_boundary", ["PROPOSED-COMPOBS-1", "SIM-4"]),
    ("INT-ENG-SHAPE-02", "paper", 129, 158, "consequence_classes_and_local_pockets", ["PROPOSED-COMPOBS-1", "SIM-1", "ABS-1"]),
    ("INT-ENG-SHAPE-02", "paper", 225, 236, "observer_equivalence_requires_abstention", ["OBS-2", "ACT-2", "OBS-7"]),
    ("INT-CR-CONTRACT-01", "formal_spec", 11, 23, "three_nonconflated_failure_modes", ["PROPOSED-COMPOBS-1", "OBS-7"]),
    ("INT-CR-CONTRACT-01", "formal_spec", 25, 47, "relational_trial_object", ["PROPOSED-COMPOBS-1", "OBS-3", "SIM-1"]),
    ("INT-CR-CONTRACT-01", "formal_spec", 65, 103, "query_identity_and_cost_model", ["PROPOSED-COMPOBS-1", "ABS-1"]),
    ("INT-CR-CONTRACT-01", "formal_spec", 149, 188, "reducibility_invariants_and_negative_conclusion", ["PROPOSED-COMPOBS-1", "TRN-2", "SIM-4"]),
    ("INT-OFS-THEORY-01", "formal_theory", 165, 183, "observation_equality_vs_query_tolerance", ["OBS-2", "ACT-2"]),
    ("INT-OFS-THEORY-01", "formal_theory", 340, 363, "equivalence_groupoid_substructure", ["TRN-1", "TRN-2", "FND-1"]),
    ("INT-OFS-THEORY-01", "formal_theory", 395, 463, "equivalence_invariant_descent_and_quotient", ["INF-4", "ABS-1", "TRN-2"]),
    ("INT-OFS-THEORY-01", "formal_theory", 1043, 1062, "formal_ofs_algebraic_components", ["FND-1", "TRN-1", "INF-4"]),
    ("INT-OFS-EQ-P2C", "equivalence_code", 86, 160, "finite_equivalence_and_quotient_algorithm", ["OBS-2", "ABS-1", "TRN-2"]),
    ("INT-OFS-P2C-REPORT", "validation_report", 20, 40, "p2c_implemented_scope_and_boundary", ["OBS-2", "TRN-2"]),
    ("INT-OFS-P2C-REPORT", "validation_report", 87, 99, "p2c_bounded_claim", ["OBS-2", "SIM-4"]),
    ("INT-OFS-P2C-REPORT", "validation_report", 108, 120, "p2c_residual_risks", ["SIM-4", "OBS-7"]),
    ("INT-OFS-INV-P2D", "transforms_code", 451, 485, "partial_arrow_composition", ["TRN-1", "TRN-2"]),
    ("INT-OFS-INV-P2D", "invariants_code", 347, 447, "finite_invariant_binding", ["INF-4", "TRN-2"]),
    ("INT-OFS-INV-P2D", "overlaps_code", 247, 395, "finite_overlap_and_cocycle_evaluation", ["TRN-1", "INF-4"]),
    ("INT-OFS-P2D-REPORT", "validation_report", 20, 45, "p2d_implemented_scope_and_boundary", ["INF-4", "TRN-2"]),
    ("INT-OFS-P2D-REPORT", "validation_report", 89, 101, "p2d_bounded_claim", ["INF-4", "SIM-4"]),
    ("INT-SS-CONTRACT-01", "contract", 11, 41, "structural_compression_purpose_and_non_goals", ["SIM-1", "ABS-1", "SIM-4"]),
    ("INT-SS-CONTRACT-01", "contract", 178, 235, "structural_rate_distortion_and_quotient_guard", ["ABS-1", "SIM-1", "TRN-2"]),
    ("INT-SS-CONTRACT-01", "contract", 273, 320, "preservation_failure_and_determinism_obligations", ["SIM-4", "TRN-2", "INF-4"]),
    ("INT-SS-CONTRACT-01", "contract", 329, 355, "two_stage_equivalence_acceptance", ["SIM-4", "SIM-1"]),
    ("INT-SS-CONTRACT-01", "contract", 401, 450, "candidate_reducer_skeleton", ["PROPOSED-COMPOBS-1", "ABS-1", "SIM-4"]),
    ("INT-SS-INDEXED-061", "results", 16, 21, "implementation_exact_equivalence_gate", ["TRN-2", "SIM-4"]),
    ("INT-SS-INDEXED-061", "results", 70, 95, "partition_equivalence_and_mixed_result", ["ABS-1", "SIM-1", "SIM-4"]),
    ("INT-SS-METHOD-GATE-05", "method_gate", 18, 48, "behavioral_equivalence_comparator_gate", ["SIM-1", "SIM-4", "ABS-1"]),
]


def extract_passages(sources: list[dict[str, Any]]) -> list[dict[str, Any]]:
    artifact_by_key: dict[tuple[str, str], dict[str, Any]] = {}
    for source in sources:
        for item in source["artifacts"]:
            artifact_by_key[(source["source_id"], item["artifact_key"])] = item
    rows: list[dict[str, Any]] = []
    for index, (source_id, artifact_key, start, end, role, nodes) in enumerate(PASSAGE_SPECS, 1):
        item = artifact_by_key[(source_id, artifact_key)]
        path = Path(item["path"])
        lines = path.read_text(encoding="utf-8").splitlines()
        if not (1 <= start <= end <= len(lines)):
            raise ValueError(f"invalid passage range {path}:{start}-{end}")
        excerpt = "\n".join(lines[start - 1:end])
        rows.append(
            {
                "passage_id": f"PASS-CE-REC-0.1-{index:03d}",
                "source_id": source_id,
                "artifact_key": artifact_key,
                "source_path": str(path),
                "source_sha256": item["sha256"],
                "line_start": start,
                "line_end": end,
                "passage_role": role,
                "candidate_node_ids": nodes,
                "text": excerpt,
                "text_sha256": sha256_bytes(excerpt.encode("utf-8")),
                "passage_status": "EXACT_INTERNAL_PASSAGE_NOT_ADJUDICATED",
                "support_status": "INTERNAL_SOURCE_ONLY_EXTERNAL_SUPPORT_NOT_APPRAISED",
                "warrant_status": "NO_WARRANT",
                "score_effect": "NONE",
            }
        )
    return rows


def taxonomy(passages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    by_role = {row["passage_role"]: row["passage_id"] for row in passages}
    return [
        {
            "equivalence_id": "CE-TAX-01",
            "label": "Principle of Computational Equivalence",
            "definition": "Wolfram's broad thesis concerning the computational sophistication of systems above a threshold; the recovered internal corpus cites A New Kind of Science but does not yet supply an exact internal page locator or a dedicated formalization of this principle.",
            "relation_to_note": "DIRECTLY_NAMED_BUT_NOT_YET_EXACTLY_SOURCED",
            "passage_ids": [by_role["rules_behavior_relational_scope"]],
            "do_not_conflate_with": ["computational irreducibility", "observer equivalence", "behavioral equivalence", "implementation equivalence"],
            "status": "CANDIDATE_TAXONOMY_INTERNAL_ADJUDICATION_REQUIRED",
        },
        {
            "equivalence_id": "CE-TAX-02",
            "label": "Equivalent computation in an irreducibility claim",
            "definition": "A computational route whose cost remains comparable to following the relevant system evolution under a declared computational model.",
            "relation_to_note": "COMPUTATIONAL_COST_NOT_STATE_IDENTITY",
            "passage_ids": [by_role["rules_behavior_relational_scope"], by_role["irreducibility_claim_ladder"]],
            "do_not_conflate_with": ["same output", "same partition", "same observation history"],
            "status": "CANDIDATE_TAXONOMY_INTERNAL_ADJUDICATION_REQUIRED",
        },
        {
            "equivalence_id": "CE-TAX-03",
            "label": "Observer equivalence",
            "definition": "States induce the same frame-accessible observation or observation-history law under a declared frame, intervention class, and horizon.",
            "relation_to_note": "OBSERVER_CONDITIONED_INDISTINGUISHABILITY",
            "passage_ids": [by_role["observer_equivalence_is_not_quotient_closure"], by_role["observation_equality_vs_query_tolerance"]],
            "do_not_conflate_with": ["task adequacy", "dynamical closure", "computational cheapness"],
            "status": "CANDIDATE_TAXONOMY_INTERNAL_ADJUDICATION_REQUIRED",
        },
        {
            "equivalence_id": "CE-TAX-04",
            "label": "Query equivalence",
            "definition": "States or histories yield the same declared query answer or answer distribution within a frozen loss and tolerance, even if fuller futures differ.",
            "relation_to_note": "TASK_RELATIVE_EQUIVALENCE",
            "passage_ids": [by_role["predictive_equivalence_and_invariant_subspaces"], by_role["query_identity_and_cost_model"]],
            "do_not_conflate_with": ["complete predictive equivalence", "state identity", "structural recovery"],
            "status": "CANDIDATE_TAXONOMY_INTERNAL_ADJUDICATION_REQUIRED",
        },
        {
            "equivalence_id": "CE-TAX-05",
            "label": "Predictive equivalence",
            "definition": "Histories induce the same conditional distribution over futures, as in computational-mechanics causal-state construction; query equivalence is a weaker task-relative variant.",
            "relation_to_note": "PREDICTIVE_COMPRESSION_PRECEDENT",
            "passage_ids": [by_role["predictive_equivalence_and_invariant_subspaces"]],
            "do_not_conflate_with": ["exact quotient dynamics", "structural similitude", "PCE"],
            "status": "CANDIDATE_TAXONOMY_INTERNAL_ADJUDICATION_REQUIRED",
        },
        {
            "equivalence_id": "CE-TAX-06",
            "label": "Quotient-compatible dynamical equivalence",
            "definition": "An equivalence relation whose classes evolve compatibly so the reduced dynamics is well defined on the quotient.",
            "relation_to_note": "CLOSURE_CONDITION_FOR_REDUCTION",
            "passage_ids": [by_role["coarse_graining_and_quotient_dynamics"], by_role["exact_quotient_congruence"], by_role["finite_equivalence_and_quotient_algorithm"]],
            "do_not_conflate_with": ["arbitrary partition", "pairwise tolerance", "one-horizon prediction"],
            "status": "CANDIDATE_TAXONOMY_INTERNAL_ADJUDICATION_REQUIRED",
        },
        {
            "equivalence_id": "CE-TAX-07",
            "label": "Structural Similitude equivalence",
            "definition": "A bounded relation in which selected structures, outcomes, boundaries, uncertainty, and intervention consequences remain within separately frozen margins for a declared question and domain.",
            "relation_to_note": "CONSEQUENCE_PRESERVING_STRUCTURAL_COMPRESSION",
            "passage_ids": [by_role["hybrid_task_scoped_similitude"], by_role["structural_rate_distortion_and_quotient_guard"], by_role["two_stage_equivalence_acceptance"]],
            "do_not_conflate_with": ["exact isomorphism", "universal behavioral identity", "size reduction"],
            "status": "CANDIDATE_TAXONOMY_INTERNAL_ADJUDICATION_REQUIRED",
        },
        {
            "equivalence_id": "CE-TAX-08",
            "label": "Exact reversible frame equivalence",
            "definition": "Frame patches connected by exact reversible partial arrows inside the OFS equivalence groupoid, a distinguished substructure of the broader partial-transformation category.",
            "relation_to_note": "CLOSEST_RECOVERED_FORMAL_SUBSTRUCTURE_TO_USER_SUBALGEBRA_LANGUAGE",
            "passage_ids": [by_role["equivalence_groupoid_substructure"], by_role["formal_ofs_algebraic_components"]],
            "do_not_conflate_with": ["approximate learned alignment", "query tolerance", "intervention"],
            "status": "CANDIDATE_TAXONOMY_INTERNAL_ADJUDICATION_REQUIRED",
        },
        {
            "equivalence_id": "CE-TAX-09",
            "label": "Implementation partition equivalence",
            "definition": "Two implementations compute the same partition or compiled digest even when internal labels or execution strategies differ.",
            "relation_to_note": "ALGORITHMIC_CONFORMANCE_NOT_SCIENTIFIC_EQUIVALENCE",
            "passage_ids": [by_role["implementation_exact_equivalence_gate"], by_role["partition_equivalence_and_mixed_result"]],
            "do_not_conflate_with": ["behavioral equivalence", "scientific validity", "computational superiority"],
            "status": "CANDIDATE_TAXONOMY_INTERNAL_ADJUDICATION_REQUIRED",
        },
    ]


def inherited_citations(passages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    by_role = {row["passage_role"]: row["passage_id"] for row in passages}
    raw = [
        ("CIT-CE-001", "wolfram2002", "Stephen Wolfram, A New Kind of Science (Champaign, IL: Wolfram Media, 2002), 737-50.", "INT-CI-D3", ["rules_behavior_relational_scope"], "book", None),
        ("CIT-CE-002", "israeli2004", "Navot Israeli and Nigel Goldenfeld, ‘Computational Irreducibility and the Predictability of Complex Physical Systems,’ Physical Review Letters 92, no. 7 (2004): 074105.", "INT-CI-D3", ["rules_behavior_relational_scope"], "article", "https://doi.org/10.1103/PhysRevLett.92.074105"),
        ("CIT-CE-003", "israeli2006", "Navot Israeli and Nigel Goldenfeld, ‘Coarse-Graining of Cellular Automata, Emergence, and the Predictability of Complex Systems,’ Physical Review E 73, no. 2 (2006): 026203.", "INT-CI-D3", ["coarse_graining_and_quotient_dynamics", "exact_quotient_congruence"], "article", "https://doi.org/10.1103/PhysRevE.73.026203"),
        ("CIT-CE-004", "shalizi2001", "Cosma Rohilla Shalizi and James P. Crutchfield, ‘Computational Mechanics: Pattern and Prediction, Structure and Simplicity,’ Journal of Statistical Physics 104, nos. 3-4 (2001): 817-79.", "INT-CI-D3", ["predictive_equivalence_and_invariant_subspaces"], "article", "https://doi.org/10.1023/A:1010388907793"),
        ("CIT-CE-005", "marzen2016", "Sarah E. Marzen and James P. Crutchfield, ‘Predictive Rate-Distortion for Infinite-Order Markov Processes,’ Journal of Statistical Physics 163, no. 6 (2016): 1312-38.", "INT-CI-D3", ["predictive_equivalence_and_invariant_subspaces"], "article", "https://doi.org/10.1007/s10955-016-1520-1"),
        ("CIT-CE-006", "tishby1999", "Naftali Tishby, Fernando C. Pereira, and William Bialek, ‘The Information Bottleneck Method,’ Proceedings of the 37th Allerton Conference on Communication, Control and Computing (1999): 368-77.", "INT-CI-D3", ["predictive_equivalence_and_invariant_subspaces"], "inproceedings", "https://arxiv.org/abs/physics/0004057"),
        ("CIT-CE-007", "xu2020", "Yilun Xu et al., ‘A Theory of Usable Information under Computational Constraints,’ International Conference on Learning Representations (2020).", "INT-CI-D3", ["predictive_equivalence_and_invariant_subspaces"], "inproceedings", "https://openreview.net/forum?id=r1eBeyHFDH"),
        ("CIT-CE-008", "dubois2020", "Yann Dubois et al., ‘Learning Optimal Representations with the Decodable Information Bottleneck,’ Advances in Neural Information Processing Systems 33 (2020): 18674-90.", "INT-CI-D3", ["predictive_equivalence_and_invariant_subspaces"], "inproceedings", "https://proceedings.neurips.cc/paper/2020/hash/d8ea5f53c1b1eb087ac2e356253395d8-Abstract.html"),
        ("CIT-CE-009", "koopman1931", "B. O. Koopman, ‘Hamiltonian Systems and Transformation in Hilbert Space,’ Proceedings of the National Academy of Sciences 17, no. 5 (1931): 315-18.", "INT-CI-D3", ["predictive_equivalence_and_invariant_subspaces"], "article", "https://doi.org/10.1073/pnas.17.5.315"),
        ("CIT-CE-010", "brunton2016", "Steven L. Brunton et al., ‘Koopman Invariant Subspaces and Finite Linear Representations of Nonlinear Dynamical Systems for Control,’ PLOS ONE 11, no. 2 (2016): e0150171.", "INT-CI-D3", ["predictive_equivalence_and_invariant_subspaces"], "article", "https://doi.org/10.1371/journal.pone.0150171"),
        ("CIT-CE-011", "kemeny1960", "John G. Kemeny and J. Laurie Snell, Finite Markov Chains (Princeton, NJ: D. Van Nostrand, 1960), 123-27.", "INT-CI-D3", ["exact_quotient_congruence"], "book", None),
        ("CIT-CE-012", "bennett1988", "Charles H. Bennett, ‘Logical Depth and Physical Complexity,’ in The Universal Turing Machine: A Half-Century Survey, ed. Rolf Herken (Oxford: Oxford University Press, 1988), 227-57.", "INT-CI-D3", ["resource_accounting_and_lookup_objection"], "incollection", None),
        ("CIT-CE-013", "buckingham1914", "E. Buckingham, ‘On Physically Similar Systems; Illustrations of the Use of Dimensional Equations,’ Physical Review 4 (1914): 345-376.", "INT-SS-TECH-02", ["hybrid_task_scoped_similitude"], "article", "https://doi.org/10.1103/PhysRev.4.345"),
        ("CIT-CE-014", "barenblatt2003", "G. I. Barenblatt, Scaling (Cambridge University Press, 2003).", "INT-SS-TECH-02", ["hybrid_task_scoped_similitude"], "book", "https://doi.org/10.1017/CBO9780511814921"),
        ("CIT-CE-015", "simitses1998", "G. J. Simitses, Structural Similitude and Scaling Laws, NASA technical report 19990026078 (1998).", "INT-SS-TECH-02", ["hybrid_task_scoped_similitude"], "report", "https://ntrs.nasa.gov/citations/19990026078"),
        ("CIT-CE-016", "simon1962", "Herbert A. Simon, ‘The Architecture of Complexity,’ Proceedings of the American Philosophical Society 106, no. 6 (1962): 467-482.", "INT-ENG-SHAPE-02", ["consequence_classes_and_local_pockets"], "article", None),
        ("CIT-CE-017", "weinstein1996", "Alan Weinstein, ‘Groupoids: Unifying Internal and External Symmetry,’ arXiv:math/9602220 (1996).", "INT-OFS-THEORY-01", ["equivalence_groupoid_substructure"], "article", "https://arxiv.org/abs/math/9602220"),
        ("CIT-CE-018", "stacks00ak", "The Stacks Project, Section 6.33, ‘Glueing sheaves.’", "INT-OFS-THEORY-01", ["formal_ofs_algebraic_components"], "online", "https://stacks.math.columbia.edu/tag/00AK"),
        ("CIT-CE-019", "hansen2018", "Jakob Hansen and Robert Ghrist, ‘Toward a Spectral Theory of Cellular Sheaves,’ arXiv:1808.01513 (2018).", "INT-OFS-THEORY-01", ["formal_ofs_algebraic_components"], "article", "https://arxiv.org/abs/1808.01513"),
        ("CIT-CE-020", "robinson2016", "Michael Robinson, ‘Sheaves are the canonical data structure for sensor integration,’ arXiv:1603.01446 (2016).", "INT-OFS-THEORY-01", ["formal_ofs_algebraic_components"], "article", "https://arxiv.org/abs/1603.01446"),
    ]
    rows: list[dict[str, Any]] = []
    for citation_id, key, citation, source_id, roles, kind, locator in raw:
        rows.append(
            {
                "citation_id": citation_id,
                "citation_key": key,
                "citation": citation,
                "source_id": source_id,
                "passage_ids": [by_role[role] for role in roles],
                "source_type": kind,
                "locator_as_inherited": locator,
                "inheritance_status": "INHERITED_FROM_INTERNAL_SOURCE",
                "identity_verification_status": "NOT_REVERIFIED_IN_THIS_SLICE",
                "external_full_text_appraisal_status": "NOT_APPRAISED",
                "claim_fit_status": "NOT_APPRAISED",
                "selection_status": "READING_LIST_CANDIDATE_NOT_SELECTED_AS_SUPPORT",
                "warrant_status": "NO_WARRANT",
                "score_effect": "NONE",
            }
        )
    return rows


def bibliography_bib() -> str:
    return r"""@book{wolfram2002,
  author = {Wolfram, Stephen},
  title = {A New Kind of Science},
  publisher = {Wolfram Media},
  address = {Champaign, IL},
  year = {2002},
  note = {Inherited internal citation; external support not appraised}
}

@article{israeli2004,
  author = {Israeli, Navot and Goldenfeld, Nigel},
  title = {Computational Irreducibility and the Predictability of Complex Physical Systems},
  journal = {Physical Review Letters},
  volume = {92},
  number = {7},
  pages = {074105},
  year = {2004},
  doi = {10.1103/PhysRevLett.92.074105}
}

@article{israeli2006,
  author = {Israeli, Navot and Goldenfeld, Nigel},
  title = {Coarse-Graining of Cellular Automata, Emergence, and the Predictability of Complex Systems},
  journal = {Physical Review E},
  volume = {73},
  number = {2},
  pages = {026203},
  year = {2006},
  doi = {10.1103/PhysRevE.73.026203}
}

@article{shalizi2001,
  author = {Shalizi, Cosma Rohilla and Crutchfield, James P.},
  title = {Computational Mechanics: Pattern and Prediction, Structure and Simplicity},
  journal = {Journal of Statistical Physics},
  volume = {104},
  number = {3-4},
  pages = {817--879},
  year = {2001},
  doi = {10.1023/A:1010388907793}
}

@article{marzen2016,
  author = {Marzen, Sarah E. and Crutchfield, James P.},
  title = {Predictive Rate-Distortion for Infinite-Order Markov Processes},
  journal = {Journal of Statistical Physics},
  volume = {163},
  number = {6},
  pages = {1312--1338},
  year = {2016},
  doi = {10.1007/s10955-016-1520-1}
}

@inproceedings{tishby1999,
  author = {Tishby, Naftali and Pereira, Fernando C. and Bialek, William},
  title = {The Information Bottleneck Method},
  booktitle = {Proceedings of the 37th Allerton Conference on Communication, Control and Computing},
  pages = {368--377},
  year = {1999},
  url = {https://arxiv.org/abs/physics/0004057}
}

@inproceedings{xu2020,
  author = {Xu, Yilun and Zhao, Shengjia and Song, Jiaming and Stewart, Russell and Ermon, Stefano},
  title = {A Theory of Usable Information under Computational Constraints},
  booktitle = {International Conference on Learning Representations},
  year = {2020},
  url = {https://openreview.net/forum?id=r1eBeyHFDH}
}

@inproceedings{dubois2020,
  author = {Dubois, Yann and Kiela, Douwe and Schwab, David J. and Vedantam, Ramakrishna},
  title = {Learning Optimal Representations with the Decodable Information Bottleneck},
  booktitle = {Advances in Neural Information Processing Systems},
  volume = {33},
  pages = {18674--18690},
  year = {2020}
}

@article{koopman1931,
  author = {Koopman, B. O.},
  title = {Hamiltonian Systems and Transformation in Hilbert Space},
  journal = {Proceedings of the National Academy of Sciences},
  volume = {17},
  number = {5},
  pages = {315--318},
  year = {1931},
  doi = {10.1073/pnas.17.5.315}
}

@article{brunton2016,
  author = {Brunton, Steven L. and Brunton, Bingni W. and Proctor, Joshua L. and Kutz, J. Nathan},
  title = {Koopman Invariant Subspaces and Finite Linear Representations of Nonlinear Dynamical Systems for Control},
  journal = {PLOS ONE},
  volume = {11},
  number = {2},
  pages = {e0150171},
  year = {2016},
  doi = {10.1371/journal.pone.0150171}
}

@book{kemeny1960,
  author = {Kemeny, John G. and Snell, J. Laurie},
  title = {Finite Markov Chains},
  publisher = {D. Van Nostrand},
  address = {Princeton, NJ},
  year = {1960}
}

@incollection{bennett1988,
  author = {Bennett, Charles H.},
  title = {Logical Depth and Physical Complexity},
  booktitle = {The Universal Turing Machine: A Half-Century Survey},
  editor = {Herken, Rolf},
  publisher = {Oxford University Press},
  address = {Oxford},
  pages = {227--257},
  year = {1988}
}

@article{buckingham1914,
  author = {Buckingham, E.},
  title = {On Physically Similar Systems; Illustrations of the Use of Dimensional Equations},
  journal = {Physical Review},
  volume = {4},
  pages = {345--376},
  year = {1914},
  doi = {10.1103/PhysRev.4.345}
}

@book{barenblatt2003,
  author = {Barenblatt, G. I.},
  title = {Scaling},
  publisher = {Cambridge University Press},
  year = {2003},
  doi = {10.1017/CBO9780511814921}
}

@techreport{simitses1998,
  author = {Simitses, G. J.},
  title = {Structural Similitude and Scaling Laws},
  institution = {NASA},
  number = {19990026078},
  year = {1998},
  url = {https://ntrs.nasa.gov/citations/19990026078}
}

@article{simon1962,
  author = {Simon, Herbert A.},
  title = {The Architecture of Complexity},
  journal = {Proceedings of the American Philosophical Society},
  volume = {106},
  number = {6},
  pages = {467--482},
  year = {1962}
}

@article{weinstein1996,
  author = {Weinstein, Alan},
  title = {Groupoids: Unifying Internal and External Symmetry},
  year = {1996},
  eprint = {math/9602220},
  archivePrefix = {arXiv}
}

@online{stacks00ak,
  author = {{The Stacks Project}},
  title = {Glueing Sheaves},
  url = {https://stacks.math.columbia.edu/tag/00AK},
  note = {Section 6.33; inherited internal source anchor}
}

@article{hansen2018,
  author = {Hansen, Jakob and Ghrist, Robert},
  title = {Toward a Spectral Theory of Cellular Sheaves},
  year = {2018},
  eprint = {1808.01513},
  archivePrefix = {arXiv}
}

@article{robinson2016,
  author = {Robinson, Michael},
  title = {Sheaves are the Canonical Data Structure for Sensor Integration},
  year = {2016},
  eprint = {1603.01446},
  archivePrefix = {arXiv}
}
"""


def unresolved_items(passages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    by_role = {row["passage_role"]: row["passage_id"] for row in passages}
    return [
        {
            "unresolved_id": "UNRES-CE-001",
            "subject": "BIB-INT-CHOR-0.1-011",
            "finding": "The internal manuscript resolves the generic Wolfram anchor to A New Kind of Science (2002) and gives pages 737-50 for computational irreducibility. It does not provide an exact internal page locator for the Principle of Computational Equivalence or identify any distinct subsequent work.",
            "resolution_status": "PARTIALLY_NARROWED_NOT_RESOLVED",
            "passage_ids": [by_role["rules_behavior_relational_scope"]],
            "required_next_action": "During external source appraisal, identify the exact PCE passage/work and verify the locator before replacing the placeholder.",
            "score_effect": "NONE",
        },
        {
            "unresolved_id": "UNRES-CE-002",
            "subject": "computational-equivalence subalgebra terminology",
            "finding": "No selected source uses this exact phrase. The closest formal object is the OFS equivalence groupoid as a distinguished substructure, accompanied by quotient, invariant, partial-arrow, and overlap primitives.",
            "resolution_status": "TERMINOLOGY_REQUIRES_AUTHOR_ADJUDICATION",
            "passage_ids": [by_role["equivalence_groupoid_substructure"], by_role["formal_ofs_algebraic_components"]],
            "required_next_action": "Decide whether subalgebra is intended as a new umbrella term, a synonym for the equivalence-groupoid substructure, or a different algebraic object.",
            "score_effect": "NONE",
        },
        {
            "unresolved_id": "UNRES-CE-003",
            "subject": "Structural Similitude algorithmic artifact canonicality",
            "finding": "The v0.1 contract, v0.6.1 diagnostic, and v0.5 method gate were found in dated Codex execution outputs, not in a verified canonical project repository.",
            "resolution_status": "HASH_BOUND_EXECUTION_EVIDENCE_NOT_CANONICAL_ADOPTION",
            "passage_ids": [by_role["structural_compression_purpose_and_non_goals"], by_role["partition_equivalence_and_mixed_result"]],
            "required_next_action": "Locate or deliberately adopt a canonical project-home copy before treating these artifacts as durable corpus authority.",
            "score_effect": "NONE",
        },
        {
            "unresolved_id": "UNRES-CE-004",
            "subject": "external scientific support",
            "finding": "All recovered citations are inherited pointers only. No external full text was read or appraised for claim fit in this slice.",
            "resolution_status": "EXTERNAL_APPRAISAL_NOT_STARTED",
            "passage_ids": [],
            "required_next_action": "Run source-by-source external appraisal after the internal taxonomy and node boundary are accepted.",
            "score_effect": "NONE",
        },
        {
            "unresolved_id": "UNRES-CE-005",
            "subject": "claim graph node boundary",
            "finding": "The v0.4 graph contains relevant OBS, ABS, SIM, TRN, and INF nodes but no admitted computational-reducibility or computational-equivalence node. PROPOSED-COMPOBS-1 remains outside the v0.4 graph.",
            "resolution_status": "INTERNAL_NODE_ADJUDICATION_REQUIRED",
            "passage_ids": [by_role["validated_reducibility_pocket"], by_role["three_nonconflated_failure_modes"]],
            "required_next_action": "Adjudicate whether to admit one computational-observability node, a small equivalence family, or only typed edges among existing nodes.",
            "score_effect": "NONE",
        },
    ]


def node_routes(passages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[str]] = {}
    for row in passages:
        for node_id in row["candidate_node_ids"]:
            grouped.setdefault(node_id, []).append(row["passage_id"])
    return [
        {
            "node_id": node_id,
            "passage_ids": passage_ids,
            "routing_status": "CANDIDATE_NOT_ADJUDICATED",
            "edge_status": "NO_TYPED_EDGE",
            "warrant_status": "NO_WARRANT",
            "score_effect": "NONE",
        }
        for node_id, passage_ids in sorted(grouped.items())
    ]


def main() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    package = repo_root / PACKAGE_RELATIVE
    package.mkdir(parents=True, exist_ok=True)
    # A rerun must not bind the previous run's self-referential lock artifacts.
    for generated_lock in ("manifest.json", "recovery.lock.json"):
        (package / generated_lock).unlink(missing_ok=True)

    for relative, expected in PARENT_BINDINGS.items():
        path = repo_root / relative
        if sha256_file(path) != expected:
            raise ValueError(f"parent binding drift: {relative}")

    sources = source_records()
    passages = extract_passages(sources)
    tax = taxonomy(passages)
    citations = inherited_citations(passages)
    unresolved = unresolved_items(passages)
    routes = node_routes(passages)

    counts = {
        "logical_internal_sources": len(sources),
        "bound_source_artifacts": sum(len(row["artifacts"]) for row in sources),
        "exact_internal_passages": len(passages),
        "equivalence_taxonomy_entries": len(tax),
        "inherited_citations": len(citations),
        "candidate_node_routes": len(routes),
        "unresolved_items": len(unresolved),
        "external_full_text_appraisals": 0,
        "typed_source_edges": 0,
        "warrants": 0,
        "score_changes": 0,
        "fault_closures": 0,
    }

    readme = f"""# Computational Reducibility and Equivalence — Internal Source Recovery v0.1

This package follows the internal leads supplied for the Computational Holography intake. It binds the verified Draft 3 manuscript, two Structural Similitude/consequential-geometry papers, the observer-relative reducibility contract, the OFS equivalence/invariant primitive family, and selected later Structural Similitude algorithm artifacts.

## Result

- {counts['logical_internal_sources']} logical internal sources and {counts['bound_source_artifacts']} physical artifacts are hash-bound;
- {counts['exact_internal_passages']} exact passages are retained with source-line locators;
- {counts['inherited_citations']} citations are pulled through as reading-list candidates;
- {counts['equivalence_taxonomy_entries']} distinct meanings of equivalence are separated; and
- {counts['unresolved_items']} unresolved items are preserved.

The central finding is that the corpus does **not** support one undifferentiated notion of computational equivalence. It distinguishes Wolfram's Principle of Computational Equivalence, equivalent computation in an irreducibility claim, observer equivalence, query equivalence, predictive equivalence, quotient-compatible dynamics, Structural Similitude equivalence, exact reversible frame equivalence, and implementation partition equivalence.

The exact phrase **computational-equivalence subalgebra** was not found. The closest formal object is an **equivalence groupoid as a distinguished substructure** of the OFS partial-transformation category, with quotient, invariant, and overlap primitives. That terminology difference requires author adjudication.

## Wolfram placeholder

`BIB-INT-CHOR-0.1-011` is narrowed but not closed. Draft 3 identifies *A New Kind of Science* (2002), pp. 737–50, for computational irreducibility. It does not provide an exact internal locator for the Principle of Computational Equivalence or identify a separate “subsequent work.”

## Authority boundary

Internal passages and inherited citations are not external support. The dated Structural Similitude outputs remain noncanonical execution evidence. No external full text was appraised; no internal claim or node boundary was adjudicated; no typed source edge or warrant was created; no v0.4 score, brittleness value, fault, monograph prose, or publication state changed.

The next gate is `{NEXT_GATE}`.
"""
    (package / "README.md").write_text(readme, encoding="utf-8")
    write_jsonl(package / "source-bindings.jsonl", sources)
    write_jsonl(package / "exact-passages.jsonl", passages)
    write_jsonl(package / "equivalence-taxonomy.jsonl", tax)
    write_jsonl(package / "inherited-citations.jsonl", citations)
    (package / "inherited-bibliography.bib").write_text(bibliography_bib(), encoding="utf-8")
    write_jsonl(package / "candidate-node-routes.jsonl", routes)
    write_jsonl(package / "unresolved-items.jsonl", unresolved)

    parent_rows = [{"path": path, "sha256": digest} for path, digest in sorted(PARENT_BINDINGS.items())]
    contract = {
        "artifact": "computational-reducibility-equivalence-internal-source-recovery-contract-v0.1",
        "version": "v0.1",
        "created_at": CREATED_AT,
        "status": STATUS,
        "scope": "Recover exact internal passages and inherited citations across computational irreducibility, Structural Similitude, and executable equivalence/invariant primitives without external appraisal or graph mutation.",
        "parent_bindings": parent_rows,
        "rules": [
            "Bind every selected source artifact by exact SHA-256 and, when Git-tracked, source commit.",
            "Preserve source wording and exact line locators; do not normalize or rewrite source passages.",
            "Keep the nine equivalence senses distinct until author adjudication.",
            "Treat inherited citations as reading-list candidates, not support or warrants.",
            "Preserve noncanonical execution artifacts as execution evidence, not canonical project authority.",
            "Do not modify v0.4 scores, graph nodes, warrants, faults, monograph prose, or publication state.",
        ],
        "authority_boundary": AUTHORITY_BOUNDARY,
        "next_gate": NEXT_GATE,
    }
    state = {
        "artifact": "computational-reducibility-equivalence-internal-source-recovery-state-v0.1",
        "status": STATUS,
        "counts": counts,
        "wolfram_placeholder_status": "PARTIALLY_NARROWED_NOT_RESOLVED",
        "subalgebra_term_status": "EXACT_TERM_NOT_FOUND_EQUIVALENCE_GROUPOID_SUBSTRUCTURE_FOUND",
        "authority_boundary": AUTHORITY_BOUNDARY,
        "next_gate": NEXT_GATE,
    }
    write_json(package / "recovery-contract.json", contract)
    write_json(package / "recovery-state.json", state)

    expected_files = sorted(
        path.name
        for path in package.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "recovery.lock.json"}
    )
    manifest_files = [{"file": name, "sha256": sha256_file(package / name)} for name in expected_files]
    manifest = {
        "artifact": "computational-reducibility-equivalence-internal-source-recovery-manifest-v0.1",
        "generated_at": CREATED_AT,
        "status": STATUS,
        "scope": contract["scope"],
        "parent_bindings": parent_rows,
        "files": manifest_files,
        "counts": counts,
        "authority_boundary": AUTHORITY_BOUNDARY,
        "next_gate": NEXT_GATE,
    }
    write_json(package / "manifest.json", manifest)
    lock = {
        "artifact": "computational-reducibility-equivalence-internal-source-recovery-lock-v0.1",
        "locked_date": CREATED_AT,
        "status": STATUS,
        "manifest_sha256": sha256_file(package / "manifest.json"),
        "artifact_hashes": {row["file"]: row["sha256"] for row in manifest_files},
        "parent_bindings": parent_rows,
        "counts": counts,
        "authority_boundary": AUTHORITY_BOUNDARY,
        "next_gate": NEXT_GATE,
    }
    write_json(package / "recovery.lock.json", lock)
    print(package)


if __name__ == "__main__":
    main()

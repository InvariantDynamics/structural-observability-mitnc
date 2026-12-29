#!/usr/bin/env python3
"""Build the locked PHF/PBRO/EBC-EBCL typed source-edge review package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = ROOT / "projects/structural-observability-theory/research-monograph"
APPRAISAL = MONOGRAPH / "phf-pbro-ebcl-external-appraisal-v0.1"
SEED_ARTIFACTS = MONOGRAPH / "epistemic-array-evidence-seed-v0.7/artifacts"
PACKAGE = MONOGRAPH / "phf-pbro-ebcl-typed-source-edge-proposals-v0.1"

PACKAGE_ID = "phf-pbro-ebcl-typed-source-edge-proposals-v0.1"
STATUS = "TYPED_SOURCE_EDGE_PROPOSALS_COMPLETE_HUMAN_REVIEW_NOT_STARTED"
NEXT_GATE = "HUMAN_PHF_PBRO_EBCL_TYPED_SOURCE_EDGE_REVIEW_DECISION"

PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/manifest.json":
        "d7dcae50f69047dca93bfab8817d303921b37cf0b0a812ef19dcf6f4782fe525",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/appraisal.lock.json":
        "cd3c943252960919957b2d633fcd5e65f7ab086446c80ed5f936f25856b641a6",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/claim-boundaries-readback.jsonl":
        "2e29fca251b40705a0ddd7a44a17de6ff878401d4f060decb4b8fd5522c1afe0",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/source-registry.jsonl":
        "d039eaafa60da868f632c5e712a4136d6ac0403838fcd6c04a792f09fee995f2",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/full-text-source-appraisals.jsonl":
        "e2fb3a66c83592f182f03d914fd4c334f6c9efa116777a4b7d938f375321a8b9",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/source-excerpts.jsonl":
        "3c7e08cce68356c2328ece9e9314c188917540ad3eb1271960470a9101007015",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/deduplication-map.jsonl":
        "fac043f503ab33e5cfc241b9b7640fde5e2732079aef6bbbb2f4f4d273e60b9c",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/reading-list.jsonl":
        "691bd978db081af243531c21fb229f1ea7892fa3f366ac416580c195b0bb8ad3",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.7/artifacts/phf-pbro-ebcl-claim-fragments.jsonl":
        "b67a0a32b3461a6398cb5842202dee0ddc0f673fae9cce365d568737ddf4e9d3",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.7/artifacts/phf-pbro-ebcl-claim-node-routes.jsonl":
        "201c73610c35039d0b3926ca704f3b63b45d40d1941d475cba9889badbdc33b0",
}

EDGE_CLASSES = {
    "BOUNDED_FORMAL_PRECEDENT": {
        "meaning": "The source supports only the named mathematical or formal relation under its own assumptions.",
        "positive_support": True,
        "may_support_full_internal_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDED_METHOD_SUPPORT": {
        "meaning": "The source supports only the named method, representation, or validation obligation.",
        "positive_support": True,
        "may_support_full_internal_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDED_EMPIRICAL_PRECEDENT": {
        "meaning": "The source supplies only a domain-bounded empirical precedent for the named distinction.",
        "positive_support": True,
        "may_support_full_internal_claim": False,
        "may_change_node_warrant": False,
    },
    "BOUNDARY_OR_LIMITATION": {
        "meaning": "The source limits an inference or requires a distinction; it is not positive support for the full internal claim.",
        "positive_support": False,
        "may_support_full_internal_claim": False,
        "may_change_node_warrant": False,
    },
    "RIVAL_OR_NULL_BOUNDARY": {
        "meaning": "The source supplies a rival method, comparison class, null, or domain-dependence boundary.",
        "positive_support": False,
        "may_support_full_internal_claim": False,
        "may_change_node_warrant": False,
    },
    "BACKGROUND_CONTEXT_BOUNDARY": {
        "meaning": "The source supplies adjacent context without establishing the internal theory or ontology.",
        "positive_support": False,
        "may_support_full_internal_claim": False,
        "may_change_node_warrant": False,
    },
    "DEFERRED_NO_EDGE": {
        "meaning": "The appraised source remains on the reading list but has no locator-bound proposal at this gate.",
        "positive_support": False,
        "may_support_full_internal_claim": False,
        "may_change_node_warrant": False,
    },
}

AUTHORITY = {
    "literature_search_executed_by_parent": True,
    "full_text_appraisal_executed_by_parent": True,
    "internal_claim_passages_bound": True,
    "external_excerpt_anchors_bound": True,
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
    "v0_8_seed_created": False,
    "commit_created": False,
    "pushed": False,
    "merged": False,
}


def proposal(
    index: int,
    claim_id: str,
    source_id: str,
    excerpt_id: str,
    relation: str,
    text: str,
    scope: str,
    limitation: str,
    prohibited: list[str],
    rejection: list[str],
    excluded_scope: str,
) -> dict[str, Any]:
    return {
        "proposal_id": f"PPE-EDGE-PROP-{index:04d}",
        "review_item_id": f"PPE-TEDGE-REV-{index:02d}",
        "claim_fragment_id": f"PPE-FRAGMENT-{index:02d}",
        "internal_claim_id": claim_id,
        "external_source_id": source_id,
        "source_excerpt_id": excerpt_id,
        "proposed_relation_type": relation,
        "text": text,
        "scope_statement": scope,
        "limitation": limitation,
        "prohibited_inferences": prohibited,
        "rejection_conditions": rejection,
        "excluded_scope": excluded_scope,
    }


PROPOSALS = [
    proposal(
        1,
        "CLM-EBC-01",
        "EXT-EBC-CENTOLA-MACY-2007",
        "EXCERPT-PPE-01",
        "BOUNDED_FORMAL_PRECEDENT",
        "Diffusion of behaviors that require reinforcement can depend on exposure through multiple independent contacts rather than on simple contact alone.",
        "Centola and Macy provide a bounded model precedent for why reachable behavior can depend on the structure of exposure and reinforcement.",
        "The model concerns complex contagion under declared network and adoption assumptions, not every form of knowledge, belief, or political action.",
        ["EBC is empirically validated as a general controller model.", "All information control operates through complex contagion."],
        ["Reject if reinforcement and network assumptions are omitted.", "Reject if a model precedent is promoted to a universal social law."],
        "Does not establish task-relative controllability, political legitimacy, intent, or causal sufficiency for EBC.",
    ),
    proposal(
        2,
        "CLM-EBC-01",
        "EXT-EBC-CONANT-ASHBY-1970",
        "EXCERPT-PPE-02",
        "BOUNDED_FORMAL_PRECEDENT",
        "Under the theorem's stated conditions, a maximally successful simple regulator must embody a model or homomorphic image of the regulated system.",
        "Conant and Ashby supply a conditional cybernetic precedent for relating regulation to an internal model.",
        "The technical theorem does not show that every social controller has complete knowledge, legitimate authority, or a single stable objective.",
        ["Every regulator literally contains a full copy of its system.", "The theorem proves EBC across historical or political domains."],
        ["Reject if the theorem's optimality and simplicity conditions are erased.", "Reject if homomorphism is translated into total knowledge or legitimacy."],
        "Does not establish the EBC reachable-policy-set construction or its empirical adequacy.",
    ),
    proposal(
        3,
        "CLM-EBC-01",
        "EXT-EBC-GRANOVETTER-1978",
        "EXCERPT-PPE-03",
        "BOUNDED_FORMAL_PRECEDENT",
        "Heterogeneous individual thresholds can produce different collective outcomes even when aggregate preferences appear similar.",
        "Granovetter supplies a bounded formal precedent for separating population response structure from an assumed unitary intent.",
        "The model uses binary choices, threshold distributions, and rational-response assumptions that do not cover all collective behavior.",
        ["Observed collective behavior proves shared intent.", "Threshold dynamics are the universal mechanism of epistemic control."],
        ["Reject if individual-threshold heterogeneity is omitted.", "Reject if aggregate outcomes are treated as evidence of one population mind."],
        "Does not establish an intervention channel, task-relative control, or historical mechanism for EBC.",
    ),
    proposal(
        4,
        "CLM-EBCL-03",
        "EXT-EBC-KING-PAN-ROBERTS-2013",
        "EXCERPT-PPE-04",
        "BOUNDED_EMPIRICAL_PRECEDENT",
        "In the studied Chinese platforms and period, censorship probability tracked collective-action potential more strongly than criticism alone.",
        "The study is a bounded empirical precedent for coding the observed transition or outcome separately from message valence and presumed purpose.",
        "The result is indexed to the studied country, platforms, period, acquisition process, and deleted-post outcome.",
        ["The study proves a universal censorship mechanism.", "Deletion patterns alone establish every actor's intent."],
        ["Reject if the empirical domain is not preserved.", "Reject if effect, mechanism, and intent are collapsed."],
        "Does not validate EBCL as a coding system or establish cross-regime equivalence.",
    ),
    proposal(
        5,
        "CLM-EBCL-03",
        "EXT-EBC-KING-PAN-ROBERTS-2017",
        "EXCERPT-PPE-05",
        "BOUNDED_EMPIRICAL_PRECEDENT",
        "Leaked records and large-scale text analysis support a bounded inference that the studied operation emphasized distraction and cheerleading rather than direct argument.",
        "The study illustrates why observed implementation, measured effect, and inferred strategic purpose must remain separately coded.",
        "The evidence concerns one operation and period; inferred purpose is not direct access to every participant's intent.",
        ["All government social-media activity uses the same strategy.", "Textual patterns provide unmediated access to intent."],
        ["Reject if operation, period, and inference method are omitted.", "Reject if purpose, intent, implementation, and effect are merged."],
        "Does not establish a universal information-control architecture or validate the EBCL ontology.",
    ),
    proposal(
        6,
        "CLM-EBCL-03",
        "EXT-EBC-STAR-GRIESEMER-1989",
        "EXCERPT-PPE-06",
        "BOUNDED_METHOD_SUPPORT",
        "Boundary objects can support coordination among heterogeneous actors while retaining different local meanings and uses.",
        "Star and Griesemer support a method boundary that keeps interoperability or translation distinct from consensus, truth, and lossless equivalence.",
        "The argument is grounded in a specific historical case and does not guarantee equal power, common interpretation, or correct classification.",
        ["Coordination proves shared meaning.", "A boundary object eliminates observer-relative differences."],
        ["Reject if local heterogeneity is removed.", "Reject if coordination is promoted to epistemic agreement or equivalence."],
        "Does not validate a specific EBCL dimension assignment or promotion decision.",
    ),
    proposal(
        7,
        "CLM-PBRO-05",
        "EXT-PBRO-ABRAMSKY-BRANDENBURGER-2011",
        "EXCERPT-PPE-07",
        "BOUNDED_FORMAL_PRECEDENT",
        "A family of local empirical distributions over a declared measurement cover may face an obstruction to a compatible global section.",
        "Abramsky and Brandenburger provide a precise local-to-global formal precedent for PBRO's warning against promoting local probability charts into one global chart.",
        "The obstruction is defined for empirical models over specified covers and does not make every integration failure quantum contextuality.",
        ["Every failed data merge is contextuality.", "The theorem establishes PBRO's physical ontology."],
        ["Reject if the measurement cover and compatibility structure are omitted.", "Reject if a formal analogy is treated as mechanism identity."],
        "Does not establish that PBRO's atlas satisfies the source formalism or that physical reality has the proposed structure.",
    ),
    proposal(
        8,
        "CLM-PBRO-09",
        "EXT-PBRO-BARRETT-2007",
        "EXCERPT-PPE-08",
        "BOUNDARY_OR_LIMITATION",
        "An operational convex probabilistic framework can contain classical, quantum, and nonclassical theories, so probabilistic coherence alone does not select a unique quantum ontology.",
        "Barrett supplies a direct boundary against inferring substrate identity from fit to a general probabilistic formalism.",
        "The framework does not adjudicate PBRO's relational interpretation or all possible ontology-selection arguments.",
        ["GPT compatibility uniquely identifies quantum mechanics.", "The existence of multiple GPTs disproves every PBRO hypothesis."],
        ["Reject if the plurality of admitted theories is omitted.", "Reject if used as positive proof of PBRO."],
        "Does not test coherent grounding, physical necessity, or PBRO's empirical program.",
    ),
    proposal(
        9,
        "CLM-PBRO-07",
        "EXT-PBRO-CHIRIBELLA-2009",
        "EXCERPT-PPE-09",
        "BOUNDED_FORMAL_PRECEDENT",
        "Quantum combs and testers make multi-time process access relative to declared admissible higher-order operations and test structures.",
        "Chiribella, D'Ariano, and Perinotti provide a primary formal precedent for indexing process reconstruction to an explicit tester family.",
        "The results concern quantum completely positive maps and do not guarantee unique reconstruction from an arbitrary restricted observer family.",
        ["Any bounded tester uniquely identifies a process.", "Quantum-comb formalism proves PBRO's ontology."],
        ["Reject if the tester and quantum-map assumptions are omitted.", "Reject if restricted access is described as automatically complete."],
        "Does not establish process identity outside the declared quantum network setting.",
    ),
    proposal(
        10,
        "CLM-PBRO-05",
        "EXT-PBRO-FINE-1982",
        "EXCERPT-PPE-10",
        "BOUNDED_FORMAL_PRECEDENT",
        "For the declared Bell-correlation scenario, existence of a joint distribution is equivalent to the specified factorizability, deterministic-model, and Bell-inequality conditions.",
        "Fine supplies a scenario-specific precedent for stating exactly when local probability descriptions admit one global classical model.",
        "The equivalence is not a theorem about arbitrary chart families, observer atlases, or every notion of classicality.",
        ["Every local probability family has a Fine-style joint distribution.", "Every failure of globality is quantum."],
        ["Reject if the Bell scenario is omitted.", "Reject if the equivalence is generalized to all PBRO atlases without proof."],
        "Does not establish PBRO's local-simplex theorem or substrate interpretation.",
    ),
    proposal(
        11,
        "CLM-PBRO-07",
        "EXT-PBRO-MILZ-MODI-2021",
        "EXCERPT-PPE-11",
        "BOUNDED_METHOD_SUPPORT",
        "Operational descriptions of multi-time quantum stochastic processes are indexed to interventions, memory structure, and the tester access used to characterize them.",
        "Milz and Modi support the process-level method boundary that restricted access can leave observationally equivalent process descriptions.",
        "The treatment is quantum and tester-relative; it does not determine substrate ontology or prove PBRO's general formalism.",
        ["A process tensor is a frame-free unique process object.", "Formal process fit selects a unique ontology."],
        ["Reject if intervention and tester dependence are omitted.", "Reject if quantum process formalism is generalized without a transfer argument."],
        "Does not establish completeness for PBRO's proposed observer family.",
    ),
    proposal(
        12,
        "CLM-PBRO-07",
        "EXT-PBRO-POLLOCK-2018",
        "EXCERPT-PPE-12",
        "BOUNDED_METHOD_SUPPORT",
        "Process-tensor characterization reconstructs multi-time behavior from experimentally accessible intervention sequences under declared completeness assumptions.",
        "Pollock et al. provide a concrete method precedent for making process identifiability conditional on the available intervention or tester family.",
        "Efficient characterization and operational completeness are conditional and do not imply that every restricted test family identifies a unique process.",
        ["Any finite intervention set is complete.", "Efficient reconstruction proves ontological uniqueness."],
        ["Reject if the intervention family is unspecified.", "Reject if conditional efficiency is promoted to universal identifiability."],
        "Does not validate PBRO's process-distance choices or grounding evidence.",
    ),
    proposal(
        13,
        "CLM-PBRO-03",
        "EXT-PBRO-SCHMID-2021",
        "EXCERPT-PPE-13",
        "BOUNDED_FORMAL_PRECEDENT",
        "In a prepare-measure generalized probabilistic setting, operational equivalences can be made explicit through quotient structure and related to simplex embeddability under additional assumptions.",
        "Schmid et al. supply a bounded formal precedent for quotienting operationally indistinguishable procedures.",
        "The geometric characterization is confined to the prepare-measure setting and includes a finite-ontic-state assumption.",
        ["Every observer quotient is a simplex.", "Operational equivalence establishes a universal smooth geometry or ontology."],
        ["Reject if the prepare-measure and finite-state assumptions are omitted.", "Reject if quotient terminology is treated as proof of PBRO's construction."],
        "Does not establish PBRO's intelligibility surface or its physical interpretation.",
    ),
    proposal(
        14,
        "CLM-PBRO-09",
        "EXT-PBRO-SPEKKENS-2005",
        "EXCERPT-PPE-14",
        "BOUNDARY_OR_LIMITATION",
        "Generalized contextuality depends on experimentally justified operational equivalences across preparations, transformations, or measurements.",
        "Spekkens supplies a boundary against inferring a unique substrate merely from contextual behavior or formal quantum compatibility.",
        "Contextuality is defined relative to operational procedures and ontological-model assumptions; it does not by itself identify PBRO's mechanism.",
        ["Contextuality uniquely proves a quantum substrate.", "Any representation difference is contextuality."],
        ["Reject if operational equivalence is assumed rather than justified.", "Reject if contextuality is used as positive proof of PBRO ontology."],
        "Does not decide coherent grounding, classical comparison sufficiency, or physical necessity.",
    ),
    proposal(
        15,
        "CLM-PBRO-09",
        "EXT-PBRO-ZUREK-2009",
        "EXCERPT-PPE-15",
        "BACKGROUND_CONTEXT_BOUNDARY",
        "Quantum Darwinism offers an adjacent account in which redundant environmental records make selected information accessible to multiple observers.",
        "Zurek supplies bounded background for multi-observer accessibility and redundant encoding.",
        "The account adds quantum-dynamical, environment, pointer-state, and redundancy assumptions and does not close the measurement problem by itself.",
        ["Quantum Darwinism proves PBRO.", "Redundant records uniquely identify a substrate ontology."],
        ["Reject if the account's dynamical and redundancy assumptions are omitted.", "Reject if background context is counted as positive PBRO support."],
        "Does not establish the relational-probability thesis, observer quotient, or ontological necessity.",
    ),
    proposal(
        16,
        "CLM-PHF-09",
        "EXT-PHF-ASSRAN-2023",
        "EXCERPT-PPE-16",
        "BOUNDED_METHOD_SUPPORT",
        "I-JEPA trains a non-generative predictor between context and target image embeddings under a specific masked self-supervised learning design.",
        "Assran et al. provide the direct method anchor needed to distinguish an actual trained joint-embedding predictive architecture from the internal Phase-0 ridge pilot.",
        "The source is an image self-supervision study, not a test of typed observer charts, field binding, or prospective observer value.",
        ["Phase 0 validated I-JEPA behavior.", "I-JEPA benchmark results validate PHF."],
        ["Reject if the trained architecture and image-domain assumptions are omitted.", "Reject if methodological adjacency becomes experimental equivalence."],
        "Does not establish temporal, counterfactual, plural-world, governance, or production behavior for PHF.",
    ),
    proposal(
        17,
        "CLM-PHF-06",
        "EXT-PHF-FRADY-2020",
        "EXCERPT-PPE-17",
        "BOUNDARY_OR_LIMITATION",
        "Iterative resonator dynamics can recover bound constituents in selected vector-symbolic tasks, but factorization success is capacity- and task-dependent.",
        "Frady et al. delimit what approximate component recovery from a dense compositional state can provide.",
        "Approximate factorization does not recover an exact policy, provenance, identity, or authority ledger at arbitrary load.",
        ["Successful unbinding reconstructs exact governance state.", "A dense field state is a sufficient authority record."],
        ["Reject if capacity and task dependence are omitted.", "Reject if approximate recovery is called exact ledger identity."],
        "Does not test the internal authority-label collision or establish its runtime enforcement.",
    ),
    proposal(
        18,
        "CLM-PHF-07",
        "EXT-PHF-JAEGLE-2021",
        "EXCERPT-PPE-18",
        "RIVAL_OR_NULL_BOUNDARY",
        "Perceiver supplies a rival architecture that compresses large heterogeneous inputs through an iterative attention bottleneck.",
        "Jaegle et al. justify retaining a learned attention-bottleneck comparison class when evaluating PHF compression.",
        "Its task-specific results do not prove superiority to PHF, preserve an exact evidence ledger, or match the internal experiment automatically.",
        ["Perceiver universally outperforms PHF.", "Latent bottleneck compression preserves exact evidence identity."],
        ["Reject if used without capacity-, compute-, and task-matched evaluation.", "Reject if a rival architecture is treated as direct evidence about the completed PHF trial."],
        "Does not change the internal negative MFKAN result or select a production representation.",
    ),
    proposal(
        19,
        "CLM-PHF-06",
        "EXT-PHF-KANERVA-2009",
        "EXCERPT-PPE-19",
        "BOUNDARY_OR_LIMITATION",
        "Hyperdimensional computing uses distributed high-dimensional representations and similarity-based operations whose recovered content is approximate.",
        "Kanerva supports the boundary between a useful dense representational layer and an exact external ledger of provenance or authority.",
        "The tutorial does not prove that every vector-symbolic system needs the internal ledger design or validate PHF governance.",
        ["Vector similarity is exact identity.", "A dense vector alone can authorize protected actions."],
        ["Reject if approximate distributed representation is described as exact custody.", "Reject if a tutorial foundation is promoted to PHF-specific evidence."],
        "Does not establish the internal governance result, policy semantics, or deployment behavior.",
    ),
    proposal(
        20,
        "CLM-PHF-07",
        "EXT-PHF-LEE-2019",
        "EXCERPT-PPE-20",
        "RIVAL_OR_NULL_BOUNDARY",
        "Set Transformer provides an attention-based permutation-invariant rival that models interactions among set elements and can use inducing points to reduce cost.",
        "Lee et al. justify retaining an interaction-aware set baseline alongside direct concatenation and typed-additive controls.",
        "The architecture does not preserve an exact component ledger, and its published tasks do not decide the PHF comparison.",
        ["Set Transformer is universally superior to PHF.", "Permutation invariance makes observer identity irrelevant."],
        ["Reject if observer typing and compute matching are absent from a comparison.", "Reject if unrelated benchmark wins replace a direct PHF trial."],
        "Does not alter the sealed-lineage result or authorize replacing the control path.",
    ),
    proposal(
        21,
        "CLM-PHF-04",
        "EXT-PHF-LITTMAN-2001",
        "EXCERPT-PPE-21",
        "BOUNDED_FORMAL_PRECEDENT",
        "State can be represented by action-conditional predictions of future observations when a sufficient test set exists for the controlled stochastic system.",
        "Littman, Sutton, and Singh provide a bounded predictive-state precedent for treating observer outputs as operational predictive coordinates.",
        "The result depends on a controlled stochastic-system model and sufficient tests; prediction error is not automatically truth, causal uniqueness, identity, or information value.",
        ["Prediction residual equals truth distance.", "A high residual uniquely identifies the missing observer or cause."],
        ["Reject if action conditions and test sufficiency are omitted.", "Reject if predictive representation is promoted to ontological identity."],
        "Does not validate PHF residual-based observer valuation or its noise and lineage controls.",
    ),
    proposal(
        22,
        "CLM-PHF-04",
        "EXT-PHF-PERDIKARIS-2017",
        "EXCERPT-PPE-22",
        "BOUNDARY_OR_LIMITATION",
        "Multifidelity models may need to learn nonlinear cross-fidelity relations because low-fidelity sources can supply misleading trends.",
        "Perdikaris et al. support the limitation that an observer residual can reflect fidelity mismatch rather than unique marginal information value.",
        "The Gaussian-process setting and benchmarks do not enumerate every PHF confounder or validate a specific residual-value estimator.",
        ["Low-fidelity information is always helpful.", "A residual uniquely measures observer value."],
        ["Reject if wrong-trend and learned-fidelity conditions are omitted.", "Reject if the source is counted as positive PHF validation."],
        "Does not establish the required noise, lineage, adapter, OOD, temporal, or identity controls.",
    ),
    proposal(
        23,
        "CLM-PHF-06",
        "EXT-PHF-PLATE-1995",
        "EXCERPT-PPE-23",
        "BOUNDARY_OR_LIMITATION",
        "Holographic Reduced Representations provide fixed-width compositional binding with approximate decoding and cleanup rather than exact recovery of every constituent relation.",
        "Plate directly supports the representational boundary that a dense HRR state is not an exact governance, provenance, or authority ledger.",
        "The paper defines HRR representation and recovery behavior; it does not test the internal ledger, policy labels, or operational authority controls.",
        ["HRR equality proves policy equality.", "Approximate cleanup can replace exact evidence custody."],
        ["Reject if noisy capacity-limited recovery is omitted.", "Reject if the representational limit is called runtime enforcement evidence."],
        "Does not establish PHF prediction, governance conformance, deployment, or action authority.",
    ),
]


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
    internal_claims = read_jsonl(SEED_ARTIFACTS / "phf-pbro-ebcl-claim-fragments.jsonl")

    boundary_by_id = {row["claim_id"]: row for row in boundaries}
    internal_by_id = {row["claim_id"]: row for row in internal_claims}
    source_by_id = {row["source_id"]: row for row in sources}
    appraisal_by_id = {row["source_id"]: row for row in appraisals}
    excerpt_by_id = {row["excerpt_id"]: row for row in excerpts}
    excerpt_by_source = {row["source_id"]: row for row in excerpts}

    if set(boundary_by_id) != set(internal_by_id):
        raise RuntimeError("claim boundary and internal passage rosters differ")
    if set(source_by_id) != set(appraisal_by_id):
        raise RuntimeError("source and appraisal rosters differ")
    active_sources = {row["external_source_id"] for row in PROPOSALS}
    if active_sources != set(excerpt_by_source):
        raise RuntimeError("active proposals must be exactly the frozen excerpt roster")
    if len(active_sources) != len(PROPOSALS):
        raise RuntimeError("each source must have exactly one active proposal")

    positive_classes = {name for name, row in EDGE_CLASSES.items() if row["positive_support"]}
    fragments: list[dict[str, Any]] = []
    typed_proposals: list[dict[str, Any]] = []
    for spec in PROPOSALS:
        claim = internal_by_id[spec["internal_claim_id"]]
        boundary = boundary_by_id[spec["internal_claim_id"]]
        excerpt = excerpt_by_id[spec["source_excerpt_id"]]
        if excerpt["source_id"] != spec["external_source_id"]:
            raise RuntimeError(f"excerpt/source mismatch: {spec['proposal_id']}")
        if claim["claim_summary"] != boundary["claim_summary"] or claim["claim_boundary"] != boundary["claim_boundary"]:
            raise RuntimeError(f"internal/appraisal claim mismatch: {claim['claim_id']}")
        relation = spec["proposed_relation_type"]
        positive = relation in positive_classes
        fragments.append(
            {
                "claim_fragment_id": spec["claim_fragment_id"],
                "internal_claim_id": claim["claim_id"],
                "internal_source_id": claim["source_id"],
                "internal_passage_id": claim["passage_id"],
                "internal_locator": claim["locator"],
                "candidate_node_ids": claim["candidate_node_ids"],
                "text": spec["text"],
                "full_internal_claim": False,
                "excluded_scope": spec["excluded_scope"],
            }
        )
        typed_proposals.append(
            {
                "proposal_id": spec["proposal_id"],
                "review_item_id": spec["review_item_id"],
                "claim_fragment_id": spec["claim_fragment_id"],
                "internal_claim_id": claim["claim_id"],
                "internal_source_id": claim["source_id"],
                "internal_passage_id": claim["passage_id"],
                "internal_locator": claim["locator"],
                "internal_excerpt_sha256": claim["source_excerpt_sha256"],
                "candidate_node_ids": claim["candidate_node_ids"],
                "external_source_id": spec["external_source_id"],
                "source_excerpt_id": spec["source_excerpt_id"],
                "source_locator": excerpt["locator"],
                "proposed_relation_type": relation,
                "polarity": "POSITIVE_BOUNDED" if positive else "NON_POSITIVE_BOUNDARY",
                "scope_statement": spec["scope_statement"],
                "limitation": spec["limitation"],
                "prohibited_inferences": spec["prohibited_inferences"],
                "rejection_conditions": spec["rejection_conditions"],
                "claim_fragment_text": spec["text"],
                "positive_support": positive,
                "full_internal_claim_supported": False,
                "proposal_disposition": "ELIGIBLE_FOR_INDEPENDENT_HUMAN_REVIEW",
                "decision_status": "PENDING_HUMAN_REVIEW",
                "typed_edge_created": False,
                "edge_warrant_created": False,
                "node_warrant_changed": False,
            }
        )

    deferred: list[dict[str, Any]] = []
    inactive_sources = [row for row in sources if row["source_id"] not in active_sources]
    for offset, source in enumerate(inactive_sources, start=1):
        source_id = source["source_id"]
        appraisal = appraisal_by_id[source_id]
        access_limited = appraisal["full_text_status"].startswith("ACCESS_LIMITED")
        reason = (
            "Only metadata or preview material was appraised, and the parent package contains no frozen excerpt anchor for this source."
            if access_limited
            else "The full text was appraised, but the parent package contains no frozen short excerpt and exact locator for a claim-level edge."
        )
        activation = (
            "Obtain and appraise the relevant full text, freeze an exact locator-backed excerpt, and define a narrow claim relation with explicit non-claims."
            if access_limited
            else "Freeze an exact locator-backed excerpt from the appraised text and define a narrow claim relation with explicit limitations and prohibited inferences."
        )
        deferred.append(
            {
                "deferred_id": f"PPE-NOEDGE-{offset:04d}",
                "review_item_id": f"PPE-TEDGE-REV-{offset + len(PROPOSALS):02d}",
                "source_family": source["source_family"],
                "external_source_id": source_id,
                "candidate_node_ids": source["candidate_node_ids"],
                "proposed_relation_type": "DEFERRED_NO_EDGE",
                "polarity": "NONE",
                "reason": reason,
                "parent_appraisal_limitation": appraisal["limitation"],
                "future_activation_condition": activation,
                "positive_support": False,
                "full_internal_claim_supported": False,
                "proposal_disposition": "PRESERVE_NO_EDGE_PENDING_HUMAN_REVIEW",
                "decision_status": "PENDING_HUMAN_REVIEW",
                "typed_edge_created": False,
                "edge_warrant_created": False,
                "node_warrant_changed": False,
            }
        )

    proposals_by_claim: dict[str, list[str]] = {claim_id: [] for claim_id in internal_by_id}
    for row in typed_proposals:
        proposals_by_claim[row["internal_claim_id"]].append(row["proposal_id"])
    coverage = []
    for claim in internal_claims:
        proposal_ids = proposals_by_claim[claim["claim_id"]]
        if proposal_ids:
            status = "ACTIVE_PROPOSAL_COVERED_PENDING_HUMAN_REVIEW"
            reason = "At least one externally excerpt-bound relation is proposed for independent review."
        else:
            status = "PRESERVED_INTERNAL_CLAIM_NO_EXTERNAL_EDGE_PROPOSED"
            reason = "No source with a frozen excerpt directly supports this internal lifecycle, governance, implementation, evidentiary, or claim-boundary statement at the required granularity."
        coverage.append(
            {
                "internal_claim_id": claim["claim_id"],
                "internal_source_id": claim["source_id"],
                "internal_passage_id": claim["passage_id"],
                "claim_type": claim["claim_type"],
                "claim_summary": claim["claim_summary"],
                "claim_boundary": claim["claim_boundary"],
                "candidate_node_ids": claim["candidate_node_ids"],
                "active_proposal_ids": proposal_ids,
                "coverage_status": status,
                "reason": reason,
                "typed_edge_created": False,
                "warrant_status": "NO_WARRANT",
            }
        )

    review_items: list[dict[str, Any]] = []
    for row in typed_proposals:
        review_items.append(
            {
                "review_item_id": row["review_item_id"],
                "item_type": "ACTIVE_EDGE_PROPOSAL",
                "proposal_id": row["proposal_id"],
                "source_id": row["external_source_id"],
                "internal_claim_id": row["internal_claim_id"],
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
                "source_id": row["external_source_id"],
                "proposed_outcome": "DEFERRED_NO_EDGE",
                "permitted_dispositions": ["ACCEPT_PROPOSED", "REVISE", "REJECT"],
                "review_status": "PENDING",
                "reviewer_disposition": "PENDING",
                "reviewer_notes": "",
            }
        )

    active_by_source = {row["external_source_id"]: row["proposal_id"] for row in typed_proposals}
    deferred_by_source = {row["external_source_id"]: row["deferred_id"] for row in deferred}
    source_readback = []
    for source in sources:
        source_id = source["source_id"]
        appraisal = appraisal_by_id[source_id]
        source_readback.append(
            {
                "source_id": source_id,
                "source_family": source["source_family"],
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

    positive_count = sum(row["positive_support"] for row in typed_proposals)
    claims_with = sum(bool(row["active_proposal_ids"]) for row in coverage)
    counts = {
        "internal_paper_families": 4,
        "external_source_families": 3,
        "internal_claims_read_back": len(internal_claims),
        "internal_claim_passage_anchors": len(internal_claims),
        "external_excerpt_anchors": len(excerpts),
        "claim_fragments": len(fragments),
        "active_edge_proposals": len(typed_proposals),
        "positive_bounded_proposals": positive_count,
        "non_positive_boundary_proposals": len(typed_proposals) - positive_count,
        "deferred_no_edge_routes": len(deferred),
        "review_items": len(review_items),
        "pending_review_items": len(review_items),
        "appraised_source_readbacks": len(source_readback),
        "claims_with_active_proposals": claims_with,
        "claims_without_active_proposals": len(coverage) - claims_with,
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrant_changes": 0,
        "graph_mutations": 0,
        "score_changes": 0,
        "brittleness_recalculations": 0,
        "fault_status_changes": 0,
        "fault_closures": 0,
        "monograph_edits": 0,
    }
    contract = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "scope": "Bind all 23 frozen external excerpt anchors to 23 narrow fragments of 10 internal PHF, PBRO, EBC, and EBCL claims; preserve the other 25 sources and 23 claims without invented edges.",
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "edge_classes": EDGE_CLASSES,
        "decision_rules": [
            "Review every item independently.",
            "ACCEPT_PROPOSED accepts only the exact internal passage, external excerpt, relation class, polarity, limitation, prohibited inferences, and rejection conditions recorded for that item.",
            "For DEFERRED_NO_EDGE, ACCEPT_PROPOSED preserves no edge.",
            "REVISE must name the field and replacement language.",
            "REJECT creates no edge and requires a rationale.",
            "Completing review opens a separate integration gate and does not itself create an edge or warrant.",
            "No proposal supports a full internal claim or changes a node warrant, graph, score, brittleness, fault, monograph, seed version, or release state.",
        ],
        "authority": AUTHORITY,
    }
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "overall_disposition": "PENDING_HUMAN_REVIEW",
        "coverage_interpretation": "TEN_INTERNAL_CLAIMS_HAVE_NARROW_PROPOSALS_TWENTY_THREE_REMAIN_INTERNAL_ONLY",
        "deferred_rule": "NO_FROZEN_EXTERNAL_EXCERPT_MEANS_NO_ACTIVE_EDGE_PROPOSAL",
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
            "monograph_edited": False,
        },
    }

    checklist_lines = []
    for row in typed_proposals:
        checklist_lines.append(
            f"- [ ] `{row['review_item_id']}` — `{row['external_source_id']}` -> `{row['internal_claim_id']}` as `{row['proposed_relation_type']}` — choose `ACCEPT_PROPOSED`, `REVISE`, or `REJECT`."
        )
    for row in deferred:
        checklist_lines.append(
            f"- [ ] `{row['review_item_id']}` — `{row['external_source_id']}` remains `DEFERRED_NO_EDGE` — choose `ACCEPT_PROPOSED`, `REVISE`, or `REJECT`."
        )
    checklist = """# PHF/PBRO/EBC-EBCL Typed Source-Edge Review Checklist

Review each line independently. Accepting an active proposal accepts only its narrow wording and leaves edge creation for a separate integration artifact. Accepting a deferred item preserves no edge.

""" + "\n".join(checklist_lines) + "\n"

    active_summary = "\n".join(
        f"- `{row['review_item_id']}`: `{row['external_source_id']}` -> `{row['internal_claim_id']}` as `{row['proposed_relation_type']}` ({row['polarity']})."
        for row in typed_proposals
    )
    deferred_summary = "\n".join(
        f"- `{row['review_item_id']}`: `{row['external_source_id']}` remains `DEFERRED_NO_EDGE`."
        for row in deferred
    )
    readme = f"""# PHF/PBRO/EBC-EBCL Typed Source-Edge Proposals v0.1

This locked package converts the 48-source external appraisal into 23 narrow, two-sided source-to-claim proposals and 25 explicit no-edge routes for human review. Each active proposal is bound to an exact internal paper passage and one of the 23 frozen external excerpt anchors.

## Active proposals

{active_summary}

## No-edge routes

{deferred_summary}

## Important boundary

Only 10 of the 33 internal claims receive an active proposal. The remaining 23 are preserved as internal claims because they primarily record current architecture, authority, lifecycle, implementation, evidence-stage, or experiment-specific state. External literature cannot establish those repository- and paper-specific facts.

Every decision remains pending. No typed edge, support selection, warrant, graph change, score change, brittleness calculation, fault change, monograph edit, v0.8 seed, commit, push, or merge has occurred.

The next gate is `{NEXT_GATE}`.
"""

    proposal_details = []
    for row in typed_proposals:
        source = source_by_id[row["external_source_id"]]
        excerpt = excerpt_by_id[row["source_excerpt_id"]]
        claim = internal_by_id[row["internal_claim_id"]]
        proposal_details.append(
            "\n".join(
                [
                    f"### {row['review_item_id']}",
                    "",
                    f"- Internal paper anchor: `{claim['source_id']}` / `{claim['passage_id']}` / {claim['locator']}",
                    f"- Internal claim: `{claim['claim_id']}` — {claim['claim_summary']}",
                    f"- Internal boundary: {claim['claim_boundary']}",
                    f"- External source: {source['citation']}",
                    f"- External excerpt: `{excerpt['excerpt_id']}` / {excerpt['locator']} — “{excerpt['short_verbatim_anchor']}”",
                    f"- Proposed relation: `{row['proposed_relation_type']}` (`{row['polarity']}`)",
                    f"- Proposed link: {row['scope_statement']}",
                    f"- Limitation: {row['limitation']}",
                    "- Do not infer: " + "; ".join(row["prohibited_inferences"]),
                    "- Reject if: " + "; ".join(row["rejection_conditions"]),
                ]
            )
        )
    deferred_details = []
    for row in deferred:
        source = source_by_id[row["external_source_id"]]
        deferred_details.append(
            "\n".join(
                [
                    f"### {row['review_item_id']}",
                    "",
                    f"- External source: {source['citation']}",
                    "- Proposed outcome: `DEFERRED_NO_EDGE`",
                    f"- Reason: {row['reason']}",
                    f"- Appraisal limitation: {row['parent_appraisal_limitation']}",
                    f"- Activation condition: {row['future_activation_condition']}",
                ]
            )
        )
    report = f"""# PHF/PBRO/EBC-EBCL Typed Source-Edge Proposal Report

## Bottom line

The proposed structure is intentionally sparse. Fourteen items are narrow positive formal, methodological, or empirical precedents. Nine are non-positive boundary, rival, or background relations. Twenty-five sources remain explicit no-edge routes because no frozen excerpt anchor exists. The 23 active proposals reach only 10 of 33 internal claims.

This is the correct asymmetry. External papers can anchor a mathematical relation, method, empirical precedent, rival, or limitation. They cannot prove that an internal implementation is merged, active, enforced, validated, promoted, deployed, authoritative, or currently in a named lifecycle state.

## Most important review questions

1. Does each external excerpt support only the recorded fragment?
2. Does the internal paper passage actually make the claim to which the source is being related?
3. Is the relation class and polarity correct?
4. Are the domain assumptions, limitations, and prohibited inferences strong enough?
5. Should any of the 25 unanchored sources receive a separately frozen excerpt before a later proposal round?
6. Should the 23 uncovered internal claims remain internal-only? The proposed answer is yes at this gate.

## Active proposal details

{"\n\n".join(proposal_details)}

## Deferred no-edge details

{"\n\n".join(deferred_details)}
"""

    PACKAGE.mkdir(parents=True, exist_ok=True)
    write_json(PACKAGE / "edge-proposal-contract.json", contract)
    write_json(PACKAGE / "edge-proposal-state.json", state)
    write_jsonl(PACKAGE / "claim-boundaries-readback.jsonl", boundaries)
    write_jsonl(PACKAGE / "internal-claim-anchors.jsonl", internal_claims)
    write_jsonl(PACKAGE / "source-excerpts-readback.jsonl", excerpts)
    write_jsonl(PACKAGE / "claim-fragments.jsonl", fragments)
    write_jsonl(PACKAGE / "typed-source-edge-proposals.jsonl", typed_proposals)
    write_jsonl(PACKAGE / "deferred-no-edge-routes.jsonl", deferred)
    write_jsonl(PACKAGE / "boundary-coverage.jsonl", coverage)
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
        "internal-claim-anchors.jsonl",
        "proposal-report.md",
        "review-checklist.md",
        "review-items.jsonl",
        "source-appraisal-readback.jsonl",
        "source-excerpts-readback.jsonl",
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

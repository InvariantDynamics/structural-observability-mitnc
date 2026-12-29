#!/usr/bin/env python3
"""Build the locked PHF/PBRO/EBC-EBCL external-source appraisal package."""

from __future__ import annotations

import hashlib
import json
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
PARENT = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.7/artifacts"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "phf-pbro-ebcl-external-appraisal-v0.1"
)

PACKAGE_ID = "phf-pbro-ebcl-external-appraisal-v0.1"
STATUS = "CANDIDATE_IDENTITIES_RESOLVED_AND_EXTERNAL_APPRAISAL_COMPLETE_EDGE_WORK_NOT_STARTED"
NEXT_GATE = "BUILD_PHF_PBRO_EBCL_TYPED_SOURCE_EDGE_PROPOSALS"
EXECUTION_DATE = "2026-09-10"

PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.7/artifacts/manifest-v0.7.json":
        "4703da1d19a0ae8561961e499e2a0c48619b4ca049149c1de3a4d20e6dda95d3",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.7/artifacts/phf-pbro-ebcl-integration.lock.json":
        "452ee7b616d59f04ddb3057c0f33b40780feb817758f88284f556ef73f6a3143",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.7/artifacts/phf-pbro-ebcl-priority-reading-candidates.jsonl":
        "75d8daa0a039a2049c571ef05d18c5ff40ebcadfd2a77afa0d010c39e1bc71c0",
}

AUTHORITY = {
    "candidate_identity_resolution_executed": True,
    "cross_seed_deduplication_executed": True,
    "literature_search_executed": True,
    "full_text_appraisal_executed": True,
    "source_bytes_embedded": False,
    "source_retention_is_support": False,
    "external_source_selected_as_support": False,
    "typed_source_edges_created": False,
    "edge_warrants_created": False,
    "claim_warrants_created": False,
    "node_warrants_created": False,
    "graph_mutated": False,
    "brittleness_recalculated": False,
    "faults_changed": False,
    "monograph_edited": False,
    "seed_v0_8_created": False,
    "commit_created": False,
    "pushed": False,
    "merged": False,
}


def entry(
    source_id: str,
    citation: str,
    title: str,
    doi: str,
    landing_page_url: str,
    full_text_url: str,
    access: str,
    locators: list[str],
    claim_fit: str,
    limitation: str,
    *,
    identity_note: str = "",
) -> dict[str, Any]:
    return {
        "source_id": source_id,
        "citation": citation,
        "title": title,
        "doi": doi,
        "landing_page_url": landing_page_url,
        "full_text_url": full_text_url,
        "full_text_access": access,
        "locators": locators,
        "claim_fit": claim_fit,
        "limitation": limitation,
        "identity_note": identity_note,
    }


SOURCES = [
    entry(
        "EXT-PHF-ALAM-2023",
        "Mohammad Mahmudul Alam et al., 'Recasting Self-Attention with Holographic Reduced Representations,' arXiv:2305.19534 (2023).",
        "Recasting Self-Attention with Holographic Reduced Representations",
        "10.48550/arXiv.2305.19534",
        "https://arxiv.org/abs/2305.19534",
        "https://arxiv.org/pdf/2305.19534",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.8, section 5 Conclusion"],
        "Supplies a concrete HRR-based rival to quadratic self-attention and reports long-sequence efficiency and benchmark behavior.",
        "The results are architecture- and benchmark-specific; they do not validate PHF field aggregation, observer recoverability, exact provenance, or authority semantics.",
        identity_note="Exact arXiv title and author list replace an unrelated Crossref title-search hit.",
    ),
    entry(
        "EXT-PHF-ASSRAN-2023",
        "Mahmoud Assran et al., 'Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture,' CVPR (2023): 15619-15629.",
        "Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture",
        "10.1109/CVPR52729.2023.01499",
        "https://doi.org/10.1109/CVPR52729.2023.01499",
        "https://arxiv.org/pdf/2301.08243",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.8, section 10 Conclusion"],
        "Defines and evaluates I-JEPA, a non-generative joint-embedding predictor over masked image targets, making it a direct methodological anchor for the JEPA component of PHF.",
        "It is an image self-supervision study, not a test of typed multi-observer charts, field binding, prospective observer value, or PHF deployment claims.",
    ),
    entry(
        "EXT-PHF-FRADY-2020",
        "E. Paxon Frady et al., 'Resonator Networks, 1: An Efficient Solution for Factoring High-Dimensional, Distributed Representations of Data Structures,' Neural Computation 32, no. 12 (2020): 2311-2331.",
        "Resonator Networks, 1: An Efficient Solution for Factoring High-Dimensional, Distributed Representations of Data Structures",
        "10.1162/neco_a_01331",
        "https://doi.org/10.1162/neco_a_01331",
        "https://redwood.berkeley.edu/wp-content/uploads/2020/11/frady2020resonator.pdf",
        "AUTHOR_HOSTED_PUBLISHED_COPY_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.14, section 5 Discussion"],
        "Shows how iterative resonator dynamics can factor compositional VSA representations and recover bound constituents in selected data-structure tasks.",
        "Factorization success is capacity- and task-dependent and does not establish predictive advantage, reliable unbinding at arbitrary load, or PHF-specific observer reconstruction.",
    ),
    entry(
        "EXT-PHF-GANESAN-2021",
        "Ashwinkumar Ganesan et al., 'Learning with Holographic Reduced Representations,' arXiv:2109.02157 (2021).",
        "Learning with Holographic Reduced Representations",
        "10.48550/arXiv.2109.02157",
        "https://arxiv.org/abs/2109.02157",
        "https://arxiv.org/pdf/2109.02157",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.10, section 6 Conclusion"],
        "Demonstrates a differentiable HRR component with a projection step intended to improve numerical stability and concept retrieval in multi-label learning.",
        "The study does not evaluate multi-observer field loads, temporal prediction, typed governance ledgers, or comparison against PHF's direct slot-preserving control.",
        identity_note="Exact arXiv identity replaces an unrelated Crossref title-search hit.",
    ),
    entry(
        "EXT-PHF-HOWARD-2023",
        "Amanda A. Howard et al., 'Multifidelity Deep Operator Networks for Data-Driven and Physics-Informed Problems,' Journal of Computational Physics 493 (2023): 112462.",
        "Multifidelity Deep Operator Networks for Data-Driven and Physics-Informed Problems",
        "10.1016/j.jcp.2023.112462",
        "https://doi.org/10.1016/j.jcp.2023.112462",
        "https://www.osti.gov/servlets/purl/2008415",
        "GOVERNMENT_REPOSITORY_PUBLISHED_COPY_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.16, section 5 Discussion"],
        "Provides a direct multifidelity neural-operator method and benchmark family for combining limited high-fidelity data with lower-fidelity information.",
        "Its composite DeepONet is a different representation and training architecture; success there neither validates holographic binding nor removes the need for matched PHF baselines.",
    ),
    entry(
        "EXT-PHF-HOWARD-2025",
        "Amanda A. Howard, Bruno Jacob, and Panos Stinis, 'Multifidelity Kolmogorov-Arnold Networks,' Machine Learning: Science and Technology 6, no. 3 (2025): 035038.",
        "Multifidelity Kolmogorov-Arnold Networks",
        "10.1088/2632-2153/adf702",
        "https://doi.org/10.1088/2632-2153/adf702",
        "https://arxiv.org/pdf/2410.14764",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.12, section 4 Conclusions"],
        "Defines the MFKAN method used as the chart-producing model family in the internal PHF experiments and documents its low-/high-fidelity training rationale.",
        "MFKAN performance does not establish that encoding multiple trained charts into PHF preserves their useful structure or outperforms direct concatenation.",
        identity_note="The journal DOI and pre-existing arXiv record are versions of the same work.",
    ),
    entry(
        "EXT-PHF-JAEGLE-2021",
        "Andrew Jaegle et al., 'Perceiver: General Perception with Iterative Attention,' Proceedings of Machine Learning Research 139 (2021): 4651-4664.",
        "Perceiver: General Perception with Iterative Attention",
        "",
        "https://proceedings.mlr.press/v139/jaegle21a.html",
        "https://proceedings.mlr.press/v139/jaegle21a/jaegle21a.pdf",
        "OFFICIAL_PROCEEDINGS_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.9, section 5 Discussion"],
        "Provides a strong rival architecture that compresses large heterogeneous inputs through an iterative attention bottleneck.",
        "Its empirical results are task- and capacity-specific; the latent bottleneck does not preserve exact evidence identity or constitute a PHF field or observability measure.",
        identity_note="Official PMLR record replaces an unrelated Crossref title-search hit.",
    ),
    entry(
        "EXT-PHF-KANERVA-2009",
        "Pentti Kanerva, 'Hyperdimensional Computing: An Introduction to Computing in Distributed Representation with High-Dimensional Random Vectors,' Cognitive Computation 1 (2009): 139-159.",
        "Hyperdimensional Computing: An Introduction to Computing in Distributed Representation with High-Dimensional Random Vectors",
        "10.1007/s12559-009-9009-8",
        "https://doi.org/10.1007/s12559-009-9009-8",
        "https://www.rctn.org/pkanerva/papers/kanerva09-hyperdimensional.pdf",
        "AUTHOR_HOSTED_MANUSCRIPT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF pp.2-8, model and operations"],
        "Provides the tutorial foundation for hyperdimensional computing and situates HRR among vector-symbolic architectures and high-dimensional operations.",
        "It is a broad tutorial rather than evidence that any one VSA is universally superior or that approximate vectors can carry exact provenance and authority.",
    ),
    entry(
        "EXT-PHF-KLEYKO-I-2022",
        "Denis Kleyko et al., 'A Survey on Hyperdimensional Computing aka Vector Symbolic Architectures, Part I: Models and Data Transformations,' ACM Computing Surveys 55, no. 6 (2022): 1-40.",
        "A Survey on Hyperdimensional Computing aka Vector Symbolic Architectures, Part I: Models and Data Transformations",
        "10.1145/3538531",
        "https://doi.org/10.1145/3538531",
        "https://arxiv.org/pdf/2111.06077",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF pp.24-26, Discussion and Conclusion"],
        "Systematizes VSA models, representation operations, transformations, and capacity considerations needed to place PHF's FHRR choice in a larger method family.",
        "Surveyed models have heterogeneous assumptions and evaluation regimes; taxonomy and reported robustness do not establish PHF-specific predictive utility.",
    ),
    entry(
        "EXT-PHF-KLEYKO-II-2023",
        "Denis Kleyko et al., 'A Survey on Hyperdimensional Computing aka Vector Symbolic Architectures, Part II: Applications, Cognitive Models, and Challenges,' ACM Computing Surveys 55, no. 9 (2023): 1-52.",
        "A Survey on Hyperdimensional Computing aka Vector Symbolic Architectures, Part II: Applications, Cognitive Models, and Challenges",
        "10.1145/3558000",
        "https://doi.org/10.1145/3558000",
        "https://arxiv.org/pdf/2112.15424",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF pp.20-25, Discussion and Conclusion"],
        "Catalogs VSA applications and open challenges, supplying both an external reading map and limitations relevant to PHF capacity, benchmarking, and implementation choices.",
        "Application breadth is not uniform validation; the survey emphasizes unresolved scalability, standardization, and comparative-evaluation problems.",
    ),
    entry(
        "EXT-PHF-LEE-2019",
        "Juho Lee et al., 'Set Transformer: A Framework for Attention-Based Permutation-Invariant Neural Networks,' Proceedings of Machine Learning Research 97 (2019): 3744-3753.",
        "Set Transformer: A Framework for Attention-Based Permutation-Invariant Neural Networks",
        "",
        "https://proceedings.mlr.press/v97/lee19d.html",
        "https://proceedings.mlr.press/v97/lee19d/lee19d.pdf",
        "OFFICIAL_PROCEEDINGS_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.8, section 6 Conclusion"],
        "Supplies an attention-based, permutation-invariant rival that explicitly models interactions within set-valued inputs and can use inducing points for lower cost.",
        "Set Transformer does not preserve an exact component ledger and its task results do not answer whether PHF binding adds value over width- and compute-matched typed controls.",
        identity_note="Official PMLR record replaces an unrelated Crossref title-search hit.",
    ),
    entry(
        "EXT-PHF-LITTMAN-2001",
        "Michael L. Littman, Richard S. Sutton, and Satinder Singh, 'Predictive Representations of State,' Advances in Neural Information Processing Systems 14 (2001): 1555-1561.",
        "Predictive Representations of State",
        "",
        "https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html",
        "https://proceedings.neurips.cc/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Paper.pdf",
        "OFFICIAL_PROCEEDINGS_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.11, section 3 Conclusion"],
        "Shows that state can be represented by action-conditional predictions of future observations, providing an adjacent operational foundation for predictive observer representations.",
        "The result is indexed to controlled stochastic systems and a sufficient test set; it does not make prediction residuals measures of truth or observer value.",
        identity_note="Official NeurIPS identity resolves a pre-existing unresolved citation record.",
    ),
    entry(
        "EXT-PHF-NICKEL-2016",
        "Maximilian Nickel, Lorenzo Rosasco, and Tomaso Poggio, 'Holographic Embeddings of Knowledge Graphs,' Proceedings of the AAAI Conference on Artificial Intelligence 30, no. 1 (2016).",
        "Holographic Embeddings of Knowledge Graphs",
        "10.1609/aaai.v30i1.10314",
        "https://ojs.aaai.org/index.php/AAAI/article/view/10314",
        "https://ojs.aaai.org/index.php/AAAI/article/download/10314/10173",
        "OFFICIAL_PROCEEDINGS_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.6, Conclusion and Future Work"],
        "Demonstrates circular-correlation composition for scalable relational embeddings and provides an adjacent example of holographic representation in a trained system.",
        "Link-prediction performance does not establish recoverable observer typing, persistent identity, exact evidence ancestry, or PHF's field-level claims.",
    ),
    entry(
        "EXT-PHF-PERDIKARIS-2017",
        "Paris Perdikaris et al., 'Nonlinear Information Fusion Algorithms for Data-Efficient Multi-Fidelity Modelling,' Proceedings of the Royal Society A 473 (2017): 20160751.",
        "Nonlinear Information Fusion Algorithms for Data-Efficient Multi-Fidelity Modelling",
        "10.1098/rspa.2016.0751",
        "https://royalsocietypublishing.org/doi/10.1098/rspa.2016.0751",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC5332612/",
        "OFFICIAL_HTML_FULL_TEXT",
        ["HTML, Abstract", "HTML, sections 2-4 and Discussion"],
        "Provides a probabilistic multifidelity baseline that learns nonlinear cross-fidelity correlations and explicitly addresses low-fidelity models that can supply wrong trends.",
        "The Gaussian-process assumptions and benchmark results do not validate PHF; they define a comparison class and a warning against assuming low-fidelity usefulness globally.",
    ),
    entry(
        "EXT-PHF-PLATE-1995",
        "Tony A. Plate, 'Holographic Reduced Representations,' IEEE Transactions on Neural Networks 6, no. 3 (1995): 623-641.",
        "Holographic Reduced Representations",
        "10.1109/72.377968",
        "https://doi.org/10.1109/72.377968",
        "https://redwood.berkeley.edu/wp-content/uploads/2020/08/Plate-HRR-IEEE-TransNN.pdf",
        "INSTITUTIONAL_AUTHOR_COPY_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.16, sections XI-XII"],
        "Defines HRR circular convolution/correlation, fixed-width compositional representation, approximate decoding, and cleanup memory central to PHF's representational layer.",
        "HRR reconstruction is noisy and capacity-limited; the dense vector is not an exact ledger and the paper does not establish PHF prediction, governance, or deployment claims.",
    ),
    entry(
        "EXT-PHF-ZAHEER-2017",
        "Manzil Zaheer et al., 'Deep Sets,' Advances in Neural Information Processing Systems 30 (2017).",
        "Deep Sets",
        "",
        "https://proceedings.neurips.cc/paper/2017/hash/f22e4747da1aa27e363d86d40ff442fe-Abstract.html",
        "https://proceedings.neurips.cc/paper/2017/file/f22e4747da1aa27e363d86d40ff442fe-Paper.pdf",
        "OFFICIAL_PROCEEDINGS_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.8, section 5 Summary"],
        "Supplies a simple permutation-invariant typed-additive/set baseline and a representation theorem for selected set-function settings.",
        "Its assumptions and universality qualifications matter, and additive pooling alone does not encode exact provenance or settle comparisons with PHF under matched capacity.",
        identity_note="Official NeurIPS record replaces an unrelated Crossref title-search hit.",
    ),
    entry(
        "EXT-PBRO-ABRAMSKY-BRANDENBURGER-2011",
        "Samson Abramsky and Adam Brandenburger, 'The Sheaf-Theoretic Structure of Non-Locality and Contextuality,' New Journal of Physics 13 (2011): 113036.",
        "The Sheaf-Theoretic Structure of Non-Locality and Contextuality",
        "10.1088/1367-2630/13/11/113036",
        "https://doi.org/10.1088/1367-2630/13/11/113036",
        "https://arxiv.org/pdf/1102.0264",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF pp.5-10, measurement covers and global sections"],
        "Formalizes contextuality as an obstruction to a global section over a declared measurement cover, directly supporting PBRO's local-chart/global-gluing distinction.",
        "The obstruction is defined for empirical models over specified covers; it neither proves a universal PBRO ontology nor turns every failed integration into quantum contextuality.",
    ),
    entry(
        "EXT-PBRO-BARRETT-2007",
        "Jonathan Barrett, 'Information Processing in Generalized Probabilistic Theories,' Physical Review A 75 (2007): 032304.",
        "Information Processing in Generalized Probabilistic Theories",
        "10.1103/PhysRevA.75.032304",
        "https://doi.org/10.1103/PhysRevA.75.032304",
        "https://arxiv.org/pdf/quant-ph/0508211",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.17, section VIII Discussion"],
        "Provides an operational convex framework containing classical, quantum, and nonclassical probabilistic theories, useful for separating probability structure from uniquely quantum structure.",
        "The framework admits many theories and therefore does not select quantum mechanics or establish PBRO's proposed physical interpretation of bounded relational probability.",
    ),
    entry(
        "EXT-PBRO-BLACKWELL-1953",
        "David Blackwell, 'Equivalent Comparisons of Experiments,' Annals of Mathematical Statistics 24, no. 2 (1953): 265-272.",
        "Equivalent Comparisons of Experiments",
        "10.1214/aoms/1177729032",
        "https://doi.org/10.1214/aoms/1177729032",
        "https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-24/issue-2/Equivalent-Comparisons-of-Experiments/10.1214/aoms/1177729032.pdf",
        "OFFICIAL_REPOSITORY_FULL_TEXT",
        ["PDF pp.1-2, definitions", "PDF pp.4-7, comparison results"],
        "Gives a rigorous ordering of statistical experiments by decision-relevant informativeness, an important classical analogue for observer-relative distinguishability and refinement.",
        "Blackwell comparison assumes a declared statistical decision setting; it does not establish a physical ontology of probability or a universal observer geometry.",
    ),
    entry(
        "EXT-PBRO-BUDRONI-2022",
        "Costantino Budroni et al., 'Kochen-Specker Contextuality,' Reviews of Modern Physics 94 (2022): 045007.",
        "Kochen-Specker Contextuality",
        "10.1103/RevModPhys.94.045007",
        "https://doi.org/10.1103/RevModPhys.94.045007",
        "https://arxiv.org/pdf/2102.13036",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF sections II-IV, definitions and tests"],
        "Provides a comprehensive map of contextuality definitions, compatibility assumptions, proof forms, and experimental tests needed to discipline PBRO's gluing language.",
        "Contextuality is definition- and scenario-sensitive; observing a contextuality witness does not by itself prove PBRO's substrate ontology or all forms of global nonclassicality.",
    ),
    entry(
        "EXT-PBRO-CHIRIBELLA-2009",
        "Giulio Chiribella, Giacomo M. D'Ariano, and Paolo Perinotti, 'Theoretical Framework for Quantum Networks,' Physical Review A 80 (2009): 022339.",
        "Theoretical Framework for Quantum Networks",
        "10.1103/PhysRevA.80.022339",
        "https://doi.org/10.1103/PhysRevA.80.022339",
        "https://arxiv.org/pdf/0904.4483",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.22, section VIII Conclusion"],
        "Defines quantum combs, link products, testers, and admissible higher-order maps, providing a primary process-level formalism for bounded multi-time access.",
        "The results concern quantum completely positive maps and declared tester classes; they do not guarantee unique reconstruction from an arbitrary restricted observer family.",
    ),
    entry(
        "EXT-PBRO-DAVIES-LEWIS-1970",
        "E. B. Davies and J. T. Lewis, 'An Operational Approach to Quantum Probability,' Communications in Mathematical Physics 17 (1970): 239-260.",
        "An Operational Approach to Quantum Probability",
        "10.1007/BF01647093",
        "https://doi.org/10.1007/BF01647093",
        "",
        "PUBLISHER_METADATA_ONLY_FULL_TEXT_ACCESS_LIMITED",
        ["Publisher record, bibliographic metadata", "Journal abstract/index description"],
        "Introduces the mathematical notion of a quantum instrument combining outcome probabilities with post-measurement operations, a foundational anchor for operational probability.",
        "Full text was not available in this pass, and the instrument formalism alone does not imply PBRO's observer-quotient geometry or relational ontology.",
    ),
    entry(
        "EXT-PBRO-FINE-1982",
        "Arthur Fine, 'Hidden Variables, Joint Probability, and the Bell Inequalities,' Physical Review Letters 48, no. 5 (1982): 291-295.",
        "Hidden Variables, Joint Probability, and the Bell Inequalities",
        "10.1103/PhysRevLett.48.291",
        "https://doi.org/10.1103/PhysRevLett.48.291",
        "https://faculty.washington.edu/afine/PRL1982.pdf",
        "AUTHOR_HOSTED_PUBLISHED_COPY_FULL_TEXT",
        ["PDF p.1, equivalence statement", "PDF pp.2-5, proof and scope"],
        "Establishes equivalences among a joint distribution, factorizable models, deterministic hidden variables, and Bell inequalities for the declared correlation experiment.",
        "The theorem is scenario-specific and does not say that every collection of local probability charts has or lacks one global classical model.",
    ),
    entry(
        "EXT-PBRO-GLEASON-1957",
        "Andrew M. Gleason, 'Measures on the Closed Subspaces of a Hilbert Space,' Journal of Mathematics and Mechanics 6, no. 4 (1957): 885-893.",
        "Measures on the Closed Subspaces of a Hilbert Space",
        "10.1512/iumj.1957.6.56050",
        "https://doi.org/10.1512/iumj.1957.6.56050",
        "https://pages.jh.edu/rrynasi1/Bananaworld/eprints/Gleason1957MeasuresOnTheClosedSubspacesOfAHilbertSpace.pdf",
        "WEB_RENDERED_AUTHOR_COPY_FULL_TEXT",
        ["PDF p.1, problem statement", "PDF pp.1-9, theorem and dimension assumptions"],
        "Shows under stated Hilbert-space assumptions that measures on closed subspaces have the trace-operator form, anchoring the constrained structure of quantum probability.",
        "The theorem requires its Hilbert-space, additivity, separability, and dimension assumptions and does not establish arbitrary relational probability models.",
    ),
    entry(
        "EXT-PBRO-MILZ-MODI-2021",
        "Simon Milz and Kavan Modi, 'Quantum Stochastic Processes and Quantum Non-Markovian Phenomena,' PRX Quantum 2 (2021): 030201.",
        "Quantum Stochastic Processes and Quantum Non-Markovian Phenomena",
        "10.1103/PRXQuantum.2.030201",
        "https://doi.org/10.1103/PRXQuantum.2.030201",
        "https://arxiv.org/pdf/2012.01894",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.62, section VII Conclusions"],
        "Provides a detailed operational treatment of multi-time quantum stochastic processes, interventions, memory, and process tensors relevant to PBRO's process-identifiability claims.",
        "The process description is quantum and tester-relative; restricted access can leave equivalence classes, and formal fit does not determine substrate ontology.",
    ),
    entry(
        "EXT-PBRO-PLAVALA-2023",
        "Martin Plávala, 'General Probabilistic Theories: An Introduction,' Physics Reports 1033 (2023): 1-64.",
        "General Probabilistic Theories: An Introduction",
        "10.1016/j.physrep.2023.09.001",
        "https://doi.org/10.1016/j.physrep.2023.09.001",
        "https://arxiv.org/pdf/2103.07469",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF sections 2-5, convex operational framework"],
        "Supplies a self-contained convex-operational framework spanning classical, quantum, and other probabilistic theories, with explicit state, effect, and measurement structure.",
        "GPT compatibility is not uniquely quantum and does not by itself warrant PBRO's physical interpretation, observer geometry, or claimed necessity.",
    ),
    entry(
        "EXT-PBRO-POLLOCK-2018",
        "Felix A. Pollock et al., 'Non-Markovian Quantum Processes: Complete Framework and Efficient Characterization,' Physical Review A 97 (2018): 012127.",
        "Non-Markovian Quantum Processes: Complete Framework and Efficient Characterization",
        "10.1103/PhysRevA.97.012127",
        "https://doi.org/10.1103/PhysRevA.97.012127",
        "https://arxiv.org/pdf/1512.00589",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.8, section V Discussion"],
        "Develops process-tensor reconstruction from experimentally accessible interventions and clarifies how temporal correlations can be represented and characterized.",
        "Operational completeness depends on the intervention/tester family; efficient forms are conditional expectations, not proof that restricted tests identify a unique process.",
    ),
    entry(
        "EXT-PBRO-SCHMID-2021",
        "David Schmid et al., 'Characterization of Noncontextuality in the Framework of Generalized Probabilistic Theories,' PRX Quantum 2 (2021): 010331.",
        "Characterization of Noncontextuality in the Framework of Generalized Probabilistic Theories",
        "10.1103/PRXQuantum.2.010331",
        "https://doi.org/10.1103/PRXQuantum.2.010331",
        "https://arxiv.org/pdf/1911.10386",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF pp.3-5, operational quotient and simplex embeddability"],
        "Makes operational equivalence and quotienting explicit and relates generalized noncontextuality to simplex embeddability in a prepare-measure GPT.",
        "The result is confined to its prepare-measure setting and includes a finite-ontic-state assumption for the geometric characterization; it is not a general ontology theorem.",
    ),
    entry(
        "EXT-PBRO-SPEKKENS-2005",
        "Robert W. Spekkens, 'Contextuality for Preparations, Transformations, and Unsharp Measurements,' Physical Review A 71 (2005): 052108.",
        "Contextuality for Preparations, Transformations, and Unsharp Measurements",
        "10.1103/PhysRevA.71.052108",
        "https://doi.org/10.1103/PhysRevA.71.052108",
        "https://arxiv.org/pdf/quant-ph/0406166",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.14, section IX Conclusions"],
        "Generalizes operational contextuality to preparations, transformations, and unsharp measurements, strengthening the bridge between equivalence classes and nonclassical models.",
        "Operational equivalences must be experimentally and procedurally justified; contextuality does not by itself identify a unique quantum substrate or PBRO mechanism.",
    ),
    entry(
        "EXT-PBRO-SCHLOSSHAUER-2005",
        "Maximilian Schlosshauer, 'Decoherence, the Measurement Problem, and Interpretations of Quantum Mechanics,' Reviews of Modern Physics 76 (2005): 1267-1305.",
        "Decoherence, the Measurement Problem, and Interpretations of Quantum Mechanics",
        "10.1103/RevModPhys.76.1267",
        "https://doi.org/10.1103/RevModPhys.76.1267",
        "https://arxiv.org/pdf/quant-ph/0312059",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.37, section V Concluding Remarks"],
        "Clarifies what environment-induced decoherence explains and how those results interact with competing interpretations of quantum mechanics.",
        "Decoherence suppresses interference in reduced descriptions but does not by itself solve the measurement problem, select one interpretation, or prove PBRO.",
    ),
    entry(
        "EXT-PBRO-ZUREK-2009",
        "Wojciech H. Zurek, 'Quantum Darwinism,' Nature Physics 5 (2009): 181-188.",
        "Quantum Darwinism",
        "10.1038/nphys1202",
        "https://doi.org/10.1038/nphys1202",
        "https://arxiv.org/pdf/0903.5082",
        "AUTHOR_PREPRINT_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.9, section V Discussion"],
        "Offers an adjacent account in which redundant environmental records make selected quantum information accessible to many observers.",
        "Quantum Darwinism has additional dynamical and redundancy assumptions and does not establish PBRO's broader observer-relative probability ontology or close the measurement problem by itself.",
    ),
    entry(
        "EXT-EBC-ANANNY-CRAWFORD-2018",
        "Mike Ananny and Kate Crawford, 'Seeing without Knowing: Limitations of the Transparency Ideal and Its Application to Algorithmic Accountability,' New Media & Society 20, no. 3 (2018): 973-989.",
        "Seeing without Knowing: Limitations of the Transparency Ideal and Its Application to Algorithmic Accountability",
        "10.1177/1461444816676645",
        "https://doi.org/10.1177/1461444816676645",
        "",
        "PUBLISHER_METADATA_AND_ABSTRACT_FULL_TEXT_ACCESS_LIMITED",
        ["Publisher record, Abstract"],
        "Provides a direct limitation on equating visibility or disclosure with understanding and accountability, relevant to EBC's boundary-certificate claims.",
        "The argument is conceptual and normative, not proof that a typed runtime certificate produces legitimacy, safety, or effective social accountability; full text was access-limited here.",
    ),
    entry(
        "EXT-EBC-ASHBY-1956",
        "W. Ross Ashby, An Introduction to Cybernetics (New York: Wiley, 1956).",
        "An Introduction to Cybernetics",
        "10.5962/bhl.title.5851",
        "https://www.biodiversitylibrary.org/item/26977",
        "",
        "OFFICIAL_DIGITAL_BOOK_RECORD_FULL_TEXT_NOT_EXTRACTED",
        ["Biodiversity Heritage Library item and contents"],
        "Supplies the cybernetic foundations of variety, regulation, feedback, and state-transition analysis used by EBC's controllability analogy.",
        "The book's formal and pedagogical cybernetics does not establish political legitimacy, historical mechanism, or a universal law of epistemic control; a complete text extraction was not performed.",
        identity_note="BHL DOI resolves a pre-existing title-only seed record.",
    ),
    entry(
        "EXT-EBC-CONANT-ASHBY-1970",
        "Roger C. Conant and W. Ross Ashby, 'Every Good Regulator of a System Must Be a Model of That System,' International Journal of Systems Science 1, no. 2 (1970): 89-97.",
        "Every Good Regulator of a System Must Be a Model of That System",
        "10.1080/00207727008920220",
        "https://doi.org/10.1080/00207727008920220",
        "https://theisticscience.com/papers/tree/BioRegulation/Conant-IJSS1970.pdf",
        "PUBLISHED_COPY_FULL_TEXT",
        ["PDF pp.1-2, theorem setup", "PDF p.10, section 5 Discussion"],
        "Provides a conditional theorem relating maximally successful, simple regulation to a model/homomorphic image of the regulated system.",
        "Its assumptions and technical sense of model must be retained; it does not establish that every social controller has complete knowledge or legitimate authority.",
    ),
    entry(
        "EXT-EBC-BOWKER-STAR-1999",
        "Geoffrey C. Bowker and Susan Leigh Star, Sorting Things Out: Classification and Its Consequences (MIT Press, 1999).",
        "Sorting Things Out: Classification and Its Consequences",
        "10.7551/mitpress/6352.001.0001",
        "https://mitpress.mit.edu/9780262522953/sorting-things-out/",
        "",
        "PUBLISHER_DESCRIPTION_FULL_TEXT_ACCESS_LIMITED",
        ["MIT Press description and bibliographic record"],
        "Provides sustained historical and sociotechnical cases showing how categories and standards shape information infrastructures, visibility, and social consequences.",
        "The qualitative cases do not prove a formal epistemic controller or universal causal mechanism, and the full book was not available for appraisal in this pass.",
    ),
    entry(
        "EXT-EBC-CHWE-2001",
        "Michael Suk-Young Chwe, Rational Ritual: Culture, Coordination, and Common Knowledge (Princeton University Press, 2001; paperback ed. 2013).",
        "Rational Ritual: Culture, Coordination, and Common Knowledge",
        "10.23943/princeton/9780691158280.001.0001",
        "https://doi.org/10.23943/princeton/9780691158280.001.0001",
        "",
        "PUBLISHER_PREVIEW_FULL_TEXT_ACCESS_LIMITED",
        ["Publisher catalog description and contents"],
        "Develops a coordination account of public rituals and common knowledge relevant to how information boundaries reshape reachable collective action.",
        "Its game-theoretic and interpretive cases do not establish a universal censorship mechanism or EBC's complete controllability model; full text remained access-limited.",
    ),
    entry(
        "EXT-EBC-CENTOLA-MACY-2007",
        "Damon Centola and Michael Macy, 'Complex Contagions and the Weakness of Long Ties,' American Journal of Sociology 113, no. 3 (2007): 702-734.",
        "Complex Contagions and the Weakness of Long Ties",
        "10.1086/521848",
        "https://doi.org/10.1086/521848",
        "https://snap.stanford.edu/class/cs224w-readings/centola10behavior.pdf",
        "INSTITUTIONAL_COURSE_COPY_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF pp.27-30, Discussion and Conclusion"],
        "Shows analytically and computationally that behaviors requiring reinforcement from multiple sources can diffuse differently from simple information or disease contagion.",
        "The model and supporting cases do not imply that all knowledge, belief, or political action follows complex-contagion dynamics.",
    ),
    entry(
        "EXT-EBC-DARNTON-1995",
        "Robert Darnton, 'Censorship, a Comparative View: France, 1789-East Germany, 1989,' Representations 49 (1995): 40-60.",
        "Censorship, a Comparative View: France, 1789-East Germany, 1989",
        "10.1525/rep.1995.49.1.99p0261p",
        "https://doi.org/10.1525/rep.1995.49.1.99p0261p",
        "https://dash.harvard.edu/bitstreams/7312037c-83d7-6bd4-e053-0100007fdf3b/download",
        "INSTITUTIONAL_REPOSITORY_WEB_RENDERED_FULL_TEXT",
        ["Repository PDF pp.1-2, comparative framing", "Repository PDF pp.19-21, comparison and limits"],
        "Provides a source-based comparison of censorship practices in revolutionary France and East Germany, directly relevant to EBCL's bounded comparative method.",
        "Two historically specific cases are not a representative cross-national sample and cannot support a unitary or universal censorship mechanism.",
        identity_note="The staged DOI 10.2307/2928758 resolves to an unrelated article; the verified published DOI is 10.1525/rep.1995.49.1.99p0261p (JSTOR 10.2307/2928748).",
    ),
    entry(
        "EXT-EBC-FRICKER-2007",
        "Miranda Fricker, Epistemic Injustice: Power and the Ethics of Knowing (Oxford University Press, 2007).",
        "Epistemic Injustice: Power and the Ethics of Knowing",
        "10.1093/acprof:oso/9780198237907.001.0001",
        "https://academic.oup.com/book/32817",
        "",
        "PUBLISHER_ABSTRACT_AND_CONTENTS_FULL_TEXT_ACCESS_LIMITED",
        ["Publisher abstract", "Publisher contents, chapters 1 and 7"],
        "Provides the normative concepts of testimonial and hermeneutical injustice and makes power within epistemic practice explicit.",
        "The normative framework is not a quantitative model of controllability and does not authorize social control; full text remained access-limited in this pass.",
        identity_note="Book-level DOI replaces the staged chapter-level DOI candidate.",
    ),
    entry(
        "EXT-EBC-GRANOVETTER-1978",
        "Mark Granovetter, 'Threshold Models of Collective Behavior,' American Journal of Sociology 83, no. 6 (1978): 1420-1443.",
        "Threshold Models of Collective Behavior",
        "10.1086/226707",
        "https://doi.org/10.1086/226707",
        "https://snap.stanford.edu/class/cs224w-readings/granovetter78threshold.pdf",
        "INSTITUTIONAL_COURSE_COPY_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF pp.2-8, threshold model", "PDF pp.20-24, implications and tests"],
        "Provides a formal bridge from heterogeneous individual thresholds to collective outcomes and warns that similar average preferences can yield different equilibria.",
        "The binary-choice, rational-response, and threshold-distribution assumptions must be declared; aggregate outcomes do not establish shared intent or norms.",
    ),
    entry(
        "EXT-EBC-KING-PAN-ROBERTS-2013",
        "Gary King, Jennifer Pan, and Margaret E. Roberts, 'How Censorship in China Allows Government Criticism but Silences Collective Expression,' American Political Science Review 107, no. 2 (2013): 326-343.",
        "How Censorship in China Allows Government Criticism but Silences Collective Expression",
        "10.1017/S0003055413000014",
        "https://doi.org/10.1017/S0003055413000014",
        "https://gking.harvard.edu/files/censored.pdf",
        "AUTHOR_HOSTED_PUBLISHED_COPY_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.5, Limitations", "PDF p.14, Concluding Remarks"],
        "Provides large-scale, multi-source empirical evidence that censorship probability in the studied Chinese platforms tracks collective-action potential more than criticism alone.",
        "The evidence is bounded to the studied country, platforms, period, acquisition process, and deleted-post outcome; it does not establish a universal intent or mechanism.",
    ),
    entry(
        "EXT-EBC-KING-PAN-ROBERTS-2017",
        "Gary King, Jennifer Pan, and Margaret E. Roberts, 'How the Chinese Government Fabricates Social Media Posts for Strategic Distraction, Not Engaged Argument,' American Political Science Review 111, no. 3 (2017): 484-501.",
        "How the Chinese Government Fabricates Social Media Posts for Strategic Distraction, Not Engaged Argument",
        "10.1017/S0003055417000144",
        "https://doi.org/10.1017/S0003055417000144",
        "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4662DB26E2685BAF1485F14369BD137C/S0003055417000144a.pdf/div-class-title-how-the-chinese-government-fabricates-social-media-posts-for-strategic-distraction-not-engaged-argument-div.pdf",
        "PUBLISHER_OPEN_COPY_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF p.14, Concluding Remarks"],
        "Uses leaked records and large-scale text analysis to argue that the studied operation emphasized distraction and cheerleading rather than direct argument.",
        "The strategy and inferred purpose are bounded to one operation and period; they cannot be generalized to all states, platforms, or information-control practices.",
    ),
    entry(
        "EXT-EBC-ROBERTS-2018",
        "Margaret E. Roberts, Censored: Distraction and Diversion Inside China's Great Firewall (Princeton University Press, 2018).",
        "Censored: Distraction and Diversion Inside China's Great Firewall",
        "10.23943/9781400890057",
        "https://doi.org/10.23943/9781400890057",
        "",
        "PUBLISHER_DESCRIPTION_FULL_TEXT_ACCESS_LIMITED",
        ["Publisher description and bibliographic metadata"],
        "Synthesizes friction, fear, and flooding as distinct mechanisms of information control in contemporary China and connects censorship to behavioral diversion.",
        "The China-centered synthesis does not establish a universal controller architecture, equivalent mechanisms across regimes, or the efficacy of any proposed runtime boundary.",
    ),
    entry(
        "EXT-EBC-SCOTT-1998",
        "James C. Scott, Seeing Like a State: How Certain Schemes to Improve the Human Condition Have Failed (Yale University Press, 1998).",
        "Seeing Like a State: How Certain Schemes to Improve the Human Condition Have Failed",
        "",
        "https://yalebooks.yale.edu/book/9780300246759/seeing-like-a-state",
        "",
        "PUBLISHER_DESCRIPTION_AND_EXCERPT_FULL_TEXT_ACCESS_LIMITED",
        ["Yale University Press description", "Publisher-authorized excerpt on local land tenure"],
        "Provides a comparative account of state legibility, simplification, and high-modernist failure relevant to the risks of imposing one administrative observer frame.",
        "The cases do not show that all state models or simplifications fail, and the book is not a formal theorem of observer geometry; full text remained access-limited.",
        identity_note="The staged DOI 10.2307/20048980 identifies a review, not the book; the canonical book record is publisher/ISBN based.",
    ),
    entry(
        "EXT-EBC-STAR-GRIESEMER-1989",
        "Susan Leigh Star and James R. Griesemer, 'Institutional Ecology, Translations and Boundary Objects: Amateurs and Professionals in Berkeley's Museum of Vertebrate Zoology, 1907-39,' Social Studies of Science 19, no. 3 (1989): 387-420.",
        "Institutional Ecology, Translations and Boundary Objects",
        "10.1177/030631289019003001",
        "https://doi.org/10.1177/030631289019003001",
        "https://criticalmanagement.uniud.it/fileadmin/user_upload/documents/Star__Griesemer_1989.pdf",
        "INSTITUTIONAL_COPY_FULL_TEXT",
        ["PDF p.1, Abstract", "PDF pp.22-28, boundary-object types and Summary"],
        "Shows how heterogeneous actors can coordinate through standardized methods and boundary objects that retain identity while supporting different local uses.",
        "Interoperability does not imply consensus, truth, equal power, or lossless translation, and the result is grounded in a specific historical case.",
        identity_note="Verified DOI resolves a pre-existing title-only seed record.",
    ),
    entry(
        "EXT-EBCL-ANNUS-2010",
        "Amar Annus, 'On the Origin of Watchers: A Comparative Study of the Antediluvian Wisdom in Mesopotamian and Jewish Traditions,' Journal for the Study of the Pseudepigrapha 19, no. 4 (2010): 277-320.",
        "On the Origin of Watchers: A Comparative Study of the Antediluvian Wisdom in Mesopotamian and Jewish Traditions",
        "10.1177/0951820710373978",
        "https://doi.org/10.1177/0951820710373978",
        "",
        "PUBLISHER_METADATA_AND_ABSTRACT_FULL_TEXT_ACCESS_LIMITED",
        ["Publisher metadata and abstract"],
        "Provides a specialist comparative argument relating the Watchers tradition to Mesopotamian antediluvian-sage traditions, directly relevant to source appraisal of the Enochic pilot.",
        "Comparative parallels do not alone establish direct borrowing, a single transmission path, historical fact, or any metaphysical claim; full text remained access-limited.",
    ),
    entry(
        "EXT-EBCL-MCELLIGOTT-2014",
        "Anthony McElligott, Rethinking the Weimar Republic: Authority and Authoritarianism, 1916-1936 (Bloomsbury Academic, 2014).",
        "Rethinking the Weimar Republic: Authority and Authoritarianism, 1916-1936",
        "10.5040/9781849662604",
        "https://doi.org/10.5040/9781849662604",
        "",
        "PUBLISHER_METADATA_AND_CONTENTS_FULL_TEXT_ACCESS_LIMITED",
        ["Bloomsbury bibliographic record and contents"],
        "Supplies a modern secondary synthesis of authority, authoritarianism, and institutional change across the Weimar period for checking the historical pilot's framing.",
        "A secondary monograph cannot substitute for direct primary-source inspection, does not validate the pilot coding, and full text remained access-limited in this pass.",
    ),
    entry(
        "EXT-EBCL-REED-2005",
        "Annette Yoshiko Reed, Fallen Angels and the History of Judaism and Christianity: The Reception of Enochic Literature (Cambridge University Press, 2005).",
        "Fallen Angels and the History of Judaism and Christianity: The Reception of Enochic Literature",
        "10.1017/CBO9780511499104",
        "https://doi.org/10.1017/CBO9780511499104",
        "https://assets.cambridge.org/97805218/53781/excerpt/9780521853781_excerpt.pdf",
        "PUBLISHER_EXCERPT_FULL_TEXT_ACCESS_LIMITED",
        ["Publisher contents", "Publisher excerpt, introduction and chapter 1 opening"],
        "Provides a reception history of Enochic literature across Jewish and Christian contexts and a specialist map of changing interpretation, canonization, and reuse.",
        "The wide reception history does not establish one continuous tradition, validate every extracted proposition, or support metaphysical claims; only the publisher excerpt was available.",
    ),
]


OBSERVED_PDF_EVIDENCE = {
    "EXT-EBC-CENTOLA-MACY-2007": (33, "baab6ac1d1553c27f19cc373719fa9b566452fa7050fba1d4619b51b35acf61e"),
    "EXT-EBC-CONANT-ASHBY-1970": (10, "1e36b2432c2bebd973e34ae8698329bb58a447738236eff49c50520637118cd4"),
    "EXT-EBC-GRANOVETTER-1978": (25, "681eb2c5f5a3816291f062a3cd5413e084f1891b716b0164189cc82faa632885"),
    "EXT-EBC-KING-PAN-ROBERTS-2013": (18, "1238a5522defaa33d187fa847a3fa9f66684189d100ba0b60bc3ff9f02d7c562"),
    "EXT-EBC-KING-PAN-ROBERTS-2017": (18, "343314f9f79b4cc1e6deb726f9addf64fa35593dc933c21621ad4f610aa10306"),
    "EXT-EBC-STAR-GRIESEMER-1989": (35, "af2cfe92aae5dd4d4a2479f0c235511c33138f9b2a1ee3ce0efe508889f8329a"),
    "EXT-PBRO-ABRAMSKY-BRANDENBURGER-2011": (33, "a06560481dd4dfdd91f0d031221be1aa1152e3cd5d15300e1a08c9f8df7f1f48"),
    "EXT-PBRO-BARRETT-2007": (24, "f0e160569e6a7bc60f729c1c2ca41fc3be091c4d9743802b1dfad9c2e1412e0d"),
    "EXT-PBRO-BLACKWELL-1953": (8, "f490b8395187edc34ab46a3d45455f1f59cbbc9632964c63218a2f4c8ba8cd1d"),
    "EXT-PBRO-BUDRONI-2022": (68, "c117b5e8cf3134bccabc5b997f12df5704e15c0a30cad0edc557b584c147c51d"),
    "EXT-PBRO-CHIRIBELLA-2009": (23, "18f8af26f5da951f44ec971038c5bbbfd06773f9ad009dce8d654f54e760f558"),
    "EXT-PBRO-FINE-1982": (5, "d2af36c481ab1e10e14f9af146db2308f8e480352360eb5e22edea092fb74294"),
    "EXT-PBRO-MILZ-MODI-2021": (69, "d070eb1b8cc2e4e8d39614a530bf69c1adb998ff756ddb7a6f9d3facbba2520a"),
    "EXT-PBRO-PLAVALA-2023": (76, "417ab5d076e3e74dc226cbcfed955b875c4b4974673dea0f924797f288470348"),
    "EXT-PBRO-POLLOCK-2018": (14, "67b2e293fae23007e96b9d57356a079ac3057283eb8c814aa8b48da6dd8bb848"),
    "EXT-PBRO-SCHLOSSHAUER-2005": (41, "758dd64e0796a2bba5a6bdacecf40fb1855fda27c39a490396ac157209e3b63e"),
    "EXT-PBRO-SCHMID-2021": (12, "1a035d112f33fe692b33c5ff7d0786e08375307dba50c49b82af400bd0ebf2b6"),
    "EXT-PBRO-SPEKKENS-2005": (18, "8dfc71bd8fc8b44ebd35666872d12353ff316b0b8ae71c9d46fe471e426febbc"),
    "EXT-PBRO-ZUREK-2009": (10, "1c887b195b8b2e23ccc436e153fc4e7506c75aa7f8ae997ca2da4e6489b9fd17"),
    "EXT-PHF-ALAM-2023": (19, "a57e27a274335660a1861b39c845a3c11ebb8cf41cfef7de6c5326e4d42f3f64"),
    "EXT-PHF-ASSRAN-2023": (17, "eddbdc093eb4d48662bcf4fbd1c6735ccd606205cc9070977ce317d68aff3941"),
    "EXT-PHF-FRADY-2020": (21, "291e10cc4a0f9fcacde94639f8fbc65e69ced2a4994ed7bac1ff00ad5d59c55f"),
    "EXT-PHF-GANESAN-2021": (25, "69f589cc8cc4b87a76e51b1028ba72913f9a5b341ceeb427f8cfeca3ed521373"),
    "EXT-PHF-HOWARD-2023": (28, "a58e54534f84c4c0412d92619a07e01862854cf26f9d511d114422677a5e7074"),
    "EXT-PHF-HOWARD-2025": (25, "819d8e6a56b5a64143a1ae1b394d4188083cde947809e112d31f3f9a7d9bc10d"),
    "EXT-PHF-JAEGLE-2021": (14, "2224ebda9316eddb3fe5e88ca28f093d1ce4f6f5ef4404f1705653c6beb7ba67"),
    "EXT-PHF-KANERVA-2009": (32, "2e738be5958fb9192346fc8a47bf7880e78a316a78e4c526de3c56467cf14d47"),
    "EXT-PHF-KLEYKO-I-2022": (31, "7092266babef3496e03fd8d916ae15017956b0c65f65f5951901c1810ade9f6b"),
    "EXT-PHF-KLEYKO-II-2023": (37, "7597d6fc3d83e40939b2fb7361b7ff8f839098eaa275c538265b2f8a4b0a0635"),
    "EXT-PHF-LEE-2019": (10, "965aee34a80935c775156bf96c059e74a226282cbcaee69eb6f9cf6f2603525d"),
    "EXT-PHF-LITTMAN-2001": (14, "0d9199d40bab3dc468fb95e52d5e4bf9a78e07c6a63250397d336bda215d17b8"),
    "EXT-PHF-NICKEL-2016": (7, "2a4fbc49943a32f27e658815db61caa0ef8a58e8b9597531ea99b42c03297c0a"),
    "EXT-PHF-PLATE-1995": (19, "ed3074d802c70a9eb9be6afeb8b57194e71f83337127afece12a0c8c3aca8361"),
    "EXT-PHF-ZAHEER-2017": (11, "ae1e9a4655b8ada5292b3dd3558dd7e18b05913106ebc36bf9f609c917f163c0"),
}

WEB_RENDERED_FULL_TEXT_IDS = {
    "EXT-PHF-PERDIKARIS-2017",
    "EXT-PBRO-GLEASON-1957",
    "EXT-EBC-DARNTON-1995",
}

EXISTING_SEED_IDENTITIES = {
    "EXT-PHF-HOWARD-2025": ["EXT-DOI-10-48550-ARXIV-2410-14764"],
    "EXT-PHF-LITTMAN-2001": ["EXT-UNRES-B96B28B51A7D"],
    "EXT-PBRO-BLACKWELL-1953": ["EXT-DOI-10-1214-AOMS-1177729032"],
    "EXT-EBC-ASHBY-1956": ["EXT-UNRES-29D588482D45"],
    "EXT-EBC-CONANT-ASHBY-1970": ["EXT-DOI-10-1080-00207727008920220"],
    "EXT-EBC-BOWKER-STAR-1999": ["EXT-DOI-10-7551-MITPRESS-6352-001-0001"],
    "EXT-EBC-FRICKER-2007": ["EXT-DOI-10-1093-ACPROF-OSO-9780198237907-001-0001"],
    "EXT-EBC-STAR-GRIESEMER-1989": ["EXT-UNRES-5B93B5DDE026"],
}

EXCERPT_ANCHORS = {
    "EXT-PHF-PLATE-1995": ("PDF p.1", "complex compositional structure in distributed representations"),
    "EXT-PHF-KANERVA-2009": ("PDF p.1", "high-dimensional random vectors"),
    "EXT-PHF-ASSRAN-2023": ("PDF p.1", "joint-embedding predictive architecture"),
    "EXT-PHF-FRADY-2020": ("PDF p.1", "factor high-dimensional distributed representations"),
    "EXT-PHF-JAEGLE-2021": ("PDF p.1", "tight latent bottleneck"),
    "EXT-PHF-LEE-2019": ("PDF p.1", "model interactions among elements"),
    "EXT-PHF-LITTMAN-2001": ("PDF p.1", "multi-step, action-conditional predictions"),
    "EXT-PHF-PERDIKARIS-2017": ("HTML Abstract", "wrong trends and erroneous predictions"),
    "EXT-PBRO-ABRAMSKY-BRANDENBURGER-2011": ("PDF p.1", "obstructions to the existence of global sections"),
    "EXT-PBRO-BARRETT-2007": ("PDF p.1", "a variety of probabilistic theories"),
    "EXT-PBRO-CHIRIBELLA-2009": ("PDF p.1", "concepts of quantum comb"),
    "EXT-PBRO-FINE-1982": ("PDF p.1", "one joint distribution for all observables"),
    "EXT-PBRO-MILZ-MODI-2021": ("PDF p.1", "quantum stochastic processes"),
    "EXT-PBRO-POLLOCK-2018": ("PDF p.1", "experimentally accessible quantities"),
    "EXT-PBRO-SCHMID-2021": ("PDF p.1", "quotienting relative to operational equivalences"),
    "EXT-PBRO-SPEKKENS-2005": ("PDF p.1", "operational definition of contextuality"),
    "EXT-PBRO-ZUREK-2009": ("PDF p.1", "multiple records of selected states"),
    "EXT-EBC-CONANT-ASHBY-1970": ("PDF p.1", "maximally both successful and simple"),
    "EXT-EBC-CENTOLA-MACY-2007": ("PDF p.1", "affirmation from multiple sources"),
    "EXT-EBC-GRANOVETTER-1978": ("PDF p.1", "frequency distribution of thresholds"),
    "EXT-EBC-KING-PAN-ROBERTS-2013": ("PDF p.1", "silences collective expression"),
    "EXT-EBC-KING-PAN-ROBERTS-2017": ("PDF p.1", "distract the public and change the subject"),
    "EXT-EBC-STAR-GRIESEMER-1989": ("PDF p.1", "adaptable to different viewpoints"),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows),
        encoding="utf-8",
    )


def verify_parent_hashes() -> None:
    for rel, expected in PARENT_HASHES.items():
        observed = sha256(ROOT / rel)
        if observed != expected:
            raise RuntimeError(f"parent hash mismatch for {rel}: {observed} != {expected}")


def build() -> None:
    verify_parent_hashes()
    candidates = read_jsonl(PARENT / "phf-pbro-ebcl-priority-reading-candidates.jsonl")
    claims = read_jsonl(PARENT / "phf-pbro-ebcl-claim-fragments.jsonl")
    metadata = {row["source_id"]: row for row in SOURCES}
    candidate_by_id = {row["external_source_id"]: row for row in candidates}
    if len(candidates) != 48 or len(metadata) != 48 or set(candidate_by_id) != set(metadata):
        raise RuntimeError("the appraisal must cover each of the 48 staged candidates exactly once")

    PACKAGE.mkdir(parents=True, exist_ok=True)

    source_registry = []
    appraisals = []
    identity_rows = []
    dedup_rows = []
    reading_list = []
    unresolved = []
    for sid in sorted(metadata):
        source = metadata[sid]
        candidate = candidate_by_id[sid]
        pdf = OBSERVED_PDF_EVIDENCE.get(sid)
        full_text = bool(pdf or sid in WEB_RENDERED_FULL_TEXT_IDS)
        identity_status = "VERIFIED_TITLE_AUTHOR_AND_CANONICAL_RECORD"
        if sid == "EXT-EBC-DARNTON-1995":
            identity_status = "VERIFIED_WITH_INCORRECT_STAGED_DOI_CORRECTED"
        elif sid in {"EXT-EBC-SCOTT-1998", "EXT-EBC-FRICKER-2007"}:
            identity_status = "VERIFIED_WITH_STAGED_IDENTITY_SCOPE_CORRECTED"
        elif source["doi"]:
            identity_status = "VERIFIED_CANONICAL_DOI_TITLE_AND_AUTHOR"

        registry_row = {
            "source_id": sid,
            "source_family": candidate["source_family"],
            "candidate_node_ids": candidate["candidate_node_ids"],
            "citation": source["citation"],
            "title": source["title"],
            "doi": source["doi"],
            "landing_page_url": source["landing_page_url"],
            "full_text_url": source["full_text_url"],
            "full_text_access": source["full_text_access"],
            "full_text_sha256": pdf[1] if pdf else "",
            "full_text_page_count": pdf[0] if pdf else None,
            "fit_class": candidate["fit_class"],
            "priority": candidate["priority"],
            "identity_status": identity_status,
            "identity_note": source["identity_note"],
            "existing_seed_source_ids": EXISTING_SEED_IDENTITIES.get(sid, []),
            "route_status": "READING_LIST_CANDIDATE_NOT_SUPPORT",
            "typed_edge_created": False,
            "warrant_status": "NO_WARRANT",
        }
        source_registry.append(registry_row)

        decision = "CORE_CANDIDATE_NOT_SUPPORT" if candidate["priority"] == 1 else "SUPPLEMENTAL_CANDIDATE_NOT_SUPPORT"
        if not full_text:
            decision = "ACCESS_LIMITED_CANDIDATE_NOT_SUPPORT"
        appraisals.append({
            "source_id": sid,
            "source_family": candidate["source_family"],
            "candidate_node_ids": candidate["candidate_node_ids"],
            "fit_class": candidate["fit_class"],
            "full_text_status": "FULL_TEXT_APPRAISED" if full_text else "ACCESS_LIMITED_METADATA_OR_PREVIEW_APPRAISED",
            "decision": decision,
            "claim_fit": source["claim_fit"],
            "limitation": source["limitation"],
            "locators": source["locators"],
            "typed_edge_created": False,
            "warrant_status": "NO_WARRANT",
        })
        identity_rows.append({
            "source_id": sid,
            "staged_citation_candidate": candidate["citation_candidate"],
            "staged_doi_candidate": candidate["doi_candidate"],
            "canonical_title": source["title"],
            "canonical_doi": source["doi"],
            "canonical_landing_page_url": source["landing_page_url"],
            "identity_status": identity_status,
            "identity_note": source["identity_note"],
        })
        dedup_rows.append({
            "staged_source_id": sid,
            "canonical_appraisal_source_id": sid,
            "existing_seed_source_ids": EXISTING_SEED_IDENTITIES.get(sid, []),
            "in_queue_duplicate_source_ids": [],
            "deduplication_status": "LINK_TO_EXISTING_SEED_IDENTITY" if sid in EXISTING_SEED_IDENTITIES else "NEW_TO_SEED_REGISTRY",
            "merge_performed": False,
            "typed_edge_created": False,
            "warrant_status": "NO_WARRANT",
        })
        reading_list.append({
            "reading_id": f"READ-{sid}",
            "source_id": sid,
            "source_family": candidate["source_family"],
            "priority": candidate["priority"],
            "candidate_node_ids": candidate["candidate_node_ids"],
            "roles": [candidate["fit_class"]],
            "citation": source["citation"],
            "purpose": source["claim_fit"],
            "read_first": source["locators"],
            "do_not_infer": source["limitation"],
            "support_status": "CANDIDATE_ONLY_NO_TYPED_EDGE_NO_WARRANT",
        })
        if not full_text:
            unresolved.append({
                "issue_id": f"ACCESS-{sid}",
                "source_id": sid,
                "subject": source["title"],
                "state": "FULL_TEXT_NOT_APPRAISED_ACCESS_LIMITED",
                "detail": source["limitation"],
                "next_action": "Obtain a lawful complete copy and repeat page-level appraisal before any source-edge proposal.",
            })

    unresolved.extend([
        {
            "issue_id": "RESOLVED-DARNTON-DOI",
            "source_id": "EXT-EBC-DARNTON-1995",
            "subject": "Darnton 1995 DOI identity",
            "state": "RESOLVED_INCORRECT_STAGED_DOI_REPLACED",
            "detail": "10.2307/2928758 is unrelated. The verified published DOI is 10.1525/rep.1995.49.1.99p0261p; JSTOR also identifies the article as 10.2307/2928748.",
            "next_action": "Carry the corrected DOI into any later source-edge proposal.",
        },
        {
            "issue_id": "RESOLVED-SCOTT-BOOK-IDENTITY",
            "source_id": "EXT-EBC-SCOTT-1998",
            "subject": "Scott 1998 book versus review DOI",
            "state": "RESOLVED_STAGED_DOI_WAS_BOOK_REVIEW",
            "detail": "10.2307/20048980 identifies a review rather than the monograph. The canonical source is the Yale University Press book record keyed by title and ISBN.",
            "next_action": "Do not attach the review DOI to the book in the graph.",
        },
        {
            "issue_id": "RESOLVED-FRICKER-BOOK-IDENTITY",
            "source_id": "EXT-EBC-FRICKER-2007",
            "subject": "Fricker 2007 book versus chapter DOI",
            "state": "RESOLVED_STAGED_DOI_WAS_CHAPTER_LEVEL",
            "detail": "The staged DOI identifies a chapter-level object. The canonical monograph identity is 10.1093/acprof:oso/9780198237907.001.0001.",
            "next_action": "Use the monograph DOI for book-level source-edge proposals and a chapter DOI only for a specifically appraised chapter claim.",
        },
    ])

    claim_readback = [{
        "claim_id": row["claim_id"],
        "source_id": row["source_id"],
        "claim_summary": row["claim_summary"],
        "claim_type": row["claim_type"],
        "claim_boundary": row["claim_boundary"],
        "candidate_node_ids": row["candidate_node_ids"],
        "support_status": row["support_status"],
        "typed_edge_created": False,
        "warrant_status": "NO_WARRANT_EXTERNAL_APPRAISAL_COMPLETE_EDGE_REVIEW_PENDING",
    } for row in claims]

    excerpts = [{
        "excerpt_id": f"EXCERPT-PPE-{index:02d}",
        "source_id": sid,
        "source_family": candidate_by_id[sid]["source_family"],
        "locator": EXCERPT_ANCHORS[sid][0],
        "short_verbatim_anchor": EXCERPT_ANCHORS[sid][1],
        "use": "LOCATOR_ANCHOR_ONLY_NOT_SUPPORT",
    } for index, sid in enumerate(sorted(EXCERPT_ANCHORS), start=1)]

    coverage: dict[tuple[str, str], list[str]] = defaultdict(list)
    for row in source_registry:
        coverage[(row["source_family"], row["fit_class"])].append(row["source_id"])
    role_coverage = []
    for index, ((family, role), source_ids) in enumerate(sorted(coverage.items()), start=1):
        full_ids = [sid for sid in source_ids if sid in OBSERVED_PDF_EVIDENCE or sid in WEB_RENDERED_FULL_TEXT_IDS]
        role_coverage.append({
            "review_role_id": f"EXT-ROLE-PPE-{index:02d}",
            "source_family": family,
            "role": role,
            "source_ids": source_ids,
            "full_text_source_ids": full_ids,
            "coverage": "FULL_TEXT_CANDIDATE_COVERED_NOT_WARRANTED" if full_ids else "ACCESS_LIMITED_CANDIDATE_COVERED_NOT_WARRANTED",
        })

    search_execution = []
    for family in ["PHF", "PBRO", "EBC_EBCL"]:
        ids = [row["source_id"] for row in source_registry if row["source_family"] == family]
        full_ids = [sid for sid in ids if sid in OBSERVED_PDF_EVIDENCE or sid in WEB_RENDERED_FULL_TEXT_IDS]
        search_execution.extend([
            {
                "search_id": f"SEARCH-PPE-{family}-IDENTITY",
                "source_family": family,
                "query_family": "exact title author DOI arXiv proceedings publisher identity",
                "surfaces": ["Crossref", "arXiv", "official proceedings", "publisher records", "institutional repositories"],
                "result_source_ids": ids,
                "execution_date": EXECUTION_DATE,
                "scope": "BOUNDED_CANDIDATE_RESOLUTION_NOT_SYSTEMATIC_REVIEW",
            },
            {
                "search_id": f"SEARCH-PPE-{family}-FULLTEXT",
                "source_family": family,
                "query_family": "lawful primary or author full text and page-level locator appraisal",
                "surfaces": ["arXiv", "official proceedings", "publisher open text", "author copies", "institutional repositories"],
                "result_source_ids": full_ids,
                "execution_date": EXECUTION_DATE,
                "scope": "BOUNDED_CANDIDATE_FULL_TEXT_APPRAISAL_NOT_SYSTEMATIC_REVIEW",
            },
        ])

    counts = {
        "staged_candidates": len(candidates),
        "canonical_appraisal_sources": len(source_registry),
        "source_families": len({row["source_family"] for row in source_registry}),
        "phf_sources": sum(row["source_family"] == "PHF" for row in source_registry),
        "pbro_sources": sum(row["source_family"] == "PBRO" for row in source_registry),
        "ebc_ebcl_sources": sum(row["source_family"] == "EBC_EBCL" for row in source_registry),
        "priority_1_sources": sum(row["priority"] == 1 for row in source_registry),
        "priority_2_sources": sum(row["priority"] == 2 for row in source_registry),
        "full_text_sources_appraised": sum(row["full_text_status"] == "FULL_TEXT_APPRAISED" for row in appraisals),
        "access_limited_sources_appraised": sum(row["full_text_status"] != "FULL_TEXT_APPRAISED" for row in appraisals),
        "downloaded_pdf_hashes_recorded": len(OBSERVED_PDF_EVIDENCE),
        "existing_seed_identities_linked": len(EXISTING_SEED_IDENTITIES),
        "new_to_seed_registry": len(candidates) - len(EXISTING_SEED_IDENTITIES),
        "in_queue_duplicate_merges": 0,
        "identity_corrections": 3,
        "claim_boundaries_read_back": len(claim_readback),
        "role_coverage_rows": len(role_coverage),
        "reading_list_entries": len(reading_list),
        "source_excerpts": len(excerpts),
        "unresolved_access_items": sum(row["state"] == "FULL_TEXT_NOT_APPRAISED_ACCESS_LIMITED" for row in unresolved),
        "resolved_identity_items": sum(row["state"].startswith("RESOLVED_") for row in unresolved),
        "typed_edges": 0,
        "edge_warrants": 0,
        "claim_warrants": 0,
        "node_warrants": 0,
        "graph_mutations": 0,
        "brittleness_recalculations": 0,
        "fault_changes": 0,
        "monograph_edits": 0,
    }

    contract = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "execution_date": EXECUTION_DATE,
        "parent_hashes": PARENT_HASHES,
        "search_scope": "BOUNDED_48_SOURCE_SEED_APPRAISAL_NOT_SYSTEMATIC_REVIEW",
        "authority": AUTHORITY,
        "prohibitions": [
            "Do not treat identity verification, deduplication, source retention, role coverage, or full-text appraisal as support.",
            "Do not create typed source edges or edge, claim, or node warrants in this gate.",
            "Do not turn PHF/VSA feasibility into predictive superiority or authority.",
            "Do not turn PBRO mathematical compatibility into substrate ontology.",
            "Do not turn EBC/EBCL historical comparison into universal mechanism, fact, intent, or legitimacy.",
            "Do not change graph, score, brittleness, fault, monograph, v0.8 seed, commit, push, merge, or publication state.",
        ],
    }
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "authority": AUTHORITY,
        "identity_findings": {
            "darnton_staged_doi": "INCORRECT_UNRELATED_ARTICLE",
            "darnton_canonical_doi": "10.1525/rep.1995.49.1.99p0261p",
            "scott_staged_doi": "BOOK_REVIEW_NOT_MONOGRAPH",
            "fricker_staged_doi": "CHAPTER_LEVEL_REPLACED_BY_BOOK_LEVEL",
            "automated_title_search": "UNSAFE_WITHOUT_EXACT_TITLE_AUTHOR_CHECKS",
        },
    }

    report = f"""# PHF/PBRO/EBC-EBCL External Appraisal v0.1

Status: `{STATUS}`

Next gate: `{NEXT_GATE}`

Executed: {EXECUTION_DATE}

## Outcome

All 48 staged candidates were resolved to a canonical appraisal identity and appraised for source-specific fit and limitations. The queue contains 16 PHF sources, 15 PBRO sources, and 17 EBC/EBCL sources; 37 were appraised from complete lawful text surfaces and 11 remain limited to publisher metadata, abstracts, contents, or excerpts. Thirty-four retrieved PDFs have page counts and SHA-256 digests. No source bytes are embedded.

The 48 candidates are mutually distinct. Eight map to records already present in the v0.7 external registry; those are linked rather than duplicated or silently merged. Forty are new to that registry. Identity reconciliation found three scope defects: the staged Darnton DOI points to an unrelated article, the staged Scott DOI points to a review rather than the book, and the staged Fricker DOI is chapter-level rather than the canonical book identity.

## What the literature changes

### PHF

The PHF literature base is now strong enough to separate four questions that the internal papers already keep distinct: whether HRR/VSA binding is mathematically available; whether approximate decoding works within a declared capacity envelope; whether a learned predictive architecture performs on a specified task; and whether the full typed PHF beats direct, additive, attention, or set-based controls. Plate, Kanerva, Frady, Ganesan, and the Kleyko surveys support the representation family and expose its noise and capacity limits. I-JEPA supports the predictive-training lineage. Deep Sets, Set Transformer, Perceiver, multifidelity GP/DeepONet, and MFKAN provide necessary rivals and baselines. None of them overturns the internal negative result: phase-only PHF has not earned superiority over slot-preserving concatenation.

### PBRO

The PBRO sources strongly support treating probability and process descriptions as operationally indexed to effects, instruments, tests, measurement covers, or decision problems. They also support a precise local/global distinction: local probability assignments need not glue into a global noncontextual model. But the same sources impose the boundary PBRO needs most. GPT compatibility, contextuality, process-tensor fit, decoherence, or redundant environmental records do not identify a unique physical ontology. Tester completeness and experimental grounding remain separate burdens.

### EBC and EBCL

The cybernetics, classification, coordination, diffusion, censorship, and epistemic-injustice sources support a typed map of mechanisms and limitations rather than one universal social-control theorem. The historical sources are especially important as method checks: Darnton, Annus, McElligott, and Reed require source-bounded comparison and preserve disanalogy, reception history, access limits, and uncertainty. King, Pan, and Roberts provide unusually strong empirical mechanism studies, but their country, platform, period, sampling, and inferential boundaries remain constitutive. Agreement, transparency, legibility, and coordination never become truth or legitimacy automatically.

## Method

1. Read back the 48 accepted staged records and the 33 accepted internal claim boundaries from v0.7.
2. Resolve each identity using exact title, author, year, DOI, arXiv, official proceedings, publisher, or institutional-repository records.
3. Compare canonical identities against the v0.7 external registry and preserve version/title-only linkages without mutating that registry.
4. Appraise complete text where lawfully accessible; otherwise record the exact access ceiling.
5. Record a source-specific claim fit, limitation, and first-reading locator.
6. Preserve every result as candidate literature only. No typed edge or warrant follows from this package.

## Authority boundary

This is a literature-appraisal and reading-list package. It does not create source edges, warrants, graph mutations, score changes, brittleness changes, fault changes, monograph edits, a v0.8 seed, a commit, a push, a merge, or a publication claim.
"""

    readme = f"""# PHF/PBRO/EBC-EBCL External Appraisal v0.1

This locked package resolves and appraises the 48 external candidates accepted into the v0.7 Epistemic Array seed.

- `source-registry.jsonl` is the canonical 48-source registry for this appraisal.
- `candidate-identity-resolution.jsonl` preserves staged-to-canonical identity decisions.
- `deduplication-map.jsonl` links eight pre-existing seed identities and records forty new identities without mutating v0.7.
- `full-text-source-appraisals.jsonl` records exact fit, limits, access state, and locators.
- `reading-list.jsonl` is the ordered candidate reading list.
- `role-coverage.jsonl` shows candidate coverage, never support.
- `unresolved-access-and-identity.jsonl` preserves access ceilings and resolved citation defects.
- `appraisal-report.md` gives the plain-language synthesis and method.

Status: `{STATUS}`. Next gate: `{NEXT_GATE}`.
"""

    write_json(PACKAGE / "appraisal-contract.json", contract)
    write_json(PACKAGE / "appraisal-state.json", state)
    write_jsonl(PACKAGE / "claim-boundaries-readback.jsonl", claim_readback)
    write_jsonl(PACKAGE / "search-execution.jsonl", search_execution)
    write_jsonl(PACKAGE / "candidate-identity-resolution.jsonl", identity_rows)
    write_jsonl(PACKAGE / "deduplication-map.jsonl", dedup_rows)
    write_jsonl(PACKAGE / "source-registry.jsonl", source_registry)
    write_jsonl(PACKAGE / "full-text-source-appraisals.jsonl", appraisals)
    write_jsonl(PACKAGE / "source-excerpts.jsonl", excerpts)
    write_jsonl(PACKAGE / "role-coverage.jsonl", role_coverage)
    write_jsonl(PACKAGE / "reading-list.jsonl", reading_list)
    write_jsonl(PACKAGE / "unresolved-access-and-identity.jsonl", unresolved)
    (PACKAGE / "appraisal-report.md").write_text(report, encoding="utf-8")
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    data_files = sorted(
        path
        for path in PACKAGE.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "appraisal.lock.json"}
    )
    manifest = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "execution_date": EXECUTION_DATE,
        "parent_hashes": PARENT_HASHES,
        "files": {path.name: sha256(path) for path in data_files},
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
    write_json(PACKAGE / "appraisal.lock.json", lock)


if __name__ == "__main__":
    build()

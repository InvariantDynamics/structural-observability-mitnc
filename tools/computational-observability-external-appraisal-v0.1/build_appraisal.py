#!/usr/bin/env python3
"""Build the locked computational-observability external appraisal package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
PARENT = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-adjudication-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-external-appraisal-v0.1"
)

PACKAGE_ID = "computational-observability-external-appraisal-v0.1"
STATUS = "EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL_COMPLETE_EDGE_WORK_NOT_STARTED"
NEXT_GATE = "BUILD_COMPOBS_1_TYPED_SOURCE_EDGE_PROPOSALS"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-node-adjudication-v0.1/manifest.json":
        "95105239c44105922c9c80defd8b0c0a898805acc87d971286759ae2e45d6933",
    "projects/structural-observability-theory/research-monograph/computational-observability-node-adjudication-v0.1/adjudication.lock.json":
        "23ba9b2e3f421120aaadc0f4fec9a70e4c16fc9a2a0ed10b41aa007dadb0d774",
}

AUTHORITY = {
    "literature_search_executed": True,
    "full_text_appraisal_executed": True,
    "source_bytes_embedded": False,
    "source_retention_is_support": False,
    "external_source_selected_as_support": False,
    "typed_source_edges_created": False,
    "edge_warrants_created": False,
    "node_warrants_created": False,
    "graph_mutated": False,
    "brittleness_recalculated": False,
    "faults_closed": False,
    "monograph_edited": False,
    "commit_created": False,
    "pushed": False,
}

ROLE_SOURCES = {
    "PRIMARY_DEFINITIONAL_ANCHOR": [
        "EXT-COMPOBS-WOLFRAM-2002",
        "EXT-COMPOBS-ISRAELI-GOLDENFELD-2004",
        "EXT-COMPOBS-ISRAELI-GOLDENFELD-2006",
    ],
    "QUERY_AND_RESOURCE_RELATIVITY": [
        "EXT-COMPOBS-XU-ETAL-2020",
        "EXT-COMPOBS-DUBOIS-ETAL-2020",
        "EXT-COMPOBS-TISHBY-ETAL-1999",
    ],
    "PREDICTIVE_EQUIVALENCE": [
        "EXT-COMPOBS-SHALIZI-CRUTCHFIELD-2001",
        "EXT-COMPOBS-MARZEN-CRUTCHFIELD-2016",
    ],
    "QUOTIENT_CLOSURE": [
        "EXT-COMPOBS-KEMENY-SNELL-1960",
        "EXT-COMPOBS-ISRAELI-GOLDENFELD-2006",
        "EXT-COMPOBS-LARSEN-SKOU-1989",
    ],
    "STRUCTURAL_SIMILITUDE": [
        "EXT-COMPOBS-BUCKINGHAM-1914",
        "EXT-COMPOBS-SIMITSES-1998",
        "EXT-COMPOBS-BARENBLATT-2003",
        "EXT-COMPOBS-GIRARD-PAPPAS-2011",
    ],
    "EMPIRICAL_SHORTCUT_METHODOLOGY": [
        "EXT-COMPOBS-DWORK-ETAL-2015",
        "EXT-COMPOBS-TARJAN-1985",
        "EXT-COMPOBS-BENNETT-1988",
    ],
    "RIVAL_AND_NULL": [
        "EXT-COMPOBS-WOLPERT-MACREADY-1997",
        "EXT-COMPOBS-BRUNTON-ETAL-2016",
        "EXT-COMPOBS-DWORK-ETAL-2015",
    ],
    "FORMAL_TERMINOLOGY": [
        "EXT-COMPOBS-WEINSTEIN-1996",
        "EXT-COMPOBS-STACKS-00AK",
        "EXT-COMPOBS-HANSEN-GHRIST-2018",
        "EXT-COMPOBS-ROBINSON-2016",
    ],
}

SEARCH_EXECUTIONS = [
    {
        "search_id": f"SEARCH-COMPOBS-{index:02d}",
        "node_id": "PROPOSED-COMPOBS-1",
        "review_role_id": f"EXT-ROLE-COMPOBS-{index:02d}",
        "role": role,
        "query_family": question,
        "surfaces": surfaces,
        "result_source_ids": ROLE_SOURCES[role],
        "execution_date": "2026-08-26",
        "scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
    }
    for index, (role, question, surfaces) in enumerate(
        [
            (
                "PRIMARY_DEFINITIONAL_ANCHOR",
                "computational irreducibility principle computational equivalence exact primary locator",
                ["official Wolfram NKS text", "arXiv", "journal metadata"],
            ),
            (
                "QUERY_AND_RESOURCE_RELATIVITY",
                "usable information predictive family decoder relative information computational constraints",
                ["arXiv", "OpenReview", "NeurIPS proceedings"],
            ),
            (
                "PREDICTIVE_EQUIVALENCE",
                "causal states same conditional future distribution predictive rate distortion",
                ["arXiv", "journal metadata", "author manuscripts"],
            ),
            (
                "QUOTIENT_CLOSURE",
                "lumpability bisimulation congruence exact reduced dynamics partition counterexample",
                ["book chapter", "arXiv", "ACM metadata", "author manuscript"],
            ),
            (
                "STRUCTURAL_SIMILITUDE",
                "structural similitude scaling laws approximate bisimulation tolerance transitivity",
                ["APS metadata", "NASA NTRS", "publisher preview", "author manuscript"],
            ),
            (
                "EMPIRICAL_SHORTCUT_METHODOLOGY",
                "amortized cost preprocessing verification held-out testing adaptive reuse negative result",
                ["SIAM metadata", "NeurIPS proceedings", "author manuscript"],
            ),
            (
                "RIVAL_AND_NULL",
                "no free lunch restricted domains leakage finite Koopman invariant subspace impossibility",
                ["IEEE article", "arXiv", "NeurIPS proceedings"],
            ),
            (
                "FORMAL_TERMINOLOGY",
                "groupoid invertible morphism quotient gluing sheaf compatibility subalgebra closure",
                ["arXiv", "Stacks Project", "author manuscripts"],
            ),
        ],
        start=1,
    )
]


def source(
    source_id: str,
    citation: str,
    landing_page_url: str,
    full_text_url: str,
    roles: list[str],
    access: str,
    digest: str = "",
    inherited_citation_id: str = "",
    doi: str = "",
    identity_note: str = "",
) -> dict[str, Any]:
    return {
        "source_id": source_id,
        "node_id": "PROPOSED-COMPOBS-1",
        "citation": citation,
        "doi": doi,
        "landing_page_url": landing_page_url,
        "full_text_url": full_text_url,
        "roles": roles,
        "full_text_access": access,
        "full_text_sha256": digest,
        "inherited_citation_id": inherited_citation_id,
        "identity_note": identity_note,
        "route_status": "READING_LIST_CANDIDATE_NOT_SUPPORT",
    }


SOURCES = [
    source(
        "EXT-COMPOBS-WOLFRAM-2002",
        "Stephen Wolfram, A New Kind of Science (Wolfram Media, 2002), 715-17 and 737-50.",
        "https://www.wolframscience.com/nks/",
        "https://www.wolframscience.com/nks/p715--basic-framework/",
        ["PRIMARY_DEFINITIONAL_ANCHOR"],
        "OFFICIAL_ONLINE_TEXT",
        inherited_citation_id="CIT-CE-001",
        identity_note="The inherited locator covered irreducibility only; official pages 715-17 resolve the Principle of Computational Equivalence locator.",
    ),
    source(
        "EXT-COMPOBS-ISRAELI-GOLDENFELD-2004",
        "Navot Israeli and Nigel Goldenfeld, 'Computational Irreducibility and the Predictability of Complex Physical Systems,' Physical Review Letters 92 (2004): 074105.",
        "https://doi.org/10.1103/PhysRevLett.92.074105",
        "https://arxiv.org/pdf/nlin/0309047",
        ["PRIMARY_DEFINITIONAL_ANCHOR"],
        "AUTHOR_PREPRINT",
        "92dafc32ae39178b35e2b16a313b4be48eccb7d051f2dc29c53859d1f66d538a",
        "CIT-CE-002",
        "10.1103/PhysRevLett.92.074105",
    ),
    source(
        "EXT-COMPOBS-ISRAELI-GOLDENFELD-2006",
        "Navot Israeli and Nigel Goldenfeld, 'Coarse-Graining of Cellular Automata, Emergence, and the Predictability of Complex Systems,' Physical Review E 73 (2006): 026203.",
        "https://doi.org/10.1103/PhysRevE.73.026203",
        "https://arxiv.org/pdf/nlin/0508033",
        ["PRIMARY_DEFINITIONAL_ANCHOR", "QUOTIENT_CLOSURE"],
        "AUTHOR_PREPRINT",
        "1ca10a8f2e6192692ffaca7cee7ade3bee83fc693552599db167d64a360318b4",
        "CIT-CE-003",
        "10.1103/PhysRevE.73.026203",
    ),
    source(
        "EXT-COMPOBS-SHALIZI-CRUTCHFIELD-2001",
        "Cosma Rohilla Shalizi and James P. Crutchfield, 'Computational Mechanics: Pattern and Prediction, Structure and Simplicity,' Journal of Statistical Physics 104 (2001): 817-79.",
        "https://arxiv.org/abs/cond-mat/9907176",
        "https://arxiv.org/pdf/cond-mat/9907176",
        ["PREDICTIVE_EQUIVALENCE"],
        "AUTHOR_PREPRINT",
        "890ad03c29158f60e3270a42d437177b9c30785bd722574897f17eceb996a2cb",
        "CIT-CE-004",
    ),
    source(
        "EXT-COMPOBS-MARZEN-CRUTCHFIELD-2016",
        "Sarah E. Marzen and James P. Crutchfield, 'Predictive Rate-Distortion for Infinite-Order Markov Processes,' Journal of Statistical Physics 163 (2016): 1312-38.",
        "https://arxiv.org/abs/1412.2859",
        "https://arxiv.org/pdf/1412.2859",
        ["PREDICTIVE_EQUIVALENCE"],
        "AUTHOR_PREPRINT",
        "4d61317ba6060a17e19a33f9488afb276208f2fd636dcc23dcc8ff3aae287a09",
        "CIT-CE-005",
        identity_note="The arXiv version is titled 'Circumventing the Curse of Dimensionality in Prediction'; the inherited title is the published article title.",
    ),
    source(
        "EXT-COMPOBS-TISHBY-ETAL-1999",
        "Naftali Tishby, Fernando C. Pereira, and William Bialek, 'The Information Bottleneck Method,' Allerton Conference (1999): 368-77.",
        "https://arxiv.org/abs/physics/0004057",
        "https://arxiv.org/pdf/physics/0004057",
        ["QUERY_AND_RESOURCE_RELATIVITY"],
        "AUTHOR_PREPRINT",
        "afdbc45366b590086e34faef76ad0570885884489ed32233c8571912ef92ef47",
        "CIT-CE-006",
    ),
    source(
        "EXT-COMPOBS-XU-ETAL-2020",
        "Yilun Xu et al., 'A Theory of Usable Information under Computational Constraints,' ICLR (2020).",
        "https://openreview.net/forum?id=r1eBeyHFDH",
        "https://arxiv.org/pdf/2002.10689",
        ["QUERY_AND_RESOURCE_RELATIVITY"],
        "AUTHOR_PREPRINT",
        "592ea66929901ea72aa809c10631320da4c2504e112d033389fdc3f872d55285",
        "CIT-CE-007",
    ),
    source(
        "EXT-COMPOBS-DUBOIS-ETAL-2020",
        "Yann Dubois et al., 'Learning Optimal Representations with the Decodable Information Bottleneck,' NeurIPS 33 (2020): 18674-90.",
        "https://proceedings.neurips.cc/paper/2020/hash/d8ea5f53c1b1eb087ac2e356253395d8-Abstract.html",
        "https://proceedings.neurips.cc/paper/2020/file/d8ea5f53c1b1eb087ac2e356253395d8-Paper.pdf",
        ["QUERY_AND_RESOURCE_RELATIVITY"],
        "OFFICIAL_PROCEEDINGS_FULL_TEXT",
        "06dd9e10fae2d61ad186733361eaa67a939212e2d901dbffcf613e144d0623f2",
        "CIT-CE-008",
    ),
    source(
        "EXT-COMPOBS-KOOPMAN-1931",
        "B. O. Koopman, 'Hamiltonian Systems and Transformation in Hilbert Space,' PNAS 17 (1931): 315-18.",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC1076052/",
        "https://new.math.uiuc.edu/MathMLseminar/seminarPapers/Koopman1931.pdf",
        ["RIVAL_AND_NULL"],
        "OPEN_REPOSITORY_COPY",
        "9b59a260bd0e413fd487f8e1e54be9b10a4ca2df50c9d7064a9c2ca4164908f1",
        "CIT-CE-009",
        "10.1073/pnas.17.5.315",
    ),
    source(
        "EXT-COMPOBS-BRUNTON-ETAL-2016",
        "Steven L. Brunton et al., 'Koopman Invariant Subspaces and Finite Linear Representations of Nonlinear Dynamical Systems for Control,' PLOS ONE 11 (2016): e0150171.",
        "https://doi.org/10.1371/journal.pone.0150171",
        "https://arxiv.org/pdf/1510.03007",
        ["RIVAL_AND_NULL"],
        "AUTHOR_PREPRINT",
        "39a57dbcc246178e716a0657efd4a0ab4ca990e54e49cfc158cffb6fcdf36e76",
        "CIT-CE-010",
        "10.1371/journal.pone.0150171",
    ),
    source(
        "EXT-COMPOBS-KEMENY-SNELL-1960",
        "John G. Kemeny and J. Laurie Snell, Finite Markov Chains (Van Nostrand, 1960), 123-27.",
        "https://openlibrary.org/books/OL3174668M/Finite_Markov_chains",
        "https://math.pku.edu.cn/teachers/yaoy/Fall2011/Kemeny-Snell_Chapter6.3-4.pdf",
        ["QUOTIENT_CLOSURE"],
        "OPEN_CHAPTER_COPY_WITH_TLS_CAVEAT",
        "56c64e62c7a37b861a8351d0e82cd6a6e2d482dd9902b524952e80ec49d99536",
        "CIT-CE-011",
    ),
    source(
        "EXT-COMPOBS-BENNETT-1988",
        "Charles H. Bennett, 'Logical Depth and Physical Complexity,' in The Universal Turing Machine (1988), 227-57.",
        "https://web.cs.ucdavis.edu/~doty/papers/LogicalDepthAndPhysicalComplexity.pdf",
        "https://web.cs.ucdavis.edu/~doty/papers/LogicalDepthAndPhysicalComplexity.pdf",
        ["EMPIRICAL_SHORTCUT_METHODOLOGY"],
        "AUTHOR_MANUSCRIPT_COPY",
        "05161d7a124f1494f19dc3548b70013bdbc3e33290e4357658e61ae7fe1ef546",
        "CIT-CE-012",
    ),
    source(
        "EXT-COMPOBS-BUCKINGHAM-1914",
        "E. Buckingham, 'On Physically Similar Systems; Illustrations of the Use of Dimensional Equations,' Physical Review 4 (1914): 345-376.",
        "https://journals.aps.org/pr/abstract/10.1103/PhysRev.4.345",
        "https://warwick.ac.uk/fac/sci/physics/research/cfsa/people/sandrac/lectures/buckingham1914.pdf",
        ["STRUCTURAL_SIMILITUDE"],
        "OPEN_SCANNED_COPY",
        "5c8e309f4ee7b5e45ee1fb022c71a69d9c73a0dfcc2317fcee319ef21c08bc4f",
        "CIT-CE-013",
        "10.1103/PhysRev.4.345",
    ),
    source(
        "EXT-COMPOBS-BARENBLATT-2003",
        "G. I. Barenblatt, Scaling (Cambridge University Press, 2003).",
        "https://www.cambridge.org/core/books/scaling/E08325F4C8A14AAD4742E39FE5D0A6B3",
        "https://api.pageplace.de/preview/DT0400.9781107299498_A24418114/preview-9781107299498_A24418114.pdf",
        ["STRUCTURAL_SIMILITUDE"],
        "PUBLISHER_PREVIEW_ONLY",
        "ed066cc37c2f85bc40d268ed09a8bcdfa40b03eefe38ed12a21db7ca7931bfea",
        "CIT-CE-014",
        "10.1017/CBO9780511814921",
    ),
    source(
        "EXT-COMPOBS-SIMITSES-1998",
        "George J. Simitses, Structural Similitude and Scaling Laws, NASA report 19990026078 (1998).",
        "https://ntrs.nasa.gov/citations/19990026078",
        "https://ntrs.nasa.gov/api/citations/19990026078/downloads/19990026078.pdf",
        ["STRUCTURAL_SIMILITUDE"],
        "OFFICIAL_FULL_TEXT",
        "6c745a5a7b09617d25c8d64b980b9278c483ff6221b3ec1ff2ca02fbb2d34f5f",
        "CIT-CE-015",
    ),
    source(
        "EXT-COMPOBS-SIMON-1962",
        "Herbert A. Simon, 'The Architecture of Complexity,' Proceedings of the American Philosophical Society 106 (1962): 467-82.",
        "https://www.andrew.cmu.edu/course/15-440/assets/READINGS/simon-architecture-of-complexity-1962.pdf",
        "https://www.andrew.cmu.edu/course/15-440/assets/READINGS/simon-architecture-of-complexity-1962.pdf",
        ["FORMAL_TERMINOLOGY"],
        "INSTITUTIONAL_REPOSITORY_COPY",
        "18500628dca4f5b27a15e13dbc3ac2559e38beb60355f102af32b4dfa7615d5a",
        "CIT-CE-016",
    ),
    source(
        "EXT-COMPOBS-WEINSTEIN-1996",
        "Alan Weinstein, 'Groupoids: Unifying Internal and External Symmetry,' arXiv:math/9602220 (1996).",
        "https://arxiv.org/abs/math/9602220",
        "https://arxiv.org/pdf/math/9602220",
        ["FORMAL_TERMINOLOGY"],
        "OPEN_PREPRINT",
        "5edf184dbbd15b8ba054b41b283089de8918d25e93955ee03795ecf4fc9e5e3b",
        "CIT-CE-017",
    ),
    source(
        "EXT-COMPOBS-STACKS-00AK",
        "The Stacks Project, Section 6.33, 'Glueing sheaves,' tag 00AK.",
        "https://stacks.math.columbia.edu/tag/00AK",
        "https://stacks.math.columbia.edu/tag/00AK",
        ["FORMAL_TERMINOLOGY"],
        "OFFICIAL_ONLINE_TEXT",
        inherited_citation_id="CIT-CE-018",
    ),
    source(
        "EXT-COMPOBS-HANSEN-GHRIST-2018",
        "Jakob Hansen and Robert Ghrist, 'Toward a Spectral Theory of Cellular Sheaves,' arXiv:1808.01513 (2018).",
        "https://arxiv.org/abs/1808.01513",
        "https://arxiv.org/pdf/1808.01513",
        ["FORMAL_TERMINOLOGY"],
        "OPEN_PREPRINT",
        "4185dec93ca1eba5317376a8c8f7743bd79601ab1652f523fd83ced08d79ee05",
        "CIT-CE-019",
    ),
    source(
        "EXT-COMPOBS-ROBINSON-2016",
        "Michael Robinson, 'Sheaves are the canonical datastructure for sensor integration,' arXiv:1603.01446 (2016).",
        "https://arxiv.org/abs/1603.01446",
        "https://arxiv.org/pdf/1603.01446",
        ["FORMAL_TERMINOLOGY"],
        "OPEN_PREPRINT",
        "f070fd25c479d65724d8a5edbc69a1f3a2608bd6d25836fbf2c52e382de435b6",
        "CIT-CE-020",
    ),
    source(
        "EXT-COMPOBS-WOLPERT-MACREADY-1997",
        "David H. Wolpert and William G. Macready, 'No Free Lunch Theorems for Optimization,' IEEE Transactions on Evolutionary Computation 1 (1997): 67-82.",
        "https://doi.org/10.1109/4235.585893",
        "https://faculty.cc.gatech.edu/~isbell/reading/papers/nfl-optimization.pdf",
        ["RIVAL_AND_NULL"],
        "INSTITUTIONAL_AUTHOR_COPY",
        "7bf3552a29bcbdfa60e70156a7ab6072174586fb596ae29fb4b1509cff0b6266",
        doi="10.1109/4235.585893",
    ),
    source(
        "EXT-COMPOBS-GIRARD-PAPPAS-2011",
        "Antoine Girard and George J. Pappas, 'Approximate Bisimulation: A Bridge Between Computer Science and Control Theory,' European Journal of Control 17 (2011): 568-78.",
        "https://doi.org/10.3166/ejc.17.568-578",
        "https://www.georgejpappas.org/wp-content/uploads/2024/04/EJC-Pappas.pdf",
        ["STRUCTURAL_SIMILITUDE"],
        "AUTHOR_HOSTED_PUBLISHED_COPY",
        "fa53854d579989e23675e1e78f67d24dcb015c706a67bcf7d770c4cbf08ae648",
        doi="10.3166/ejc.17.568-578",
    ),
    source(
        "EXT-COMPOBS-DWORK-ETAL-2015",
        "Cynthia Dwork et al., 'Generalization in Adaptive Data Analysis and Holdout Reuse,' NeurIPS 28 (2015): 2350-58.",
        "https://proceedings.neurips.cc/paper/2015/hash/bad5f33780c42f2588878a9d07405083-Abstract.html",
        "https://papers.nips.cc/paper/5993-generalization-in-adaptive-data-analysis-and-holdout-reuse.pdf",
        ["EMPIRICAL_SHORTCUT_METHODOLOGY", "RIVAL_AND_NULL"],
        "OFFICIAL_PROCEEDINGS_FULL_TEXT",
        "3734539f2ef8afb55626874f2780c8f19f3170d604994c4231298febd5b06956",
    ),
    source(
        "EXT-COMPOBS-TARJAN-1985",
        "Robert Endre Tarjan, 'Amortized Computational Complexity,' SIAM Journal on Algebraic and Discrete Methods 6 (1985): 306-18.",
        "https://doi.org/10.1137/0606031",
        "https://epubs.siam.org/doi/10.1137/0606031",
        ["EMPIRICAL_SHORTCUT_METHODOLOGY"],
        "PUBLISHER_METADATA_AND_ABSTRACT_ONLY",
        doi="10.1137/0606031",
    ),
    source(
        "EXT-COMPOBS-LARSEN-SKOU-1989",
        "Kim G. Larsen and Arne Skou, 'Bisimulation Through Probabilistic Testing,' POPL (1989): 344-52, preliminary report to the 1991 journal article.",
        "https://doi.org/10.1145/75277.75307",
        "https://homes.cs.aau.dk/~srba/courses/FS-07/probabilistic_bisimulation.pdf",
        ["QUOTIENT_CLOSURE"],
        "AUTHOR_INSTITUTION_PRELIMINARY_REPORT",
        "ed2c77814e10cc59c9a25e28beefdbc175cd53d06b472ec2f298913b232eca7f",
        doi="10.1145/75277.75307",
        identity_note="This accessible preliminary report is distinct from the 1991 Information and Computation article and is cited as such.",
    ),
]


APPRAISAL_DETAILS = {
    "EXT-COMPOBS-WOLFRAM-2002": (
        ["official NKS pp.715-17", "official NKS pp.737-41"],
        "Provides the primary statements of the Principle of Computational Equivalence and computational irreducibility, including the no-systematic-shortcut idea.",
        "The Principle is a broad proposed principle and the irreducibility discussion is not a theorem that establishes the proposed node under a frozen algorithm class and cost model.",
        "CORE_BACKGROUND_CANDIDATE_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-ISRAELI-GOLDENFELD-2004": (
        ["PDF p.1, Abstract", "PDF pp.2-3, equations 1-4"],
        "Shows exact coarse-grained predictive descriptions for selected elementary cellular automata, including automata capable of universal computation.",
        "The construction is for a restricted cellular-automaton family and does not prove that arbitrary irreducible systems possess useful coarse-grained shortcuts.",
        "CORE_METHOD_CANDIDATE_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-ISRAELI-GOLDENFELD-2006": (
        ["PDF pp.1-2, Abstract and Introduction", "PDF pp.4-5, equations 1-5"],
        "Makes quotient closure explicit as a commuting projection and reduced update rule; when the consistency condition fails, the projected update is multivalued.",
        "The exact construction is local, finite, and centered on one-dimensional cellular automata; the authors also note that ordinary coarse-graining often uses uncontrolled approximations.",
        "CORE_METHOD_AND_BOUNDARY_CANDIDATE_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-SHALIZI-CRUTCHFIELD-2001": (
        ["PDF p.10, Definition 5", "PDF pp.13-15, optimality and minimality results"],
        "Defines causal states by equality of conditional future distributions and proves a minimal, uniquely optimal representation among equally predictive rivals.",
        "The result concerns stationary stochastic processes and predictive sufficiency; it does not itself impose a computational budget, algorithm class, or empirical cost comparison.",
        "CORE_FORMAL_PRECEDENT_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-MARZEN-CRUTCHFIELD-2016": (
        ["PDF pp.1-3, Abstract and equation 1", "PDF pp.3-4, assumptions"],
        "Connects predictive rate-distortion to causal states and makes approximate prediction depend on an explicit distortion-memory tradeoff.",
        "The method assumes a stationary ergodic finite-alphabet process and benefits from first identifying a maximally predictive model; causal-state complexity can itself be infinite.",
        "CORE_METHOD_AND_LIMITATION_CANDIDATE_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-TISHBY-ETAL-1999": (
        ["PDF p.1, Abstract", "PDF pp.8-9, equations 14-15"],
        "Formalizes task-relevant compression as preserving information about a declared relevance variable while reducing representation rate.",
        "The original bottleneck is decoder-agnostic and information-theoretic; it does not model computational cost or a bounded algorithm class.",
        "ADJACENT_FOUNDATIONAL_CANDIDATE_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-XU-ETAL-2020": (
        ["PDF pp.1-3, Definitions 1-3", "PDF pp.4-5, preprocessing", "PDF p.9, limitations visible in experiments"],
        "Defines usable information relative to a declared predictive family, directly supporting model-class and observer-relative informativeness.",
        "The quantity is directional, task-relative, and predictive-family-relative; it does not establish ontic reducibility or a universal system property.",
        "CORE_FORMAL_PRECEDENT_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-DUBOIS-ETAL-2020": (
        ["PDF pp.1-2, problem setup", "PDF pp.5-7, V-sufficiency and V-minimality"],
        "Makes representation sufficiency and minimality relative to a selected decoder family and declared supervised task.",
        "The guarantees are for the paper's supervised-learning game and assumptions; decoder mismatch and optimization difficulty remain material.",
        "CORE_METHOD_CANDIDATE_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-KOOPMAN-1931": (
        ["PDF pp.1-4"],
        "Provides the operator-theoretic foundation for representing nonlinear state evolution linearly on observables in Hilbert space.",
        "The operator is generally infinite-dimensional and supplies no guarantee of a finite closed representation or computational shortcut.",
        "FOUNDATIONAL_CONTEXT_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-BRUNTON-ETAL-2016": (
        ["PDF p.1, Abstract", "PDF p.4, Section 3", "PDF pp.13-14, Discussion"],
        "Shows when exact finite Koopman-invariant representations can be useful and supplies a sharp counterexample boundary.",
        "Systems with multiple fixed points or more complex attractors cannot have a global finite Koopman-invariant subspace that explicitly contains the state; useful observables may also be hard to identify or invert.",
        "CORE_RIVAL_AND_NULL_CANDIDATE_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-KEMENY-SNELL-1960": (
        ["PDF pp.2-4, printed pp.124-27, Definition 6.3.1 and Theorems 6.3.2-6.3.5"],
        "Gives necessary and sufficient conditions under which a partitioned finite Markov chain remains a Markov chain with well-defined reduced transitions.",
        "The condition is specific to finite Markov chains and exact lumpability; arbitrary observational equivalence does not satisfy it.",
        "CORE_QUOTIENT_CLOSURE_PRECEDENT_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-BENNETT-1988": (
        ["PDF p.1, Abstract", "PDF pp.3-4, program length versus execution time", "PDF pp.6-9"],
        "Separates concise description from the time needed to generate an object, supporting the distinction between representation length and causal computational depth.",
        "Logical depth is a machine-relative algorithmic property of finite objects and is not a direct operational test of observer-relative predictive shortcuts.",
        "CORE_CONCEPTUAL_BOUNDARY_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-BUCKINGHAM-1914": (
        ["printed pp.345-76, especially the conclusion on dimensionless products"],
        "Provides the classical basis for similarity through preserved dimensionless relations rather than equality of raw measurements.",
        "Dimensional similarity is tied to complete physical relations and does not by itself establish behavioral, predictive, or intervention equivalence.",
        "FOUNDATIONAL_SIMILITUDE_CONTEXT_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-BARENBLATT-2003": (
        ["publisher preview contents, Chapters 1-4", "publisher preview foreword and introduction"],
        "Adds complete and incomplete similarity and warns that small-scale parameters can retain large-scale effects.",
        "Only publisher preview material was accessible in this slice, so the book remains a supplemental reading candidate rather than a full-text-appraised core source.",
        "SUPPLEMENTAL_ACCESS_LIMITED_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-SIMITSES-1998": (
        ["PDF pp.2-4, definition and project results"],
        "Defines structural similitude through shared relevant parameters and governing equations, while distinguishing complete from partial similarity.",
        "The results concern scaled structural models; partial similarity relaxes conditions, and prototype testing is explicitly not eliminated.",
        "CORE_ENGINEERING_METHOD_AND_LIMITATION_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-SIMON-1962": (
        ["printed pp.467-82, hierarchy and near-decomposability sections"],
        "Provides conceptual context for hierarchy and near-decomposability in complex systems.",
        "It is not a formal computational-equivalence, closure, or shortcut result and should remain contextual.",
        "CONTEXT_ONLY_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-WEINSTEIN-1996": (
        ["PDF pp.1-2, introduction", "PDF p.5, groupoid definition", "PDF pp.8-9, groupoids as generalized equivalence relations"],
        "Supports groupoid terminology as a category in which every morphism is invertible and as a richer encoding of equivalence than a quotient set alone.",
        "Arbitrary observer mappings or irreversible reductions are not groupoid morphisms; using the term requires an explicit carrier, composition, identity, and inverse structure.",
        "CORE_TERMINOLOGY_BOUNDARY_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-STACKS-00AK": (
        ["Section 6.33, Lemmas 6.33.1-6.33.4"],
        "Provides the formal compatibility and cocycle conditions required to glue local sheaf data into a global object.",
        "Gluing requires compatible overlap maps; it is not a license to merge inconsistent observer reports or to infer computational reducibility.",
        "CORE_TERMINOLOGY_BOUNDARY_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-HANSEN-GHRIST-2018": (
        ["PDF pp.5-6, Definitions 2.4-2.5", "PDF pp.9-10, categorical subtleties"],
        "Defines cellular sheaves as local data spaces with compatible restriction maps and global sections as consistent assignments.",
        "The paper works with vector-space-valued cellular sheaves on regular cell complexes; it does not define the proposed computational subalgebra or a reducibility theorem.",
        "CORE_TERMINOLOGY_BOUNDARY_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-ROBINSON-2016": (
        ["PDF pp.1-3, contribution and workflow", "PDF Section 3, sheaf axioms"],
        "Shows how local heterogeneous sensor models can be related through a sheaf and how consistency and blind spots can be analyzed.",
        "This is a sensor-integration formalism, not evidence that a global state is recoverable, dynamically closed, or computationally reducible.",
        "ADJACENT_FORMALISM_CANDIDATE_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-WOLPERT-MACREADY-1997": (
        ["PDF pp.1-3, Abstract, Introduction, and Preliminaries"],
        "Shows that algorithm advantage is conditional on a problem distribution and disappears when averaged over all finite black-box objective functions under the paper's model.",
        "The theorem uses finite search spaces, an oracle-based performance model, and broad averaging assumptions; it does not say all algorithms perform equally on a structured application domain.",
        "CORE_RIVAL_AND_NULL_CANDIDATE_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-GIRARD-PAPPAS-2011": (
        ["PDF pp.1-4, Definitions 1-4", "PDF pp.5-6, bisimulation functions"],
        "Makes approximate behavioral preservation explicit through an observation metric, transition matching, and a declared precision.",
        "Approximate bisimilarity is tolerance-indexed; a fixed-threshold relation is not automatically transitive because metric errors can accumulate under composition.",
        "CORE_APPROXIMATE_EQUIVALENCE_BOUNDARY_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-DWORK-ETAL-2015": (
        ["PDF pp.1-3, holdout reuse and overfitting", "PDF pp.3-5, guarantees and limitations"],
        "Shows why adaptive reuse of validation data can manufacture apparent performance and why held-out confirmation needs controlled information exposure.",
        "The result concerns statistical generalization under stated sampling and algorithmic assumptions, not dynamical-system reducibility or causal closure.",
        "CORE_EMPIRICAL_VALIDITY_BOUNDARY_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-TARJAN-1985": (
        ["publisher abstract and bibliographic record, pp.306-18"],
        "Provides the standard rationale for amortized cost: setup or expensive operations must be averaged over the complete operation sequence rather than ignored.",
        "The full article was paywalled in this slice, and amortized analysis alone does not specify which construction, query, verification, and storage costs belong in this node's cost model.",
        "SUPPLEMENTAL_ACCESS_LIMITED_NOT_SUPPORT",
    ),
    "EXT-COMPOBS-LARSEN-SKOU-1989": (
        ["PDF pp.1-3, test language and induced equivalences"],
        "Connects process equivalence to what a declared probabilistic testing language can distinguish.",
        "The accessible document is a preliminary report over probabilistic transition systems; distinguishability depends on the test language and process assumptions.",
        "SUPPLEMENTAL_QUOTIENT_PRECEDENT_NOT_SUPPORT",
    ),
}

EXCERPT_SOURCES = [
    ("EXT-COMPOBS-WOLFRAM-2002", "official NKS p.739", "no way to shortcut this process"),
    ("EXT-COMPOBS-ISRAELI-GOLDENFELD-2006", "PDF p.4", "must satisfy the commutativity condition"),
    ("EXT-COMPOBS-SHALIZI-CRUTCHFIELD-2001", "PDF p.10", "same conditional distribution of futures"),
    ("EXT-COMPOBS-XU-ETAL-2020", "PDF p.2", "a set of predictive models the agent is allowed to use"),
    ("EXT-COMPOBS-DUBOIS-ETAL-2020", "PDF p.1", "linked to the predictive family or decoder of interest"),
    ("EXT-COMPOBS-KEMENY-SNELL-1960", "printed p.124", "necessary and sufficient condition"),
    ("EXT-COMPOBS-BENNETT-1988", "PDF p.1", "time required by a standard universal Turing machine"),
    ("EXT-COMPOBS-SIMITSES-1998", "PDF p.3", "relevant system parameters be identical"),
    ("EXT-COMPOBS-WEINSTEIN-1996", "PDF p.5", "a category in which every morphism has an inverse"),
    ("EXT-COMPOBS-STACKS-00AK", "Lemma 6.33.2", "given any glueing data ... there exists a sheaf"),
    ("EXT-COMPOBS-HANSEN-GHRIST-2018", "PDF p.5", "relations that specify when assignments ... are consistent"),
    ("EXT-COMPOBS-WOLPERT-MACREADY-1997", "PDF p.1", "average performance ... across all possible problems is identical"),
    ("EXT-COMPOBS-GIRARD-PAPPAS-2011", "PDF p.4", "approximately bisimilar with precision"),
    ("EXT-COMPOBS-DWORK-ETAL-2015", "PDF p.1", "lead to overfitting to the holdout set itself"),
    ("EXT-COMPOBS-BRUNTON-ETAL-2016", "PDF p.4", "not possible for the vast majority of nonlinear systems"),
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

    parent_citations = read_jsonl(PARENT / "citation-routing.jsonl")
    parent_roles = read_jsonl(PARENT / "external-review-plan.jsonl")
    claim_boundaries = read_jsonl(PARENT / "claim-boundaries.jsonl")
    if len(parent_citations) != 20:
        raise RuntimeError("unexpected inherited citation roster")
    if [row["role"] for row in parent_roles] != list(ROLE_SOURCES):
        raise RuntimeError("external review role roster changed")
    if len(claim_boundaries) != 9:
        raise RuntimeError("claim boundary roster changed")

    source_by_id = {row["source_id"]: row for row in SOURCES}
    inherited_sources = {row["inherited_citation_id"]: row for row in SOURCES if row["inherited_citation_id"]}
    if set(inherited_sources) != {row["citation_id"] for row in parent_citations}:
        raise RuntimeError("inherited source mapping incomplete")

    inherited_rows = []
    for inherited in parent_citations:
        item = inherited_sources[inherited["citation_id"]]
        locators, claim_fit, limitation, decision = APPRAISAL_DETAILS[item["source_id"]]
        inherited_rows.append({
            "appraisal_id": f"APPRAISAL-{inherited['citation_id']}",
            "citation_id": inherited["citation_id"],
            "citation_key": inherited["citation_key"],
            "source_id": item["source_id"],
            "inherited_citation": inherited["citation"],
            "identity_status": "PRIMARY_IDENTITY_VERIFIED",
            "access_status": item["full_text_access"],
            "locators": locators,
            "claim_fit": claim_fit,
            "limitation": limitation,
            "decision": decision,
            "typed_edge_created": False,
            "warrant_status": "NO_WARRANT",
        })

    discovered = [row for row in SOURCES if not row["inherited_citation_id"]]
    appraisals = []
    for item in SOURCES:
        locators, claim_fit, limitation, decision = APPRAISAL_DETAILS[item["source_id"]]
        status = (
            "ACCESS_LIMITED_APPRAISAL"
            if item["full_text_access"] in {"PUBLISHER_PREVIEW_ONLY", "PUBLISHER_METADATA_AND_ABSTRACT_ONLY"}
            else "FULL_TEXT_APPRAISED"
        )
        appraisals.append({
            "source_id": item["source_id"],
            "node_id": "PROPOSED-COMPOBS-1",
            "full_text_status": status,
            "locators": locators,
            "claim_fit": claim_fit,
            "limitation": limitation,
            "decision": decision,
            "typed_edge_created": False,
            "warrant_status": "NO_WARRANT",
        })

    coverage = []
    for role_row in parent_roles:
        role = role_row["role"]
        ids = ROLE_SOURCES[role]
        coverage.append({
            "review_role_id": role_row["review_role_id"],
            "node_id": "PROPOSED-COMPOBS-1",
            "role": role,
            "source_ids": ids,
            "full_text_source_ids": [
                source_id for source_id in ids
                if source_by_id[source_id]["full_text_access"] not in {
                    "PUBLISHER_PREVIEW_ONLY", "PUBLISHER_METADATA_AND_ABSTRACT_ONLY"
                }
            ],
            "coverage": "CANDIDATE_COVERED_NOT_WARRANTED",
        })

    priority_one = {
        "EXT-COMPOBS-WOLFRAM-2002",
        "EXT-COMPOBS-ISRAELI-GOLDENFELD-2006",
        "EXT-COMPOBS-SHALIZI-CRUTCHFIELD-2001",
        "EXT-COMPOBS-XU-ETAL-2020",
        "EXT-COMPOBS-KEMENY-SNELL-1960",
        "EXT-COMPOBS-BENNETT-1988",
        "EXT-COMPOBS-SIMITSES-1998",
        "EXT-COMPOBS-WEINSTEIN-1996",
        "EXT-COMPOBS-WOLPERT-MACREADY-1997",
        "EXT-COMPOBS-DWORK-ETAL-2015",
        "EXT-COMPOBS-BRUNTON-ETAL-2016",
    }
    priority_two = {
        "EXT-COMPOBS-ISRAELI-GOLDENFELD-2004",
        "EXT-COMPOBS-MARZEN-CRUTCHFIELD-2016",
        "EXT-COMPOBS-TISHBY-ETAL-1999",
        "EXT-COMPOBS-DUBOIS-ETAL-2020",
        "EXT-COMPOBS-BUCKINGHAM-1914",
        "EXT-COMPOBS-GIRARD-PAPPAS-2011",
        "EXT-COMPOBS-STACKS-00AK",
        "EXT-COMPOBS-HANSEN-GHRIST-2018",
        "EXT-COMPOBS-ROBINSON-2016",
    }
    reading_list = []
    appraisal_by_source = {row["source_id"]: row for row in appraisals}
    for item in SOURCES:
        appraisal = appraisal_by_source[item["source_id"]]
        priority = 1 if item["source_id"] in priority_one else 2 if item["source_id"] in priority_two else 3
        reading_list.append({
            "reading_id": f"READ-{item['source_id']}",
            "source_id": item["source_id"],
            "citation": item["citation"],
            "priority": priority,
            "roles": item["roles"],
            "read_first": appraisal["locators"],
            "purpose": appraisal["claim_fit"],
            "do_not_infer": appraisal["limitation"],
            "support_status": "CANDIDATE_ONLY_NO_TYPED_EDGE_NO_WARRANT",
        })

    excerpts = [
        {
            "excerpt_id": f"EXCERPT-COMPOBS-{index:02d}",
            "source_id": source_id,
            "node_id": "PROPOSED-COMPOBS-1",
            "locator": locator,
            "short_verbatim_anchor": anchor,
            "use": "LOCATOR_ANCHOR_ONLY_NOT_SUPPORT",
        }
        for index, (source_id, locator, anchor) in enumerate(EXCERPT_SOURCES, start=1)
    ]

    unresolved = [
        {
            "issue_id": "RESOLVED-COMPOBS-PCE-LOCATOR",
            "subject": "Exact Principle of Computational Equivalence primary locator",
            "state": "RESOLVED_TO_OFFICIAL_NKS_PAGES_715_717",
            "detail": "Official NKS pages 715-17 introduce and state the Principle; pages 737-50 address computational irreducibility.",
        },
        {
            "issue_id": "ACCESS-COMPOBS-BARENBLATT",
            "subject": "Barenblatt Scaling full book",
            "state": "PUBLISHER_PREVIEW_ONLY_RETAIN_SUPPLEMENTAL",
            "detail": "Identity, contents, foreword, and introductory material were verified; the full book was not available for appraisal.",
        },
        {
            "issue_id": "ACCESS-COMPOBS-TARJAN",
            "subject": "Tarjan amortized-complexity full article",
            "state": "PUBLISHER_METADATA_AND_ABSTRACT_ONLY_RETAIN_SUPPLEMENTAL",
            "detail": "The SIAM record verified identity and abstract; an unrelated lecture-slide PDF was rejected and not used as source evidence.",
        },
        {
            "issue_id": "ACCESS-COMPOBS-KEMENY",
            "subject": "Kemeny and Snell chapter copy",
            "state": "FULL_RELEVANT_CHAPTER_APPRAISED_WITH_TLS_CAVEAT",
            "detail": "The relevant chapter was identity-checked after the host certificate chain failed; the byte hash is recorded, but the access caveat remains.",
        },
        {
            "issue_id": "IDENTITY-COMPOBS-MARZEN",
            "subject": "Marzen and Crutchfield preprint/published title distinction",
            "state": "IDENTITY_RECONCILED_VERSION_TITLE_DIFFERS",
            "detail": "The arXiv title differs from the inherited published-article title; authorship and subject identity were retained without conflating the titles.",
        },
        {
            "issue_id": "BOUNDARY-COMPOBS-PCE",
            "subject": "Epistemic status of PCE",
            "state": "BACKGROUND_PRINCIPLE_NOT_NODE_PROOF",
            "detail": "PCE is retained as a primary conceptual anchor, not as theorem-level warrant for the proposed node.",
        },
        {
            "issue_id": "BOUNDARY-COMPOBS-SUBALGEBRA",
            "subject": "Use of subalgebra terminology",
            "state": "DO_NOT_USE_UNTIL_CARRIER_OPERATIONS_AND_CLOSURE_ARE_DEFINED",
            "detail": "None of the formal-terminology sources licenses calling the recovered primitive family a subalgebra without an explicit algebraic structure.",
        },
        {
            "issue_id": "GATE-COMPOBS-GRAPH",
            "subject": "Graph integration and evidence effects",
            "state": "BLOCKED_PENDING_TYPED_EDGE_PROPOSALS_AND_SEPARATE_HUMAN_REVIEW",
            "detail": "No graph, warrant, score, brittleness, fault, or monograph state may change in this package.",
        },
    ]

    counts = {
        "selected_nodes": 1,
        "claim_boundaries_read_back": len(claim_boundaries),
        "search_executions": len(SEARCH_EXECUTIONS),
        "required_roles": len(coverage),
        "roles_with_candidate_coverage": len(coverage),
        "inherited_candidates_appraised": len(inherited_rows),
        "discovered_sources_registered": len(discovered),
        "sources_appraised": len(appraisals),
        "full_text_sources_appraised": sum(row["full_text_status"] == "FULL_TEXT_APPRAISED" for row in appraisals),
        "access_limited_sources_appraised": sum(row["full_text_status"] == "ACCESS_LIMITED_APPRAISAL" for row in appraisals),
        "reading_list_entries": len(reading_list),
        "source_excerpts": len(excerpts),
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrants": 0,
        "graph_mutations": 0,
        "brittleness_recalculations": 0,
        "fault_closures": 0,
    }
    contract = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "selected_node_ids": ["PROPOSED-COMPOBS-1"],
        "parent_hashes": PARENT_HASHES,
        "search_scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
        "required_roles": list(ROLE_SOURCES),
        "authority": AUTHORITY,
        "prohibitions": [
            "Do not treat source retention, role coverage, or full-text appraisal as support.",
            "Do not create typed source edges or warrants in this gate.",
            "Do not call the primitive family a subalgebra until carrier, operations, and closure are explicit.",
            "Do not infer global reducibility or irreducibility from one algorithm, task, domain, or experiment.",
            "Do not change graph, score, brittleness, fault, monograph, commit, push, or publication state.",
        ],
    }
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "authority": AUTHORITY,
        "pce_locator_status": "RESOLVED_TO_OFFICIAL_NKS_PAGES_715_717",
        "subalgebra_terminology_status": "WITHHELD_PENDING_EXPLICIT_ALGEBRAIC_STRUCTURE",
    }

    readme = """# Computational Observability External Appraisal v0.1

This locked package executes the eight-role external literature search for the author-adjudicated proposed node `PROPOSED-COMPOBS-1`.

## Result

- All twenty inherited citations were identity-checked and appraised for exact claim fit and limitations.
- Five additional primary or foundational sources were added for rival/null evidence, approximate equivalence, held-out validity, amortized cost, and testing-relative bisimulation.
- Twenty-three sources were appraised from full text. Barenblatt and Tarjan remain access-limited and are retained only as supplemental reading.
- The missing primary locator is resolved: the Principle of Computational Equivalence is introduced and stated on official NKS pages 715-17; computational irreducibility is treated on pages 737-50.
- Every preregistered review role has candidate coverage. Coverage is not support.

## Plain-language research map

The literature supports a careful architecture, not a universal shortcut claim. Useful prediction can survive a projection when the query, observer or decoder, horizon, tolerance, and reduced dynamics are declared. Exact quotient dynamics require stronger closure conditions such as lumpability or a commuting projection. Approximate similarity requires a metric and tolerance and does not automatically become an equivalence relation. Held-out evaluation and full cost accounting are necessary because adaptive reuse and ignored setup cost can manufacture apparent wins.

The rival literature is equally important. No-free-lunch results make algorithm advantage domain-dependent. Koopman theory supplies exact linear observable dynamics in principle, while finite closed representations containing the state fail for broad nonlinear classes. Those are boundaries on the node, not defects to hide.

## Authority boundary

This is an appraisal and reading-list package. It creates no source edge, warrant, graph mutation, score change, brittleness change, fault closure, monograph edit, commit, or push.

The next gate is `BUILD_COMPOBS_1_TYPED_SOURCE_EDGE_PROPOSALS`.
"""
    report = """# Computational Observability External Appraisal Report

## Bottom line

The proposed node is now well seeded for a later edge-by-edge review. The strongest external precedents are not one monolithic theory. They are a set of compatible constraints:

1. Wolfram supplies the broad irreducibility and computational-equivalence background, but not a theorem proving this node.
2. Israeli and Goldenfeld show that selected coarse observables can possess exact reduced dynamics even when microscopic dynamics are computationally difficult.
3. Computational mechanics and predictive rate-distortion define future-distribution equivalence and controlled lossy prediction.
4. V-information and the decodable information bottleneck make usable information relative to a predictive family.
5. Lumpability and bisimulation show that observational equivalence alone is not enough for closed quotient dynamics.
6. Classical and engineering similitude require preserved relations and governing equations; approximate bisimulation adds explicit metric tolerance.
7. Held-out validation and amortized analysis protect shortcut claims from test reuse and hidden construction cost.
8. No-free-lunch and finite-Koopman counterexamples prohibit global promotion from a bounded win.

## What remains unresolved

Barenblatt and Tarjan were not available as complete full text in this slice. The word `subalgebra` remains withheld. Most importantly, no source has yet been assigned a typed graph relation or warrant. Each proposed source-to-claim relation must be independently reviewable and rejectable in the next gate.
"""

    write_json(PACKAGE / "appraisal-contract.json", contract)
    write_json(PACKAGE / "appraisal-state.json", state)
    write_jsonl(PACKAGE / "claim-boundaries-readback.jsonl", claim_boundaries)
    write_jsonl(PACKAGE / "search-execution.jsonl", SEARCH_EXECUTIONS)
    write_jsonl(PACKAGE / "inherited-candidate-appraisals.jsonl", inherited_rows)
    write_jsonl(PACKAGE / "discovered-source-registry.jsonl", discovered)
    write_jsonl(PACKAGE / "source-registry.jsonl", SOURCES)
    write_jsonl(PACKAGE / "full-text-source-appraisals.jsonl", appraisals)
    write_jsonl(PACKAGE / "source-excerpts.jsonl", excerpts)
    write_jsonl(PACKAGE / "role-coverage.jsonl", coverage)
    write_jsonl(PACKAGE / "reading-list.jsonl", reading_list)
    write_jsonl(PACKAGE / "unresolved-access-and-identity.jsonl", unresolved)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    (PACKAGE / "appraisal-report.md").write_text(report, encoding="utf-8")

    content_names = [
        "README.md",
        "appraisal-contract.json",
        "appraisal-report.md",
        "appraisal-state.json",
        "claim-boundaries-readback.jsonl",
        "discovered-source-registry.jsonl",
        "full-text-source-appraisals.jsonl",
        "inherited-candidate-appraisals.jsonl",
        "reading-list.jsonl",
        "role-coverage.jsonl",
        "search-execution.jsonl",
        "source-excerpts.jsonl",
        "source-registry.jsonl",
        "unresolved-access-and-identity.jsonl",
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
    write_json(PACKAGE / "appraisal.lock.json", lock)


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""Build the locked REF-5 / REF-8 external literature appraisal package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
PARENT = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-ref-5-ref-8-v0.1"
)
INTAKE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-ref-5-ref-8-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-external-appraisal-ref-5-ref-8-v0.1"
)

PACKAGE_ID = "critical-band-external-appraisal-ref-5-ref-8-v0.1"
STATUS = "EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL_COMPLETE_EDGE_WORK_NOT_STARTED"
NEXT_GATE = "BUILD_REF_5_REF_8_TYPED_SOURCE_EDGE_PROPOSALS"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-ref-5-ref-8-v0.1/manifest.json":
        "3fdb61cc66fa2b3322cdbd79d98289405c1b15292f8c7b8325e41bb7c11fc239",
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-ref-5-ref-8-v0.1/adjudication.lock.json":
        "e44733ba4336548ff3b8c7095a4e9b4b6bebdd36c4629e2cf165f7b93e384ca0",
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
    "brittleness_recalculated": False,
    "faults_closed": False,
    "monograph_edited": False,
    "commit_created": False,
    "pushed": False,
}

SEARCH_EXECUTIONS = [
    {
        "search_id": "SEARCH-REF-5-DEFINITION",
        "node_id": "REF-5",
        "role": "CLOSEST_DEFINITIONAL_PRECEDENT",
        "query": "desired reference command modified admissible reference constraints reference governor",
        "surfaces": ["Crossref/DOI metadata", "publisher metadata", "institutional author manuscript"],
        "result_source_ids": ["EXT-REF5-GARONE-2017"],
        "execution_date": "2026-08-25",
        "scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
    },
    {
        "search_id": "SEARCH-REF-5-DERIVATION",
        "node_id": "REF-5",
        "role": "MEASUREMENT_OR_DERIVATION_METHOD",
        "query": "maximal output admissible set state control constraints algorithm",
        "surfaces": ["Crossref/DOI metadata", "IEEE metadata", "author-hosted full text"],
        "result_source_ids": ["EXT-REF5-GILBERT-TAN-1991"],
        "execution_date": "2026-08-25",
        "scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
    },
    {
        "search_id": "SEARCH-REF-5-RIVAL",
        "node_id": "REF-5",
        "role": "RIVAL_OR_LIMITATION",
        "query": "reference governor desired reference modified reference constraints feasibility uncertainty",
        "surfaces": ["Crossref/DOI metadata", "institutional author manuscript"],
        "result_source_ids": ["EXT-REF5-GARONE-2017"],
        "execution_date": "2026-08-25",
        "scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
    },
    {
        "search_id": "SEARCH-REF-5-SAFETY",
        "node_id": "REF-5",
        "role": "SAFETY_OR_VIABILITY_BOUNDARY",
        "query": "safe set viability kernel model uncertainty learning based control",
        "surfaces": ["Crossref/DOI metadata", "arXiv full text", "IEEE metadata"],
        "result_source_ids": ["EXT-REF5-FISAC-2019"],
        "execution_date": "2026-08-25",
        "scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
    },
    {
        "search_id": "SEARCH-REF-8-ARCHITECTURE",
        "node_id": "REF-8",
        "role": "ARCHITECTURE_PRECEDENT",
        "query": "constrained model predictive control finite horizon optimal trajectory current state",
        "surfaces": ["Crossref/DOI metadata", "publisher metadata", "archived repository full text"],
        "result_source_ids": ["EXT-REF8-MAYNE-2000"],
        "execution_date": "2026-08-25",
        "scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
    },
    {
        "search_id": "SEARCH-REF-8-RANKING",
        "node_id": "REF-8",
        "role": "TRAJECTORY_RANKING_METHOD",
        "query": "stochastic model predictive control chance constraints uncertainty cost function trajectory",
        "surfaces": ["Crossref/DOI metadata", "institutional repository metadata", "archived repository full text"],
        "result_source_ids": ["EXT-REF8-MAYNE-2000", "EXT-REF8-MESBAH-2016"],
        "execution_date": "2026-08-25",
        "scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
    },
    {
        "search_id": "SEARCH-REF-8-MISMATCH",
        "node_id": "REF-8",
        "role": "MODEL_MISMATCH_OR_FAILURE_MODE",
        "query": "learning based MPC approximate model uncertainty safety performance two models",
        "surfaces": ["Crossref/DOI metadata", "arXiv full text"],
        "result_source_ids": ["EXT-REF8-ASWANI-2013", "EXT-REF8-KOLLER-2019"],
        "execution_date": "2026-08-25",
        "scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
    },
    {
        "search_id": "SEARCH-REF-8-AUTHORITY",
        "node_id": "REF-8",
        "role": "SIMULATION_TO_ACTION_AUTHORITY_BOUNDARY",
        "query": "model simulation credibility intended use technical authority standard",
        "surfaces": ["NASA Technical Standards official site", "official standard full text"],
        "result_source_ids": ["EXT-REF8-NASA-STD-7009B"],
        "execution_date": "2026-08-25",
        "scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
    },
]

DISCOVERED_SOURCES = [
    {
        "source_id": "EXT-REF5-GARONE-2017",
        "node_ids": ["REF-5"],
        "title": "Reference and Command Governors for Systems with Constraints: A Survey on Theory and Applications",
        "authors": ["Emanuele Garone", "Stefano Di Cairano", "Ilya V. Kolmanovsky"],
        "publication_year": 2017,
        "source_type": "PEER_REVIEWED_SURVEY",
        "venue": "Automatica 75, 306-328",
        "doi": "10.1016/j.automatica.2016.08.013",
        "landing_page_url": "https://doi.org/10.1016/j.automatica.2016.08.013",
        "full_text_url": "https://merl.com/publications/docs/TR2016-102.pdf",
        "full_text_access": "INSTITUTIONAL_AUTHOR_MANUSCRIPT",
        "full_text_sha256": "9d7119fc30a146e2ed6be45a20372d46256415383fe3f873db88408be5370c70",
        "pdf_pages": 35,
        "roles": ["CLOSEST_DEFINITIONAL_PRECEDENT", "RIVAL_OR_LIMITATION"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF5-GILBERT-TAN-1991",
        "node_ids": ["REF-5"],
        "title": "Linear Systems with State and Control Constraints: The Theory and Application of Maximal Output Admissible Sets",
        "authors": ["Elmer G. Gilbert", "Kok Tin Tan"],
        "publication_year": 1991,
        "source_type": "PEER_REVIEWED_RESEARCH_ARTICLE",
        "venue": "IEEE Transactions on Automatic Control 36(9), 1008-1020",
        "doi": "10.1109/9.83532",
        "landing_page_url": "https://doi.org/10.1109/9.83532",
        "full_text_url": "https://web.eecs.umich.edu/~grizzle/GilbertFest/Gilbert%2865%29.pdf",
        "full_text_access": "AUTHOR_HOSTED_PUBLISHED_COPY",
        "full_text_sha256": "64883285882f7631c749e65f1b1197d31ca8b51aba83916df92a2aaaf61e0d61",
        "pdf_pages": 13,
        "roles": ["MEASUREMENT_OR_DERIVATION_METHOD"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF5-FISAC-2019",
        "node_ids": ["REF-5"],
        "title": "A General Safety Framework for Learning-Based Control in Uncertain Robotic Systems",
        "authors": ["Jaime F. Fisac", "Anayo K. Akametalu", "Melanie N. Zeilinger", "Shahab Kaynama", "Jeremy Gillula", "Claire J. Tomlin"],
        "publication_year": 2019,
        "source_type": "PEER_REVIEWED_RESEARCH_ARTICLE",
        "venue": "IEEE Transactions on Automatic Control 64(7), 2737-2752",
        "doi": "10.1109/TAC.2018.2876389",
        "landing_page_url": "https://doi.org/10.1109/TAC.2018.2876389",
        "full_text_url": "https://arxiv.org/pdf/1705.01292",
        "full_text_access": "AUTHOR_PREPRINT",
        "full_text_sha256": "930b372b2ceaababa36770128981f1fb70c5f9a9d2f3cf7050f09394ff3217b4",
        "pdf_pages": 16,
        "roles": ["SAFETY_OR_VIABILITY_BOUNDARY"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF8-MAYNE-2000",
        "node_ids": ["REF-8"],
        "title": "Constrained Model Predictive Control: Stability and Optimality",
        "authors": ["D. Q. Mayne", "J. B. Rawlings", "C. V. Rao", "P. O. M. Scokaert"],
        "publication_year": 2000,
        "source_type": "PEER_REVIEWED_SURVEY_AND_SYNTHESIS",
        "venue": "Automatica 36(6), 789-814",
        "doi": "10.1016/S0005-1098(99)00214-9",
        "landing_page_url": "https://doi.org/10.1016/S0005-1098(99)00214-9",
        "full_text_url": "https://web.archive.org/web/20191018233414id_/http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.231.3109&rep=rep1&type=pdf",
        "full_text_access": "ARCHIVED_REPOSITORY_COPY",
        "full_text_sha256": "5d3ca7a393fb9341da062a7df2e4463ae90ec2717db0418a39ce21fc3375aa31",
        "pdf_pages": 26,
        "roles": ["ARCHITECTURE_PRECEDENT", "TRAJECTORY_RANKING_METHOD"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF8-MESBAH-2016",
        "node_ids": ["REF-8"],
        "title": "Stochastic Model Predictive Control: An Overview and Perspectives for Future Research",
        "authors": ["Ali Mesbah"],
        "publication_year": 2016,
        "source_type": "PEER_REVIEWED_OVERVIEW",
        "venue": "IEEE Control Systems 36(6), 30-44",
        "doi": "10.1109/MCS.2016.2602087",
        "landing_page_url": "https://doi.org/10.1109/MCS.2016.2602087",
        "full_text_url": "https://escholarship.org/uc/item/1wt3d4vr",
        "full_text_access": "INSTITUTIONAL_REPOSITORY_COPY_RETRIEVED_FROM_WEB_ARCHIVE_AFTER_LIVE_403",
        "full_text_sha256": "f487a833469b3188b027745ac8b041c07bfaf2f405f837a1242bf1aff58de6de",
        "pdf_pages": 16,
        "roles": ["TRAJECTORY_RANKING_METHOD", "UNCERTAINTY_AND_RISK_LIMITATION"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF8-ASWANI-2013",
        "node_ids": ["REF-8"],
        "title": "Provably Safe and Robust Learning-Based Model Predictive Control",
        "authors": ["Anil Aswani", "Humberto Gonzalez", "S. Shankar Sastry", "Claire Tomlin"],
        "publication_year": 2013,
        "source_type": "PEER_REVIEWED_RESEARCH_ARTICLE",
        "venue": "Automatica 49(5), 1216-1226",
        "doi": "10.1016/j.automatica.2013.02.003",
        "landing_page_url": "https://doi.org/10.1016/j.automatica.2013.02.003",
        "full_text_url": "https://arxiv.org/pdf/1107.2487",
        "full_text_access": "AUTHOR_PREPRINT",
        "full_text_sha256": "08ddaa1c8d09845b54ae3e8a9ddaf6cf085045a6bcee4694ec07359136baf5bc",
        "pdf_pages": 13,
        "roles": ["MODEL_MISMATCH_OR_FAILURE_MODE"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF8-KOLLER-2019",
        "node_ids": ["REF-8"],
        "title": "Learning-based Model Predictive Control for Safe Exploration and Reinforcement Learning",
        "authors": ["Torsten Koller", "Felix Berkenkamp", "Matteo Turchetta", "Andreas Krause"],
        "publication_year": 2019,
        "source_type": "PRIMARY_PREPRINT",
        "venue": "arXiv:1906.12189",
        "doi": "10.48550/arXiv.1906.12189",
        "landing_page_url": "https://arxiv.org/abs/1906.12189",
        "full_text_url": "https://arxiv.org/pdf/1906.12189",
        "full_text_access": "OPEN_PREPRINT",
        "full_text_sha256": "18f1fb9b13fc7f9a78c88ec2603ad7b849c1cc8a337828114e67e2cf9d665b56",
        "pdf_pages": 14,
        "roles": ["SUPPLEMENTAL_RECURSIVE_FEASIBILITY_METHOD"],
        "route_status": "RETAIN_FOR_SUPPLEMENTAL_READING_NOT_CORE_ROLE_SUPPORT",
    },
    {
        "source_id": "EXT-REF8-NASA-STD-7009B",
        "node_ids": ["REF-8"],
        "title": "NASA-STD-7009B: Standard for Models and Simulations",
        "authors": ["National Aeronautics and Space Administration"],
        "publication_year": 2024,
        "source_type": "OFFICIAL_TECHNICAL_STANDARD",
        "venue": "NASA Technical Standards System",
        "doi": "",
        "landing_page_url": "https://standards.nasa.gov/standard/nasa/nasa-std-7009",
        "full_text_url": "https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf",
        "full_text_access": "OFFICIAL_FULL_TEXT",
        "full_text_sha256": "7b95a2065325dc3035c35ce110557d817555d3f22210ce5f6ce0bb2fb4ccd8b4",
        "pdf_pages": 88,
        "roles": ["SIMULATION_TO_ACTION_AUTHORITY_BOUNDARY"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_BOUNDARY_EDGE_PROPOSAL_NOT_SCIENTIFIC_SUPPORT",
    },
]

DISCOVERED_APPRAISALS = [
    {
        "source_id": "EXT-REF5-GARONE-2017",
        "node_id": "REF-5",
        "fit_class": "CLOSE_DEFINITIONAL_AND_LIMITATION_PRECEDENT",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "locators": ["PDF p.3, article Introduction", "Figure 1 and surrounding text"],
        "claim_fit": "Separates a desired reference command r(t) from a modified command v(t) generated to prevent predicted constraint violations.",
        "limitation": "Does not define the four-class REF taxonomy and does not make a desired reference feasible, safe, empirically realized, or authorized.",
        "decision": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF5-GILBERT-TAN-1991",
        "node_id": "REF-5",
        "fit_class": "ADMISSIBLE_REGION_DERIVATION_PRECEDENT",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "locators": ["PDF p.1, printed p.1008, Abstract and Introduction", "PDF p.2, equations 1.7-1.8"],
        "claim_fit": "Defines output-admissible sets and the maximal output-admissible set of initial states whose future motion satisfies declared pointwise constraints, with constructive algorithms in the discrete-time case.",
        "limitation": "Linear-system result under declared dynamics and constraints; it is not a universal derivation of Omega* and does not address epistemic reference classes.",
        "decision": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF5-FISAC-2019",
        "node_id": "REF-5",
        "fit_class": "VIABILITY_AND_MODEL_UNCERTAINTY_BOUNDARY",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "locators": ["PDF p.5, Section III.A, Definitions 1-3 and Proposition 3", "PDF pp.5-6, model-bound caveats"],
        "claim_fit": "Identifies a safe set with a viability-theoretic discriminating kernel under bounded model disturbance and shows how the set depends on uncertainty assumptions.",
        "limitation": "Safety guarantees require the disturbance bound to capture actual model error; a computed set is conditional on model and constraint assumptions.",
        "decision": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF8-MAYNE-2000",
        "node_id": "REF-8",
        "fit_class": "CONSTRAINED_RECEDING_HORIZON_ARCHITECTURE_PRECEDENT",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "locators": ["PDF pp.1-2, Sections 1.1-1.2", "printed p.790, equations 1.5-1.9"],
        "claim_fit": "Formalizes finite-horizon constrained optimization from the current state, an objective over a candidate control sequence, terminal constraints, and application of only the first optimized action.",
        "limitation": "MPC is a control architecture, not the REF-8 construct; it does not supply jurisdiction or action authority and relies on a declared system model and objective.",
        "decision": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF8-MESBAH-2016",
        "node_id": "REF-8",
        "fit_class": "STOCHASTIC_RANKING_AND_RISK_PRECEDENT",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "locators": ["PDF pp.2-3, printed pp.30-31"],
        "claim_fit": "Reviews repeated constrained optimal-control ranking and probabilistic uncertainty handling through stochastic objectives and chance constraints.",
        "limitation": "Chance constraints permit a declared probability of violation and depend on adequate uncertainty characterization; they are not an authority or safety certificate.",
        "decision": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF8-ASWANI-2013",
        "node_id": "REF-8",
        "fit_class": "MODEL_MISMATCH_AND_TWO_MODEL_SAFETY_PRECEDENT",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "locators": ["PDF p.1, Abstract and Introduction", "PDF p.10, invariant-set implementation discussion"],
        "claim_fit": "Separates a learned performance model from an approximate model with bounded uncertainty used for robustness and constraint checks.",
        "limitation": "Guarantees remain conditional on the prescribed uncertainty bound, invariant-set construction, excitation, and the paper's system assumptions.",
        "decision": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
    },
    {
        "source_id": "EXT-REF8-KOLLER-2019",
        "node_id": "REF-8",
        "fit_class": "SUPPLEMENTAL_SAFE_RETURN_AND_RECURSIVE_FEASIBILITY_METHOD",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "locators": ["PDF p.1, Abstract", "PDF p.8, terminal set and recursive-feasibility discussion"],
        "claim_fit": "Uses a terminal safe-set constraint and a return trajectory to preserve recursive feasibility while optimizing an exploratory objective.",
        "limitation": "The method assumes access to the true state in the core derivation and remains domain- and model-conditional; it is supplemental rather than a complete REF-8 precedent.",
        "decision": "RETAIN_FOR_SUPPLEMENTAL_READING_NOT_CORE_ROLE_SUPPORT",
    },
    {
        "source_id": "EXT-REF8-NASA-STD-7009B",
        "node_id": "REF-8",
        "fit_class": "SIMULATION_GOVERNANCE_AND_AUTHORITY_BOUNDARY",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "locators": ["PDF p.8, Section 1 Scope and Purpose", "PDF p.21, M&S 43 acceptance criteria"],
        "claim_fit": "Requires intended-use acceptance criteria, credibility assessment, and delegated technical-authority approval for NASA model-and-simulation use.",
        "limitation": "Governance standard for NASA activities; it is not scientific evidence that a REF-8 simulation is correct or that an intervention is safe or effective.",
        "decision": "ROUTE_TO_FUTURE_TYPED_BOUNDARY_EDGE_PROPOSAL_NOT_SCIENTIFIC_SUPPORT",
    },
]

SOURCE_EXCERPTS = [
    {
        "excerpt_id": "EXCERPT-REF5-GARONE-01",
        "source_id": "EXT-REF5-GARONE-2017",
        "node_id": "REF-5",
        "locator": "PDF p.3, Introduction",
        "short_verbatim_anchor": "desired reference command r(t) ... generates a modified reference command v(t)",
        "appraisal_paraphrase": "The governor changes a desired command only when prediction under the current state indicates constraint violation.",
    },
    {
        "excerpt_id": "EXCERPT-REF5-GILBERT-01",
        "source_id": "EXT-REF5-GILBERT-TAN-1991",
        "node_id": "REF-5",
        "locator": "PDF p.1, printed p.1008",
        "short_verbatim_anchor": "safe set of initial conditions ... maximal output admissible set",
        "appraisal_paraphrase": "Admissibility is represented as a set of initial states whose ensuing motion remains within the declared constraint set.",
    },
    {
        "excerpt_id": "EXCERPT-REF5-FISAC-01",
        "source_id": "EXT-REF5-FISAC-2019",
        "node_id": "REF-5",
        "locator": "PDF p.5, Proposition 3",
        "short_verbatim_anchor": "discriminating kernel of the constraint set K is the zero superlevel set",
        "appraisal_paraphrase": "The safe region is derived from a viability value function and remains conditional on bounded uncertainty.",
    },
    {
        "excerpt_id": "EXCERPT-REF8-MAYNE-01",
        "source_id": "EXT-REF8-MAYNE-2000",
        "node_id": "REF-8",
        "locator": "PDF p.1, Section 1.1",
        "short_verbatim_anchor": "the optimization yields an optimal control sequence and the first control in this sequence is applied",
        "appraisal_paraphrase": "MPC evaluates a constrained finite-horizon sequence from the current state but executes only the first action before replanning.",
    },
    {
        "excerpt_id": "EXCERPT-REF8-MESBAH-01",
        "source_id": "EXT-REF8-MESBAH-2016",
        "node_id": "REF-8",
        "locator": "PDF p.2, printed p.30",
        "short_verbatim_anchor": "The first element of the sequence of optimal control actions is applied to the system",
        "appraisal_paraphrase": "The stochastic extension keeps the receding-horizon loop while adding probabilistic descriptions and chance constraints.",
    },
    {
        "excerpt_id": "EXCERPT-REF8-ASWANI-01",
        "source_id": "EXT-REF8-ASWANI-2013",
        "node_id": "REF-8",
        "locator": "PDF p.1, Abstract",
        "short_verbatim_anchor": "safety and performance can be decoupled ... by maintaining two models of the system",
        "appraisal_paraphrase": "A learned model ranks performance while a bounded approximate model carries the robustness check.",
    },
    {
        "excerpt_id": "EXCERPT-REF8-KOLLER-01",
        "source_id": "EXT-REF8-KOLLER-2019",
        "node_id": "REF-8",
        "locator": "PDF p.1, Abstract",
        "short_verbatim_anchor": "terminal set constraint ... recursively guarantee the existence of safe control actions",
        "appraisal_paraphrase": "Candidate exploration is coupled to a feasible return into a declared safe set.",
    },
    {
        "excerpt_id": "EXCERPT-REF8-NASA-01",
        "source_id": "EXT-REF8-NASA-STD-7009B",
        "node_id": "REF-8",
        "locator": "PDF p.8, Section 1 Scope",
        "short_verbatim_anchor": "acceptance criteria are defined by the program/project and approved by the delegated NASA Technical Authority",
        "appraisal_paraphrase": "Simulation use is governed by intended-use criteria and a separately delegated approval function.",
    },
]

INHERITED_APPRAISALS = {
    "INTAKE-EXTEDGE-01556": {
        "identity_status": "DOI_AND_TITLE_VERIFIED",
        "actual_title": "Computing the admissible reference state-trajectories for differentially non-flat kinematics of non-Standard N-Trailers",
        "full_text_status": "PAYWALLED_PRIMARY_ABSTRACT_APPRAISED",
        "fit_class": "DOMAIN_SPECIFIC_ADMISSIBLE_TRAJECTORY_EXAMPLE",
        "decision": "EXCLUDE_FROM_REF5_SEED_RETAIN_AS_DOMAIN_EXAMPLE_ONLY",
        "reason": "Robot-specific reconstruction of non-jackknifing N-trailer trajectories does not define the general typed desired/admissible reference object.",
    },
    "INTAKE-EXTEDGE-01557": {
        "identity_status": "IDENTITY_UNRESOLVED_OBSOLETE_OR_DEAD_REFERENCE_ENTRY",
        "actual_title": "Reference State",
        "full_text_status": "NO_RECOVERABLE_PRIMARY_CONTENT",
        "fit_class": "UNRESOLVED_AMBIGUOUS_REFERENCE_ENTRY",
        "decision": "EXCLUDE_IDENTITY_AND_CONTENT_NOT_ESTABLISHED",
        "reason": "No author, date, definition, or recoverable primary content was established; the title is too ambiguous for claim use.",
    },
    "INTAKE-EXTEDGE-01558": {
        "identity_status": "DOI_AND_TITLE_VERIFIED",
        "actual_title": "Transitive Taint Propagation for Shared Agent State: An Empirical Evaluation Measured Accuracy, the Soundness Boundary, and Performance of a Reference Implementation",
        "full_text_status": "TITLE_AND_METADATA_SCOPE_REJECTION",
        "fit_class": "DOMAIN_MISMATCH",
        "decision": "EXCLUDE_DOMAIN_MISMATCH",
        "reason": "Shared-agent taint propagation is unrelated to a desired or admissible target reference.",
    },
    "INTAKE-EXTEDGE-01559": {
        "identity_status": "DOI_TITLE_AND_ARXIV_FULL_TEXT_VERIFIED",
        "actual_title": "CausalSR: Structural Causal Model-Driven Super-Resolution with Counterfactual Inference",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "full_text_sha256": "468f2bc75a1a690dc61c5a40a42a704a277de150046037c4645f425e9c42adb4",
        "fit_class": "DOMAIN_MISMATCH",
        "decision": "EXCLUDE_DOMAIN_MISMATCH",
        "reason": "The counterfactuals concern image-degradation restoration, not a typed desired/admissible reference object.",
    },
    "INTAKE-EXTEDGE-01572": {
        "identity_status": "FULL_BIBLIOGRAPHIC_IDENTITY_AND_FULL_TEXT_VERIFIED",
        "actual_title": "Geomstats: A Python Package for Riemannian Geometry in Machine Learning",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "full_text_sha256": "0975585680355c4239c1c4c5bd32a1022849ec711358cad32dd109e21347ffe9",
        "fit_class": "ADJACENT_GEOMETRIC_COMPUTATION_METHOD",
        "decision": "RETAIN_FOR_SUPPLEMENTAL_READING_NOT_REF8_SUPPORT",
        "reason": "Provides geodesics and Riemannian computation but not constrained counterfactual-trajectory ranking, target-relative cost-to-go, or action-authority rules.",
    },
    "INTAKE-EXTEDGE-01573": {
        "identity_status": "ARXIV_ID_TITLE_AND_FULL_TEXT_VERIFIED",
        "actual_title": "Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "full_text_sha256": "8dc25353e089b97e8f4a4474df3670f57fde0568a3a2ec08a51c234261051ca8",
        "fit_class": "ADJACENT_NEURAL_GEOMETRY_INTERVENTION_METHOD",
        "decision": "RETAIN_FOR_SUPPLEMENTAL_READING_NOT_REF8_SUPPORT",
        "reason": "Studies geometry-aware activation steering, not the declared-dynamics, constrained, target-relative candidate trajectory architecture in REF-8.",
    },
    "INTAKE-EXTEDGE-01574": {
        "identity_status": "INHERITED_TITLE_IDENTIFIER_MISMATCH",
        "expected_title": "Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior",
        "actual_title": "Not All Language Model Features Are One-Dimensionally Linear",
        "full_text_status": "ACTUAL_FULL_TEXT_APPRAISED_TO_CONFIRM_MISMATCH",
        "full_text_sha256": "7deac9292ce973801611fee3f07478731f982088b52ae70a55e5f5e146476cb6",
        "fit_class": "METADATA_IDENTITY_FAILURE_AND_DOMAIN_MISMATCH",
        "decision": "EXCLUDE_FAIL_CLOSED_IDENTITY_MISMATCH",
        "reason": "arXiv:2405.14860 resolves to the Engels et al. ICLR 2025 paper, not the inherited Manifold Steering title.",
    },
    "INTAKE-EXTEDGE-01575": {
        "identity_status": "DOI_TITLE_AND_ARXIV_FULL_TEXT_VERIFIED_DUPLICATE_SOURCE",
        "actual_title": "CausalSR: Structural Causal Model-Driven Super-Resolution with Counterfactual Inference",
        "full_text_status": "FULL_TEXT_APPRAISED",
        "full_text_sha256": "468f2bc75a1a690dc61c5a40a42a704a277de150046037c4645f425e9c42adb4",
        "fit_class": "DOMAIN_MISMATCH",
        "decision": "EXCLUDE_DOMAIN_MISMATCH",
        "reason": "Image super-resolution counterfactual inference does not implement REF-8 trajectory ranking or its authority boundary.",
    },
}

ROLE_COVERAGE = [
    {"node_id": "REF-5", "role": "CLOSEST_DEFINITIONAL_PRECEDENT", "source_ids": ["EXT-REF5-GARONE-2017"], "coverage": "CANDIDATE_COVERED_NOT_WARRANTED"},
    {"node_id": "REF-5", "role": "MEASUREMENT_OR_DERIVATION_METHOD", "source_ids": ["EXT-REF5-GILBERT-TAN-1991"], "coverage": "CANDIDATE_COVERED_NOT_WARRANTED"},
    {"node_id": "REF-5", "role": "RIVAL_OR_LIMITATION", "source_ids": ["EXT-REF5-GARONE-2017"], "coverage": "CANDIDATE_COVERED_NOT_WARRANTED"},
    {"node_id": "REF-5", "role": "SAFETY_OR_VIABILITY_BOUNDARY", "source_ids": ["EXT-REF5-FISAC-2019"], "coverage": "CANDIDATE_COVERED_NOT_WARRANTED"},
    {"node_id": "REF-8", "role": "ARCHITECTURE_PRECEDENT", "source_ids": ["EXT-REF8-MAYNE-2000"], "coverage": "CANDIDATE_COVERED_NOT_WARRANTED"},
    {"node_id": "REF-8", "role": "TRAJECTORY_RANKING_METHOD", "source_ids": ["EXT-REF8-MAYNE-2000", "EXT-REF8-MESBAH-2016"], "coverage": "CANDIDATE_COVERED_NOT_WARRANTED"},
    {"node_id": "REF-8", "role": "MODEL_MISMATCH_OR_FAILURE_MODE", "source_ids": ["EXT-REF8-ASWANI-2013", "EXT-REF8-KOLLER-2019"], "coverage": "CANDIDATE_COVERED_NOT_WARRANTED"},
    {"node_id": "REF-8", "role": "SIMULATION_TO_ACTION_AUTHORITY_BOUNDARY", "source_ids": ["EXT-REF8-NASA-STD-7009B"], "coverage": "BOUNDARY_CANDIDATE_COVERED_NOT_SCIENTIFIC_SUPPORT"},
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

    claim_boundaries = read_jsonl(PARENT / "claim-boundaries.jsonl")
    inherited = read_jsonl(INTAKE / "external-source-intake.jsonl")
    if [row["node_id"] for row in claim_boundaries] != ["REF-5", "REF-8"]:
        raise RuntimeError("unexpected parent claim-boundary roster")
    if {row["intake_id"] for row in inherited} != set(INHERITED_APPRAISALS):
        raise RuntimeError("inherited external candidate roster changed")

    inherited_rows = []
    for row in inherited:
        decision = INHERITED_APPRAISALS[row["intake_id"]]
        inherited_rows.append({
            "appraisal_id": f"APPRAISAL-{row['intake_id']}",
            "intake_id": row["intake_id"],
            "node_id": row["node_id"],
            "external_source_id": row["parent_source"]["external_source_id"],
            "inherited_title": row["parent_source"]["title"],
            "inherited_doi": row["parent_source"].get("doi", ""),
            **decision,
            "typed_edge_created": False,
            "warrant_status": "NO_WARRANT",
        })

    reading_list = []
    priority = {
        "EXT-REF5-GARONE-2017": 1,
        "EXT-REF5-GILBERT-TAN-1991": 1,
        "EXT-REF5-FISAC-2019": 1,
        "EXT-REF8-MAYNE-2000": 1,
        "EXT-REF8-MESBAH-2016": 1,
        "EXT-REF8-ASWANI-2013": 1,
        "EXT-REF8-NASA-STD-7009B": 1,
        "EXT-REF8-KOLLER-2019": 2,
    }
    appraisal_by_source = {row["source_id"]: row for row in DISCOVERED_APPRAISALS}
    for source in DISCOVERED_SOURCES:
        appraisal = appraisal_by_source[source["source_id"]]
        reading_list.append({
            "reading_id": f"READ-{source['source_id']}",
            "source_id": source["source_id"],
            "node_ids": source["node_ids"],
            "priority": priority[source["source_id"]],
            "roles": source["roles"],
            "read_first": appraisal["locators"],
            "purpose": appraisal["claim_fit"],
            "do_not_infer": appraisal["limitation"],
            "support_status": "CANDIDATE_ONLY_NO_TYPED_EDGE_NO_WARRANT",
        })

    unresolved = [
        {
            "issue_id": "UNRESOLVED-REF5-SPRINGER-IDENTITY",
            "node_id": "REF-5",
            "intake_id": "INTAKE-EXTEDGE-01557",
            "issue": "The inherited SpringerReference DOI did not yield recoverable authorship, date, definition, or primary content.",
            "state": "FAIL_CLOSED_EXCLUDED",
        },
        {
            "issue_id": "MISMATCH-REF8-ARXIV-2405-14860",
            "node_id": "REF-8",
            "intake_id": "INTAKE-EXTEDGE-01574",
            "issue": "The inherited title does not match arXiv:2405.14860, which resolves to Engels et al., Not All Language Model Features Are One-Dimensionally Linear.",
            "state": "FAIL_CLOSED_EXCLUDED",
        },
        {
            "issue_id": "ACCESS-REF8-MESBAH-LIVE-PDF",
            "node_id": "REF-8",
            "source_id": "EXT-REF8-MESBAH-2016",
            "issue": "The live eScholarship PDF endpoint returned HTTP 403 during appraisal; a byte-identifiable archived repository copy was used.",
            "state": "APPRAISED_WITH_ACCESS_CAVEAT",
        },
        {
            "issue_id": "TERMINOLOGY-REF8-PRA",
            "node_id": "REF-8",
            "issue": "No exact internal source expanded PRA.",
            "state": "PRA_EXPANSION_UNRESOLVED_DO_NOT_INVENT",
        },
    ]

    contract = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "selected_node_ids": ["REF-5", "REF-8"],
        "parent_hashes": PARENT_HASHES,
        "search_scope": "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW",
        "required_roles": {"REF-5": [row["role"] for row in ROLE_COVERAGE if row["node_id"] == "REF-5"], "REF-8": [row["role"] for row in ROLE_COVERAGE if row["node_id"] == "REF-8"]},
        "authority": AUTHORITY,
        "prohibitions": [
            "Do not treat a retained source as support before a typed edge is proposed, reviewed, and warranted.",
            "Do not infer safety, causal validity, feasibility, jurisdiction, or action authority from simulation or ranking.",
            "Do not expand PRA without an exact internal definition.",
            "Do not recalculate brittleness or close REF-5 or REF-8 faults in this gate.",
        ],
    }

    counts = {
        "selected_nodes": 2,
        "search_executions": len(SEARCH_EXECUTIONS),
        "required_roles": len(ROLE_COVERAGE),
        "roles_with_candidate_coverage": len(ROLE_COVERAGE),
        "inherited_candidates_appraised": len(inherited_rows),
        "inherited_full_text_candidate_records": sum(row["full_text_status"] in {"FULL_TEXT_APPRAISED", "ACTUAL_FULL_TEXT_APPRAISED_TO_CONFIRM_MISMATCH"} for row in inherited_rows),
        "discovered_sources_appraised_from_full_text": len(DISCOVERED_APPRAISALS),
        "unique_full_text_documents_appraised": 12,
        "core_sources_routed_to_edge_proposal": sum(source["route_status"].startswith("ROUTE_TO_FUTURE_TYPED") for source in DISCOVERED_SOURCES),
        "supplemental_discovered_sources": sum(source["route_status"].startswith("RETAIN_FOR_SUPPLEMENTAL") for source in DISCOVERED_SOURCES),
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrants": 0,
        "brittleness_recalculations": 0,
        "fault_closures": 0,
    }
    state = {
        "package_id": PACKAGE_ID,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "authority": AUTHORITY,
        "terminology_status": "PRA_EXPANSION_UNRESOLVED_DO_NOT_INVENT",
    }

    readme = """# Critical-Band External Literature Appraisal: REF-5 and REF-8 v0.1

This package executes the bounded external search and full-text appraisal gate for the frozen REF-5 and REF-8 claim boundaries. It assesses all eight inherited metadata candidates, records identity and access failures, and routes stronger primary or official sources to a later typed-edge proposal gate.

## Result

- All eight inherited candidates were assessed. Five candidate records were checked against full text; three were rejected from title, metadata, abstract, or failed identity/access resolution.
- `arXiv:2405.14860` is a fail-closed identity mismatch: it resolves to *Not All Language Model Features Are One-Dimensionally Linear*, not *Manifold Steering*.
- Eight stronger sources were appraised from full text. Seven are routed as core candidates for later edge proposals; Koller et al. is retained as supplemental safe-return and recursive-feasibility reading.
- All eight preregistered search roles have candidate coverage, but coverage is not support.

## Research map

For **REF-5**, reference-governor theory distinguishes desired commands from constraint-modified commands; maximal output-admissible sets provide a derivation precedent for regions; viability theory supplies the safety and uncertainty boundary.

For **REF-8**, constrained and stochastic MPC provide finite-horizon candidate-sequence optimization under constraints and uncertainty; learning-based MPC exposes model-mismatch controls; NASA-STD-7009B supplies a separate governance example in which simulation acceptance depends on intended-use criteria and delegated technical authority.

## Authority boundary

This is a literature-appraisal package, not a support decision. No typed source edge, edge warrant, node warrant, brittleness update, fault closure, monograph edit, commit, or push occurred. `PRA` remains unresolved and unexpanded.

The next gate is `BUILD_REF_5_REF_8_TYPED_SOURCE_EDGE_PROPOSALS`.
"""
    report = """# REF-5 / REF-8 External Appraisal Report

## Bottom line

The inherited discovery list was mostly noisy: it contained two domain mismatches, a dead or unresolved reference entry, a title-to-arXiv identity mismatch, and only two genuinely adjacent geometry papers. None is ready to serve as direct support.

The targeted search produced a coherent candidate foundation. REF-5 now has separate sources for desired-versus-admissible command distinction, admissible-region derivation, and viability under model uncertainty. REF-8 now has separate sources for constrained receding-horizon architecture, uncertainty-aware ranking, model-mismatch safeguards, and the simulation-to-authority boundary.

## Important limits

- This was a bounded seed search, not a systematic or comprehensive literature review.
- Source routing records claim fit and limitations but creates no evidence edge.
- NASA-STD-7009B is a governance-boundary source, not scientific evidence for REF-8 performance.
- Geomstats and Manifold Steering remain adjacent reading, not direct REF-8 architecture support.
- The next gate must propose exact typed relationships and keep each proposal independently rejectable.
"""

    write_json(PACKAGE / "appraisal-contract.json", contract)
    write_json(PACKAGE / "appraisal-state.json", state)
    write_jsonl(PACKAGE / "claim-boundaries-readback.jsonl", claim_boundaries)
    write_jsonl(PACKAGE / "search-execution.jsonl", SEARCH_EXECUTIONS)
    write_jsonl(PACKAGE / "inherited-candidate-appraisals.jsonl", inherited_rows)
    write_jsonl(PACKAGE / "discovered-source-registry.jsonl", DISCOVERED_SOURCES)
    write_jsonl(PACKAGE / "full-text-source-appraisals.jsonl", DISCOVERED_APPRAISALS)
    write_jsonl(PACKAGE / "source-excerpts.jsonl", SOURCE_EXCERPTS)
    write_jsonl(PACKAGE / "role-coverage.jsonl", ROLE_COVERAGE)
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

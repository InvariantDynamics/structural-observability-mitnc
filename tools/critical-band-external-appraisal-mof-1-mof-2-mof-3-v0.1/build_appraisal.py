#!/usr/bin/env python3
"""Build the bounded MOF-1 / MOF-2 / MOF-3 external appraisal package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
INTAKE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-mof-1-mof-2-mof-3-v0.1"
)
ADJUDICATION = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1"
)

STATUS = "EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL_COMPLETE_EDGE_WORK_NOT_STARTED"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_PROPOSALS"
SEARCH_SCOPE = "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_OR_COMPREHENSIVE_REVIEW"
EXECUTION_DATE = "2026-08-27"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "dc160c8c344bb666376dc819908aff9a0a74e16ddefaed1eca3841c82cea23cc",
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1/adjudication.lock.json":
        "decae2dfcb7eff6a59b87ebce2fcbb3d303efdec6b4c09e883f6e055fa750ee2",
}

REQUIRED_ROLES = {
    "MOF-1": [
        "CLOSEST_DEFINITIONAL_PRECEDENT",
        "FORMAL_REPRESENTATION_OR_MEASUREMENT_METHOD",
        "NEIGHBORING_TERMINOLOGY",
        "RIVAL_OR_LIMITATION",
    ],
    "MOF-2": [
        "METRIC_OR_DEFINITIONAL_PRECEDENT",
        "MEASUREMENT_OR_ESTIMATION_METHOD",
        "SPATIAL_BASELINE_OR_RIVAL",
        "METRIC_LIMITATION_OR_COUNTEREXAMPLE",
    ],
    "MOF-3": [
        "FORMAL_OR_EMPIRICAL_PRECEDENT",
        "MEASUREMENT_METHOD_AND_MATCHED_BASELINE",
        "RIVAL_MECHANISM",
        "NULL_FAILURE_OR_REPLICATION_EVIDENCE",
    ],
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


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )


SOURCES = [
    {
        "source_id": "EXT-MOF1-MITRA-SUNDARAM-2018",
        "title": "Distributed Observers for LTI Systems",
        "authors": ["Aritra Mitra", "Shreyas Sundaram"],
        "year": 2018,
        "venue": "IEEE Transactions on Automatic Control 63(11)",
        "doi": "10.1109/TAC.2018.2798998",
        "landing_page_url": "https://arxiv.org/abs/1608.01429",
        "full_text_url": "https://arxiv.org/pdf/1608.01429",
        "full_text_sha256": "3ecc17c77ac9ea36a649faffb220919bc7440e899e3668a11a18c7dc3e354961",
        "full_text_format": "PDF",
        "nodes": ["MOF-1"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
        "reading_priority": "CORE",
    },
    {
        "source_id": "EXT-MOF1-ALEXANDRU-2017",
        "title": "Decentralized Observability with Limited Communication between Sensors",
        "authors": ["Andreea B. Alexandru", "Sérgio Pequito", "Ali Jadbabaie", "George J. Pappas"],
        "year": 2017,
        "venue": "arXiv extended version of IEEE CDC 2016 paper",
        "doi": "10.48550/arXiv.1609.02651",
        "landing_page_url": "https://arxiv.org/abs/1609.02651",
        "full_text_url": "https://arxiv.org/pdf/1609.02651",
        "full_text_sha256": "cfdabacd0fe1cee6f9364c3360a226ad70335ad0d28022397b1d0daaee60d112",
        "full_text_format": "PDF",
        "nodes": ["MOF-1"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
        "reading_priority": "CORE",
    },
    {
        "source_id": "EXT-MOF1-KOCAK-2016",
        "title": "Online Learning with Noisy Side Observations",
        "authors": ["Tomáš Kocák", "Gergely Neu", "Michal Valko"],
        "year": 2016,
        "venue": "Proceedings of the 19th International Conference on Artificial Intelligence and Statistics, PMLR 51",
        "doi": "",
        "landing_page_url": "https://proceedings.mlr.press/v51/kocak16.html",
        "full_text_url": "https://proceedings.mlr.press/v51/kocak16.pdf",
        "full_text_sha256": "0a6ae9361d27a5adab2ea6b50e551be9d0c4d5a0fe8107515b2cc2e39a74c1c1",
        "full_text_format": "PDF",
        "nodes": ["MOF-1"],
        "route_status": "RETAIN_FOR_SUPPLEMENTAL_READING_NOT_CORE_ROLE_SUPPORT",
        "reading_priority": "SUPPLEMENTAL",
    },
    {
        "source_id": "EXT-MOF1-DAS-2019",
        "title": "TarMAC: Targeted Multi-Agent Communication",
        "authors": ["Abhishek Das", "Théophile Gervet", "Joshua Romoff", "Dhruv Batra", "Devi Parikh", "Mike Rabbat", "Joelle Pineau"],
        "year": 2019,
        "venue": "Proceedings of the 36th International Conference on Machine Learning, PMLR 97",
        "doi": "10.48550/arXiv.1810.11187",
        "landing_page_url": "https://proceedings.mlr.press/v97/das19a.html",
        "full_text_url": "https://proceedings.mlr.press/v97/das19a/das19a.pdf",
        "full_text_sha256": "610d07ca9cee5049871a08298d3e68921c5b798452bbf9d7029f122123e2643a",
        "full_text_format": "PDF",
        "nodes": ["MOF-1"],
        "route_status": "RETAIN_FOR_SUPPLEMENTAL_READING_NOT_CORE_ROLE_SUPPORT",
        "reading_priority": "SUPPLEMENTAL",
    },
    {
        "source_id": "EXT-MOF2-WOOTTERS-1981",
        "title": "Statistical Distance and Hilbert Space",
        "authors": ["W. K. Wootters"],
        "year": 1981,
        "venue": "Physical Review D 23(2), 357-362",
        "doi": "10.1103/PhysRevD.23.357",
        "landing_page_url": "https://journals.aps.org/prd/abstract/10.1103/PhysRevD.23.357",
        "full_text_url": "https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevD.23.357/fulltext",
        "full_text_sha256": "3ca13d6d9d530374d3c0281d2e378ed35acf6d7f1018db3b1877c3983c1ad4d7",
        "full_text_format": "PDF",
        "nodes": ["MOF-2"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
        "reading_priority": "CORE",
    },
    {
        "source_id": "EXT-MOF23-KRENER-IDE-2009",
        "title": "Measures of Unobservability",
        "authors": ["Arthur J. Krener", "Kayo Ide"],
        "year": 2009,
        "venue": "48th IEEE Conference on Decision and Control",
        "doi": "10.1109/CDC.2009.5400067",
        "landing_page_url": "https://calhoun.nps.edu/entities/publication/512bd5c7-03c8-4a15-8257-40319160e95d",
        "full_text_url": "https://calhoun.nps.edu/server/api/core/bitstreams/fe670a91-21d7-4ff0-a25e-01be2e5d4164/content",
        "full_text_sha256": "9218057693b206b699fca7edaa56bc337cadb214697fe7ad538a99238264469d",
        "full_text_format": "PDF",
        "nodes": ["MOF-2", "MOF-3"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
        "reading_priority": "CORE",
    },
    {
        "source_id": "EXT-MOF2-KRIEGESKORTE-2008",
        "title": "Representational Similarity Analysis - Connecting the Branches of Systems Neuroscience",
        "authors": ["Nikolaus Kriegeskorte", "Marieke Mur", "Peter Bandettini"],
        "year": 2008,
        "venue": "Frontiers in Systems Neuroscience 2:4",
        "doi": "10.3389/neuro.06.004.2008",
        "landing_page_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC2605405/",
        "full_text_url": "https://murlab.org/wp-content/uploads/2020/01/Kriegeskorte-al_representational-similarity-analysis_FrSN2008.pdf",
        "full_text_sha256": "0bd4aed75d4649f9639a4ef52427eb51a74786c5dd3fe3467ebea5c800e9810b",
        "full_text_format": "PDF",
        "nodes": ["MOF-2"],
        "route_status": "RETAIN_FOR_SUPPLEMENTAL_READING_NOT_CORE_ROLE_SUPPORT",
        "reading_priority": "SUPPLEMENTAL",
    },
    {
        "source_id": "EXT-MOF2-LIU-2016",
        "title": "Sensor Selection for Estimation with Correlated Measurement Noise",
        "authors": ["Sijia Liu", "Sundeep Prabhakar Chepuri", "Makan Fardad", "Engin Maşazade", "Geert Leus", "Pramod K. Varshney"],
        "year": 2016,
        "venue": "IEEE Transactions on Signal Processing 64(13), 3509-3522",
        "doi": "10.1109/TSP.2016.2550005",
        "landing_page_url": "https://arxiv.org/abs/1508.03690",
        "full_text_url": "https://arxiv.org/pdf/1508.03690",
        "full_text_sha256": "14a9f7f49ad5f410b411ae84e54f6613aad48b8946c02e3f885a335d1b1ae138",
        "full_text_format": "PDF",
        "nodes": ["MOF-2"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
        "reading_priority": "CORE",
    },
    {
        "source_id": "EXT-MOF23-GREBE-2021",
        "title": "Observability-Aware Trajectory Optimization: Theory, Viability, and State of the Art",
        "authors": ["Christopher Grebe", "Emmett Wise", "Jonathan Kelly"],
        "year": 2021,
        "venue": "IEEE International Conference on Multisensor Fusion and Integration",
        "doi": "10.1109/MFI52462.2021.9591177",
        "landing_page_url": "https://arxiv.org/abs/2109.09007",
        "full_text_url": "https://arxiv.org/pdf/2109.09007",
        "full_text_sha256": "f94854c9c6e1f4954432341631afc64b3277010cc1068407eee23223befe1750",
        "full_text_format": "PDF",
        "nodes": ["MOF-2", "MOF-3"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
        "reading_priority": "CORE",
    },
    {
        "source_id": "EXT-MOF3-PREISS-2016",
        "title": "Observability-Aware Trajectory Optimization for Self-Calibration with Application to UAVs",
        "authors": ["James A. Preiss", "Karol Hausman", "Gaurav S. Sukhatme", "Stephan Weiss"],
        "year": 2016,
        "venue": "arXiv preprint; precursor to the later IJRR article",
        "doi": "10.48550/arXiv.1604.07905",
        "landing_page_url": "https://arxiv.org/abs/1604.07905",
        "full_text_url": "https://arxiv.org/pdf/1604.07905",
        "full_text_sha256": "c834c0f7720cae1699d44ecf1bd8a45e2f32bc75979bd86f9e6c66a587e9f940",
        "full_text_format": "PDF",
        "nodes": ["MOF-3"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
        "reading_priority": "CORE",
    },
    {
        "source_id": "EXT-MOF3-ARRICHIELLO-2013",
        "title": "An Observability Metric for Underwater Vehicle Localization Using Range Measurements",
        "authors": ["Filippo Arrichiello", "Gianluca Antonelli", "António Pedro Aguiar", "António M. Pascoal"],
        "year": 2013,
        "venue": "Sensors 13(12), 16191-16215",
        "doi": "10.3390/s131216191",
        "landing_page_url": "https://www.mdpi.com/1424-8220/13/12/16191",
        "full_text_url": "https://isr.tecnico.ulisboa.pt/wp-content/uploads/2015/05/3282_J2.pdf",
        "full_text_sha256": "922582d9d64075303a4eaca8d88c375e0939a47f45c03bd179550d76f35d5e39",
        "full_text_format": "PDF",
        "nodes": ["MOF-3"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
        "reading_priority": "CORE",
    },
    {
        "source_id": "EXT-MOF3-MEI-2024",
        "title": "Mobile Sensor Path Planning for Kalman Filter Spatiotemporal Estimation",
        "authors": ["Jiazhong Mei", "Steven L. Brunton", "J. Nathan Kutz"],
        "year": 2024,
        "venue": "Sensors 24(12), 3727",
        "doi": "10.3390/s24123727",
        "landing_page_url": "https://arxiv.org/abs/2212.08280",
        "full_text_url": "https://arxiv.org/pdf/2212.08280",
        "full_text_sha256": "33a5080a33c97a229e81bdad4feb9738891b3cbc2a7fabe7ba2d4ebe1bf317de",
        "full_text_format": "PDF",
        "nodes": ["MOF-3"],
        "route_status": "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT",
        "reading_priority": "CORE",
    },
]


APPRAISALS = [
    {
        "appraisal_id": "APP-MOF1-MITRA-2018",
        "source_id": "EXT-MOF1-MITRA-SUNDARAM-2018",
        "node_id": "MOF-1",
        "fit_class": "DIRECTED_SENSOR_NETWORK_AND_LOCAL_DETECTABILITY_PRECEDENT",
        "locators": ["PDF p.2, Section 2.1", "PDF pp.7-8, remarks and multi-sensor observable decomposition"],
        "claim_fit": "Separates directed information transfer from each sensor's local measurement structure and detectable subspace; reconstruction depends on both, not on connectivity alone.",
        "limitation": "An LTI sensor-network observer, not a general MOF; it does not type schema compatibility, incentives, authority, intervention capacity, or observer-frame uncertainty.",
    },
    {
        "appraisal_id": "APP-MOF1-ALEXANDRU-2017",
        "source_id": "EXT-MOF1-ALEXANDRU-2017",
        "node_id": "MOF-1",
        "fit_class": "ASYMMETRIC_COMMUNICATION_AND_RETRIEVABILITY_PRECEDENT",
        "locators": ["PDF p.1, Abstract and Introduction", "PDF p.3, problem formulation", "PDF pp.8-9, conditions and link augmentation"],
        "claim_fit": "Models a directed, non-reciprocal sensor communication graph and asks whether each sensor can retrieve the augmented system state; additional links and communication costs are explicit.",
        "limitation": "Structural observability for a declared linear augmented system; communication cost is not epistemic distance, and the paper does not define the broader MOF object.",
    },
    {
        "appraisal_id": "APP-MOF1-KOCAK-2016",
        "source_id": "EXT-MOF1-KOCAK-2016",
        "node_id": "MOF-1",
        "fit_class": "WEIGHTED_DIRECTED_FEEDBACK_QUALITY_NEIGHBOR",
        "locators": ["PDF p.1, Abstract and Introduction", "PDF pp.2-3, noisy side-observation model"],
        "claim_fit": "Represents partial-observation structure as a weighted directed graph whose edge weights encode feedback quality, demonstrating a relation richer than binary connectivity.",
        "limitation": "Online-learning action feedback, not observer-to-world or observer-to-observer reconstruction; the weight has a specific noise meaning and cannot be imported as a universal MOF affinity.",
    },
    {
        "appraisal_id": "APP-MOF1-DAS-2019",
        "source_id": "EXT-MOF1-DAS-2019",
        "node_id": "MOF-1",
        "fit_class": "TARGETED_CONTENT_AND_RECIPIENT_COMMUNICATION_NEIGHBOR",
        "locators": ["PDF p.1, Abstract and Introduction", "PDF pp.2-3, TarMAC architecture"],
        "claim_fit": "Distinguishes message content and intended recipient in partially observable multi-agent tasks, providing a neighboring typed communication relation.",
        "limitation": "Learned communication policy is not observability; successful message routing does not establish state recoverability, mutual observation, authority, or intervention capacity.",
    },
    {
        "appraisal_id": "APP-MOF2-WOOTTERS-1981",
        "source_id": "EXT-MOF2-WOOTTERS-1981",
        "node_id": "MOF-2",
        "fit_class": "STATISTICAL_DISTINGUISHABILITY_DISTANCE_PRECEDENT",
        "locators": ["PDF p.1, Abstract and Introduction", "PDF pp.2-4, statistical-distance construction"],
        "claim_fit": "Defines distance through the statistical fluctuations of measurements used to distinguish preparations, rather than through prior physical proximity.",
        "limitation": "Quantum preparation and measurement setting with a specific optimized construction; it does not define observer-frame MOF distance or validate any internal MOF formula.",
    },
    {
        "appraisal_id": "APP-MOF2-KRENER-2009",
        "source_id": "EXT-MOF23-KRENER-IDE-2009",
        "node_id": "MOF-2",
        "fit_class": "LOCAL_INFERABILITY_AND_CONDITIONING_MEASURE_PRECEDENT",
        "locators": ["PDF pp.2-3, local singular values and measures", "PDF p.3, coordinate and noise scaling requirements"],
        "claim_fit": "Defines a local unobservability index and estimation condition number from the observation map's singular values, making inferability local to a model, state, horizon, coordinates, and outputs.",
        "limitation": "The numerical values require declared state/output scaling and noise treatment; these measures are not equivalent to the internal schematic or negative-log MOF distances.",
    },
    {
        "appraisal_id": "APP-MOF2-KRIEGESKORTE-2008",
        "source_id": "EXT-MOF2-KRIEGESKORTE-2008",
        "node_id": "MOF-2",
        "fit_class": "REPRESENTATIONAL_DISSIMILARITY_SPATIAL_RIVAL",
        "locators": ["PDF p.1, Abstract", "PDF pp.2-4, representational dissimilarity matrices"],
        "claim_fit": "Builds distances between condition-evoked response patterns and explicitly abstracts their signatures from the physical spatial layout and measurement basis.",
        "limitation": "Symmetric RDM construction for a declared condition set; it is not an observability relation and does not justify asymmetric or task-universal MOF distance.",
    },
    {
        "appraisal_id": "APP-MOF2-LIU-2016",
        "source_id": "EXT-MOF2-LIU-2016",
        "node_id": "MOF-2",
        "fit_class": "FISHER_INFORMATION_ESTIMATION_METHOD",
        "locators": ["PDF p.1, Abstract and Introduction", "PDF pp.2-4, Bayesian Fisher information model", "PDF pp.9-12, numerical evaluations"],
        "claim_fit": "Ties sensor selection to a declared estimation task by minimizing trace inverse Bayesian Fisher information under energy and correlated-noise constraints.",
        "limitation": "Parameter-estimation objective under a specified statistical model; Fisher information is not a universal epistemic distance and remains sensitive to model/noise assumptions.",
    },
    {
        "appraisal_id": "APP-MOF2-GREBE-2021",
        "source_id": "EXT-MOF23-GREBE-2021",
        "node_id": "MOF-2",
        "fit_class": "OBSERVABILITY_METRIC_LIMITATION_AND_RIVAL_COMPARISON",
        "locators": ["PDF p.2, Fisher-information and observability-metric comparison", "PDF pp.5-8, method assumptions and experiment"],
        "claim_fit": "Compares distinct deterministic and stochastic observability criteria and shows that measurement quality, process uncertainty, dynamics, parameterization, and trajectory cost affect interpretation.",
        "limitation": "A self-calibration comparison, not a proof that different observability-distance constructions are equivalent or metric in the mathematical sense.",
    },
    {
        "appraisal_id": "APP-MOF3-KRENER-2009",
        "source_id": "EXT-MOF23-KRENER-IDE-2009",
        "node_id": "MOF-3",
        "fit_class": "FORMAL_POOR_CONDITIONING_TO_ESTIMATION_SENSITIVITY_PRECEDENT",
        "locators": ["PDF pp.2-3, local unobservability index and estimation condition number", "PDF pp.5-6, vortex sensor-location example"],
        "claim_fit": "Relates small singular values and large local condition numbers of a declared observation map to sensitivity of state inversion under observation noise.",
        "limitation": "Operationalizes poor conditioning only; it does not operationalize MOF field steepness, inconsistency, intelligibility, or general navigation difficulty.",
    },
    {
        "appraisal_id": "APP-MOF3-PREISS-2016",
        "source_id": "EXT-MOF3-PREISS-2016",
        "node_id": "MOF-3",
        "fit_class": "SIMULATED_OBSERVABILITY_AWARE_TRAJECTORY_PRECEDENT",
        "locators": ["PDF pp.4-5, observability objective and covariance baseline", "PDF pp.7-8, 50-run simulated comparison"],
        "claim_fit": "Optimizes a declared observability cost and compares calibration and position RMSE against covariance-trace, random, and heuristic trajectories in simulation.",
        "limitation": "Simulated quadrotor calibration task with a specific metric; better RMSE does not establish a general local-field steepness or intelligibility relation.",
    },
    {
        "appraisal_id": "APP-MOF3-GREBE-2021",
        "source_id": "EXT-MOF23-GREBE-2021",
        "node_id": "MOF-3",
        "fit_class": "MATCHED_BASELINE_AND_MEASUREMENT_QUALITY_APPRAISAL",
        "locators": ["PDF pp.6-7, six-trial random/MMA/observability comparison", "PDF pp.7-8, measurement-quality sensitivity and limits"],
        "claim_fit": "Under controlled simulation, compares two observability-aware methods with random and minimum-acceleration baselines and varies exteroceptive measurement quality.",
        "limitation": "Six simulation trials for one calibration task; authors caution against overarching conclusions, and trajectory cost and perception quality are rival explanations that must remain explicit.",
    },
    {
        "appraisal_id": "APP-MOF3-ARRICHIELLO-2013",
        "source_id": "EXT-MOF3-ARRICHIELLO-2013",
        "node_id": "MOF-3",
        "fit_class": "RANGE_ONLY_LOCALIZATION_EMPIRICAL_PRECEDENT",
        "locators": ["PDF pp.10-11, condition-number metric", "PDF pp.17-22, ASV missions and EKF read-back"],
        "claim_fit": "In range-only localization, different commanded paths produce different observability indices, EKF errors, and covariance behavior in simulation and real surface-vehicle experiments.",
        "limitation": "ASV proxy, range-only geometry, post-processed EKF, known transponder position, and task-specific index; the result is not a test of generic MOF steepness or observer intelligibility.",
    },
    {
        "appraisal_id": "APP-MOF3-MEI-2024",
        "source_id": "EXT-MOF3-MEI-2024",
        "node_id": "MOF-3",
        "fit_class": "CONDITION_NUMBER_PATH_PLANNING_AND_ESTIMATION_PRECEDENT",
        "locators": ["PDF p.7, condition-number objective and timescale caveat", "PDF pp.10-15, synthetic and sea-surface-temperature experiments", "PDF p.16, model and hyperparameter limitations"],
        "claim_fit": "Plans mobile-sensor paths by minimizing observability-matrix condition number and reports faster convergence and lower limiting Kalman error across declared datasets and baselines.",
        "limitation": "Authors call the timescale relation heuristic and report dependence on model accuracy and hyperparameters; this is estimation performance, not a general navigation or intelligibility law.",
    },
]

for appraisal in APPRAISALS:
    source_priority = next(
        source["reading_priority"] for source in SOURCES if source["source_id"] == appraisal["source_id"]
    )
    appraisal.update(
        {
            "full_text_status": "FULL_TEXT_APPRAISED",
            "decision": (
                "RETAIN_FOR_SUPPLEMENTAL_READING_NOT_CORE_ROLE_SUPPORT"
                if source_priority == "SUPPLEMENTAL"
                else "ROUTE_TO_FUTURE_TYPED_EDGE_PROPOSAL_NOT_SUPPORT"
            ),
            "typed_edge_created": False,
            "warrant_status": "NO_WARRANT",
        }
    )


EXCERPTS = [
    ("EXT-MOF1-MITRA-SUNDARAM-2018", "PDF p.7", "a node needs to run consensus for estimating only the portion of the state vector that is not locally detectable"),
    ("EXT-MOF1-ALEXANDRU-2017", "PDF p.3", "we do not require the communication to be reciprocal between sensors"),
    ("EXT-MOF1-KOCAK-2016", "PDF p.1", "We represent this structure by a weighted directed graph"),
    ("EXT-MOF1-DAS-2019", "PDF p.1", "agents learn both what messages to send and whom to address them to"),
    ("EXT-MOF2-WOOTTERS-1981", "PDF p.1", "Statistical distance is determined entirely by the size of statistical fluctuations occurring in measurements designed to distinguish one state from another"),
    ("EXT-MOF23-KRENER-IDE-2009", "PDF p.3", "the state coordinates x should be properly scaled otherwise the relative size of the eigenvalues may mean very little"),
    ("EXT-MOF2-KRIEGESKORTE-2008", "PDF p.4", "these signatures abstract from the spatial layout of the representations"),
    ("EXT-MOF2-LIU-2016", "PDF p.1", "the estimation error, given by the trace of the inverse of the Bayesian Fisher information matrix"),
    ("EXT-MOF23-GREBE-2021", "PDF p.8", "make it difficult to draw overarching conclusions for all trajectory optimization problems"),
    ("EXT-MOF3-PREISS-2016", "PDF p.1", "what control inputs would improve the convergence of their estimates"),
    ("EXT-MOF3-ARRICHIELLO-2013", "PDF p.21", "when the observability index is high, the estimation error decreases quickly"),
    ("EXT-MOF3-MEI-2024", "PDF p.7", "Although not a definite guide, the following provides useful heuristics for estimation performance based on these timescales"),
]


SEARCHES = [
    ("MOF-1", "CLOSEST_DEFINITIONAL_PRECEDENT", "distributed observers directed graph local measurements detectable subspace connectivity", ["EXT-MOF1-MITRA-SUNDARAM-2018"]),
    ("MOF-1", "FORMAL_REPRESENTATION_OR_MEASUREMENT_METHOD", "decentralized observability limited communication sensors nonreciprocal directed graph", ["EXT-MOF1-ALEXANDRU-2017", "EXT-MOF1-MITRA-SUNDARAM-2018"]),
    ("MOF-1", "NEIGHBORING_TERMINOLOGY", "weighted directed partial observation graph feedback quality targeted multi-agent communication", ["EXT-MOF1-KOCAK-2016", "EXT-MOF1-DAS-2019"]),
    ("MOF-1", "RIVAL_OR_LIMITATION", "communication connectivity collective observability local measurement structure limitations", ["EXT-MOF1-MITRA-SUNDARAM-2018", "EXT-MOF1-ALEXANDRU-2017", "EXT-MOF1-DAS-2019"]),
    ("MOF-2", "METRIC_OR_DEFINITIONAL_PRECEDENT", "statistical distance measurement distinguishability observability unobservability index", ["EXT-MOF2-WOOTTERS-1981", "EXT-MOF23-KRENER-IDE-2009"]),
    ("MOF-2", "MEASUREMENT_OR_ESTIMATION_METHOD", "Fisher information sensor selection estimation error observability condition number", ["EXT-MOF23-KRENER-IDE-2009", "EXT-MOF2-LIU-2016"]),
    ("MOF-2", "SPATIAL_BASELINE_OR_RIVAL", "representational dissimilarity abstract spatial layout measurement basis", ["EXT-MOF2-KRIEGESKORTE-2008", "EXT-MOF2-WOOTTERS-1981"]),
    ("MOF-2", "METRIC_LIMITATION_OR_COUNTEREXAMPLE", "observability metric coordinate scaling measurement noise trajectory parameterization limitations", ["EXT-MOF23-KRENER-IDE-2009", "EXT-MOF23-GREBE-2021"]),
    ("MOF-3", "FORMAL_OR_EMPIRICAL_PRECEDENT", "local observability condition number estimation sensitivity localization error", ["EXT-MOF23-KRENER-IDE-2009", "EXT-MOF3-ARRICHIELLO-2013"]),
    ("MOF-3", "MEASUREMENT_METHOD_AND_MATCHED_BASELINE", "observability-aware trajectory optimization random baseline calibration RMSE mobile sensor path", ["EXT-MOF3-PREISS-2016", "EXT-MOF23-GREBE-2021", "EXT-MOF3-MEI-2024"]),
    ("MOF-3", "RIVAL_MECHANISM", "observability trajectory performance measurement quality model error energy timescale rival", ["EXT-MOF23-GREBE-2021", "EXT-MOF3-MEI-2024", "EXT-MOF3-ARRICHIELLO-2013"]),
    ("MOF-3", "NULL_FAILURE_OR_REPLICATION_EVIDENCE", "observability-aware trajectory random minimum acceleration baseline replication limitation", ["EXT-MOF23-GREBE-2021", "EXT-MOF3-ARRICHIELLO-2013"]),
]


ROLE_COVERAGE = [
    {
        "node_id": node,
        "role": role,
        "source_ids": source_ids,
        "coverage": (
            "PARTIAL_CANDIDATE_COVERAGE_NO_INDEPENDENT_REPLICATION_NOT_WARRANTED"
            if role == "NULL_FAILURE_OR_REPLICATION_EVIDENCE"
            else "CANDIDATE_COVERAGE_NOT_WARRANTED"
        ),
    }
    for node, role, _, source_ids in SEARCHES
]


CONCLUSIONS = [
    {
        "node_id": "MOF-1",
        "appraisal_conclusion": "External sources provide narrower precedents for directed and non-reciprocal sensor graphs, local measurement structure, feedback quality, and targeted messages. No appraised source defines the complete typed MOF-formation relation or covers its authority, incentives, schema, intervention, and uncertainty dimensions together.",
        "claim_stage_after_appraisal": "E0_DEFINITION_RETAINED",
        "direct_external_support_found": False,
        "next_edge_posture": "PROPOSE_SEPARATE_PARTIAL_PRECEDENT_AND_LIMITATION_EDGES_ONLY",
    },
    {
        "node_id": "MOF-2",
        "appraisal_conclusion": "There are strong precedents for distinguishability-, inferability-, representation-, and Fisher-information-based constructions whose meaning depends on the measurement channel, task, model, scaling, and noise. No source proves that the three internal MOF distance constructions are equivalent or universal.",
        "claim_stage_after_appraisal": "E0_DEFINITION_AND_HYPOTHESIS_RETAINED",
        "direct_external_support_found": False,
        "next_edge_posture": "PROPOSE_TYPED_PRECEDENT_METHOD_AND_LIMITATION_EDGES_WITHOUT_FORMULA_EQUIVALENCE",
    },
    {
        "node_id": "MOF-3",
        "appraisal_conclusion": "Task-specific control and robotics studies connect poor conditioning of declared observability operators to estimation sensitivity and show bounded calibration or localization improvements under observability-aware trajectories. None tests generic MOF field steepness or inconsistency against observer-relative intelligibility or navigation difficulty.",
        "claim_stage_after_appraisal": "GENERAL_CLAIM_E0_AND_INTERNAL_E2_PROXY_LINK_UNRESOLVED",
        "direct_external_support_found": False,
        "next_edge_posture": "PROPOSE_ONLY_CONDITIONING_AND_TASK_SPECIFIC_PROXY_EDGES; PRESERVE GENERAL_CLAIM_WITHHOLDING",
    },
]


OPERATIONALIZATION = [
    {"node_id": "MOF-1", "construct": "directionality_and_asymmetry", "external_readback": "Directed and non-reciprocal edges are formalized in sensor and communication networks.", "status": "PARTIAL_PRECEDENT"},
    {"node_id": "MOF-1", "construct": "recoverability_beyond_connectivity", "external_readback": "Local measurement matrices and detectable subspaces jointly constrain reconstruction; connectivity alone is insufficient.", "status": "PARTIAL_PRECEDENT"},
    {"node_id": "MOF-1", "construct": "schema_authority_incentives_intervention", "external_readback": "No appraised source jointly operationalizes these MOF dimensions.", "status": "OPEN"},
    {"node_id": "MOF-2", "construct": "measurement_conditioned_distinguishability", "external_readback": "Statistical distance and local observation-map singular values provide declared constructions.", "status": "PARTIAL_PRECEDENT"},
    {"node_id": "MOF-2", "construct": "nonspatial_representation_distance", "external_readback": "RSA compares relation structure while abstracting from physical spatial layout.", "status": "PARTIAL_PRECEDENT"},
    {"node_id": "MOF-2", "construct": "internal_formula_equivalence", "external_readback": "No appraised source establishes equivalence among the schematic, inferability-derived, and negative-log MOF constructions.", "status": "OPEN_BLOCKING_FOR_COMPARISON"},
    {"node_id": "MOF-3", "construct": "poor_conditioning", "external_readback": "Can be defined for a declared observation map, Gramian, Fisher matrix, or observability matrix using singular values or condition number.", "status": "OPERATIONALIZABLE_BY_TYPED_OPERATOR"},
    {"node_id": "MOF-3", "construct": "task_outcome", "external_readback": "Calibration RMSE, localization error, covariance behavior, limiting estimation error, and convergence rate are task-specific outcomes found in the literature.", "status": "OPERATIONALIZABLE_BY_TASK"},
    {"node_id": "MOF-3", "construct": "field_steepness_or_inconsistency", "external_readback": "No appraised source defines generic MOF steepness or equates inconsistency with curvature or conditioning.", "status": "OPEN_BLOCKING"},
    {"node_id": "MOF-3", "construct": "observer_relative_intelligibility", "external_readback": "No appraised source supplies a matched operational measure.", "status": "OPEN_BLOCKING"},
    {"node_id": "MOF-3", "construct": "rival_mechanisms", "external_readback": "Measurement quality, process uncertainty, model accuracy, trajectory energy, sampling rate, speed, geometry, and estimator choice remain explicit rivals or moderators.", "status": "REQUIRED_IN_FUTURE_TEST"},
]


def inherited_appraisals() -> list[dict[str, Any]]:
    rows = read_jsonl(INTAKE / "external-source-intake.jsonl")
    appraised: list[dict[str, Any]] = []
    for row in rows:
        source = row["parent_source"]
        intake_id = row["intake_id"]
        title = source.get("title", "")
        identity_status = "INHERITED_IDENTITY_RETAINED_FROM_VERIFIED_METADATA"
        actual_title = title
        resolution = ""
        if intake_id == "INTAKE-EXTEDGE-01038":
            identity_status = "INHERITED_TITLE_IDENTIFIER_MISMATCH"
            actual_title = "Not All Language Model Features Are One-Dimensionally Linear"
            resolution = "The intended Manifold Steering paper is arXiv:2605.05115, not the inherited arXiv:2405.14860 identifier."
        elif intake_id == "INTAKE-EXTEDGE-01041":
            identity_status = "UNRESOLVED_INTAKE_IDENTITY_RESOLVED"
            actual_title = "Improving Factuality and Reasoning in Language Models through Multiagent Debate"
            resolution = "Resolved to arXiv:2305.14325 and DOI 10.48550/arXiv.2305.14325."

        paper_level = row["parent_edge"].get("relationship_path") == "paper-level inherited bibliography"
        decision = "EXCLUDE_CLEAR_DOMAIN_OR_KEYWORD_MISMATCH"
        fit = "No exact fit to the node's frozen claim boundary."
        if paper_level:
            decision = "EXCLUDE_DOMAIN_ADJACENT_NO_EXACT_NODE_FIT"
            fit = "Potentially adjacent to internal world-model, representation, collaboration, or epistemic discussion, but not to the exact MOF claim."
        if intake_id == "INTAKE-EXTEDGE-01038":
            decision = "EXCLUDE_FAIL_CLOSED_IDENTITY_MISMATCH"
            fit = "The inherited title and identifier denote different papers; neither may be treated as this edge without a new typed appraisal."
        if intake_id == "INTAKE-EXTEDGE-01041":
            decision = "EXCLUDE_RESOLVED_IDENTITY_BUT_NO_EXACT_NODE_FIT"
            fit = "Multiagent debate performance does not define observer relations, recoverability, or the MOF object."

        appraised.append(
            {
                "intake_id": intake_id,
                "node_id": row["node_id"],
                "external_source_id": source.get("external_source_id", ""),
                "inherited_title": title,
                "identity_status": identity_status,
                "actual_title": actual_title,
                "identity_resolution_note": resolution,
                "appraisal_basis": "METADATA_TITLE_AND_AVAILABLE_ABSTRACT_OR_LANDING_PAGE",
                "full_text_status": "FULL_TEXT_NOT_REQUIRED_AFTER_FAIL_CLOSED_IDENTITY_OR_CLAIM_FIT_EXCLUSION",
                "exact_claim_fit": fit,
                "decision": decision,
                "typed_edge_created": False,
                "warrant_status": "NO_WARRANT",
            }
        )
    return appraised


def main() -> None:
    PACKAGE.mkdir(parents=True, exist_ok=True)

    boundaries = read_jsonl(ADJUDICATION / "claim-boundaries.jsonl")
    inherited = inherited_appraisals()
    searches = [
        {
            "search_id": f"SEARCH-{node}-{index + 1:02d}",
            "node_id": node,
            "role": role,
            "query": query,
            "surfaces": ["primary publisher or repository metadata", "authoritative open full text"],
            "result_source_ids": source_ids,
            "execution_date": EXECUTION_DATE,
            "scope": SEARCH_SCOPE,
        }
        for index, (node, role, query, source_ids) in enumerate(SEARCHES)
    ]
    excerpts = [
        {
            "excerpt_id": f"EXCERPT-{index + 1:02d}",
            "source_id": source_id,
            "locator": locator,
            "short_verbatim_anchor": quote,
            "purpose": "Locator check only; appraisal relies on the complete source and recorded limitation.",
        }
        for index, (source_id, locator, quote) in enumerate(EXCERPTS)
    ]
    reading_list = [
        {
            "node_id": appraisal["node_id"],
            "source_id": appraisal["source_id"],
            "priority": next(source["reading_priority"] for source in SOURCES if source["source_id"] == appraisal["source_id"]),
            "fit_class": appraisal["fit_class"],
            "route": appraisal["decision"],
            "warrant_status": "NO_WARRANT",
        }
        for appraisal in APPRAISALS
    ]
    unresolved = [
        {
            "issue_id": "IDENTITY-MOF-ARXIV-2405-14860",
            "node_id": "MOF-1",
            "state": "IDENTIFIER_TITLE_MISMATCH_EXCLUDED",
            "finding": "arXiv:2405.14860 is Not All Language Model Features Are One-Dimensionally Linear; Manifold Steering is arXiv:2605.05115.",
        },
        {
            "issue_id": "GAP-MOF-1-COMPOSITE-TYPING",
            "node_id": "MOF-1",
            "state": "OPEN",
            "finding": "No full-text source jointly instantiates all declared MOF-formation dimensions.",
        },
        {
            "issue_id": "GAP-MOF-2-CONSTRUCTION-EQUIVALENCE",
            "node_id": "MOF-2",
            "state": "OPEN",
            "finding": "No full-text source proves equivalence among the three internal distance constructions.",
        },
        {
            "issue_id": "GAP-MOF-3-OPERATIONALIZATION",
            "node_id": "MOF-3",
            "state": "OPEN_BLOCKING",
            "finding": "The outside literature operationalizes poor conditioning and task outcomes, not generic field steepness, inconsistency, or intelligibility.",
        },
        {
            "issue_id": "GAP-MOF-3-E2-PROXY-LINK",
            "node_id": "MOF-3",
            "state": "OPEN_BLOCKING",
            "finding": "No located external source repairs the missing internal passage that would identify the claimed E2 proxy result.",
        },
        {
            "issue_id": "GAP-MOF-3-INDEPENDENT-REPLICATION",
            "node_id": "MOF-3",
            "state": "OPEN",
            "finding": "The retained studies are task-specific and do not independently replicate one shared MOF-3 operator-outcome relation.",
        },
    ]

    counts = {
        "selected_nodes": 3,
        "search_executions": len(searches),
        "required_roles": sum(len(roles) for roles in REQUIRED_ROLES.values()),
        "roles_with_candidate_coverage": len(ROLE_COVERAGE),
        "inherited_candidates_appraised": len(inherited),
        "inherited_identity_mismatches": sum(row["identity_status"] == "INHERITED_TITLE_IDENTIFIER_MISMATCH" for row in inherited),
        "inherited_identity_resolutions": sum(row["identity_status"] == "UNRESOLVED_INTAKE_IDENTITY_RESOLVED" for row in inherited),
        "discovered_sources_appraised_from_full_text": len(SOURCES),
        "unique_full_text_documents_appraised": len(SOURCES),
        "node_source_appraisals": len(APPRAISALS),
        "core_sources_routed_to_edge_proposal": sum(source["reading_priority"] == "CORE" for source in SOURCES),
        "supplemental_discovered_sources": sum(source["reading_priority"] == "SUPPLEMENTAL" for source in SOURCES),
        "direct_node_support_findings": 0,
        "blocking_gaps_preserved": 2,
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrants": 0,
        "brittleness_recalculations": 0,
        "fault_status_changes": 0,
    }

    contract = {
        "package_id": "critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1",
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "selected_node_ids": ["MOF-1", "MOF-2", "MOF-3"],
        "parent_hashes": PARENT_HASHES,
        "search_scope": SEARCH_SCOPE,
        "required_roles": REQUIRED_ROLES,
        "stop_condition_readback": "Role coverage completed; no systematic-saturation or comprehensive-review claim is made.",
        "authority": AUTHORITY,
        "prohibitions": [
            "Do not treat a retained or routed source as support before a typed edge is separately proposed, reviewed, and warranted.",
            "Do not collapse MOF-world and MOF-formation.",
            "Do not infer one universal observability distance or equivalence among the internal distance constructions.",
            "Do not equate field inconsistency with curvature or conditioning.",
            "Do not treat calibration or localization studies as direct tests of observer-relative intelligibility.",
            "Do not promote the general MOF-3 claim or the unresolved E2 proxy link.",
            "Do not recalculate brittleness, change faults, edit the monograph, commit, or push in this gate.",
        ],
    }
    state = {
        "package_id": contract["package_id"],
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": counts,
        "authority": AUTHORITY,
        "scientific_status": "PARTIAL_EXTERNAL_PRECEDENTS_FOUND_NO_DIRECT_MOF_NODE_SUPPORT",
        "mof3_status": "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED",
    }

    report = """# MOF-1 / MOF-2 / MOF-3 External Appraisal Report

## Bottom line

The search found a credible outside foundation for parts of the MOF family, but not a published equivalent of the full construct.

- **MOF-1:** Directed sensor networks, asymmetric communication, local measurement structure, feedback quality, and targeted messages are established neighboring ideas. No retained source combines all of the typed MOF-formation dimensions.
- **MOF-2:** Statistical distinguishability, local unobservability indices, representational dissimilarity, and Fisher information show that useful distance can be measurement-, model-, and task-conditioned rather than merely physical. They do not make the three internal MOF distance formulas equivalent.
- **MOF-3:** The strongest literature links poor conditioning of a declared observability operator to estimation sensitivity and reports bounded calibration or localization improvements. None directly tests generic field steepness or inconsistency against observer-relative intelligibility or navigation difficulty.

## Important negative result

The outside literature does not repair the missing internal E2 lineage for MOF-3. The Perceptual Shadows experiments also remain outside this relationship: they test projected-signal detectability under restricted observation, not the proposed steepness-to-difficulty claim and not superiority over complete telemetry.

## Search limits

This was a bounded, targeted seed search across twelve preregistered source roles. It was not a systematic or comprehensive review. Twelve unique primary full texts were appraised, fourteen node-source fits were recorded, and all twenty-seven inherited candidates were dispositioned. The inherited list was mostly keyword noise; one arXiv title/identifier mismatch was excluded and one unresolved citation was identified.

## Next gate

The next bounded slice may propose exact typed source relationships. Each proposed edge must remain independently rejectable and must preserve the node-specific limitations recorded here. No source is support and no warrant exists at this gate.
"""
    readme = """# MOF-1 / MOF-2 / MOF-3 external appraisal v0.1

This package executes the bounded external literature search and full-text appraisal authorized after internal passage adjudication.

It contains:

- all twenty-seven inherited candidate dispositions;
- twelve primary full-text source records with retrieval hashes;
- fourteen node-source appraisals with exact locators and limitations;
- coverage for all twelve preregistered roles;
- a reading list, short locator anchors, construct-level operationalization read-back, and unresolved gaps.

The package creates no source edge, warrant, score, fault change, monograph edit, commit, or push. A routed source is a candidate for a later typed-edge proposal, not support.

See `appraisal-report.md` for the plain-language result and `node-appraisal-conclusions.jsonl` for the three node-level dispositions.
"""

    files: dict[str, Any] = {
        "README.md": readme,
        "appraisal-contract.json": contract,
        "appraisal-report.md": report,
        "appraisal-state.json": state,
        "claim-boundaries-readback.jsonl": boundaries,
        "construct-operationalization-readback.jsonl": OPERATIONALIZATION,
        "discovered-source-registry.jsonl": SOURCES,
        "full-text-source-appraisals.jsonl": APPRAISALS,
        "inherited-candidate-appraisals.jsonl": inherited,
        "node-appraisal-conclusions.jsonl": CONCLUSIONS,
        "reading-list.jsonl": reading_list,
        "role-coverage.jsonl": ROLE_COVERAGE,
        "search-execution.jsonl": searches,
        "source-excerpts.jsonl": excerpts,
        "unresolved-access-and-identity.jsonl": unresolved,
    }
    for name, value in files.items():
        path = PACKAGE / name
        if name.endswith(".json"):
            write_json(path, value)
        elif name.endswith(".jsonl"):
            write_jsonl(path, value)
        else:
            path.write_text(value, encoding="utf-8")

    manifest = {
        "artifact": "critical-band-external-appraisal-mof-1-mof-2-mof-3-manifest-v0.1",
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "counts": counts,
        "authority": AUTHORITY,
        "files": {name: sha256(PACKAGE / name) for name in sorted(files)},
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "artifact": "critical-band-external-appraisal-mof-1-mof-2-mof-3-lock-v0.1",
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "locked": True,
        "parent_hashes": PARENT_HASHES,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "authority": AUTHORITY,
    }
    write_json(PACKAGE / "appraisal.lock.json", lock)

    print(json.dumps({"package": str(PACKAGE), "status": STATUS, "counts": counts, "next_gate": NEXT_GATE}, indent=2))


if __name__ == "__main__":
    main()

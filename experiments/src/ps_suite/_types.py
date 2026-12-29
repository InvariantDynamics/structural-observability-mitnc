from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import numpy as np


@dataclass
class GraphConfig:
    n_services: int = 250
    n_domains: int = 8

    topology: str = "sbm_hubs"  # sbm_hubs | scale_free | small_world | erdos_renyi

    intra_p: float = 0.12
    inter_p: float = 0.02
    cross_domain_extra_p: float = 0.01

    hub_frac: float = 0.03
    hub_out_p: float = 0.35
    hub_in_p: float = 0.15

    sf_m: int = 3

    sw_k: int = 8
    sw_beta: float = 0.15

    er_p: float = 0.04

    weight_mu: float = 1.0
    weight_sigma: float = 0.35


@dataclass
class TelemetryConfig:
    T: int = 120
    t0: int = 40
    t1: int = 80
    n_metrics: int = 5
    base_sigma: float = 0.6
    ar: float = 0.65
    incident_amp: float = 3.5
    lag_mean: float = 2.0
    atten: float = 0.55
    missing_rate: float = 0.05
    confounder_rate: float = 0.02
    confounder_amp: float = 2.0


@dataclass
class IncidentConfig:
    mode: str = "single_nonhub"  # single_nonhub | single_hub | two_roots | external_root | shifting
    root_seed: int = 0


@dataclass
class AffinityConfig:
    alpha: float = 0.6
    tele_k: int = 20
    topo_k: int = 20
    sigma_sp: float = 3.0
    topology_mode: str = "undirected"  # undirected | forward | reverse
    symmetrize: bool = True


@dataclass
class OperatorConfig:
    diffusion_t: int = 4
    leadlag_max_lag: int = 6
    leadlag_corr_thr: float = 0.25


@dataclass
class EmbeddingConfig:
    method: str = "diffusion"  # none | pca | laplacian | diffusion
    n_components: int = 2
    diffusion_t: int = 4
    n_eigs: int = 12


@dataclass
class ExperimentConfig:
    graph: GraphConfig = field(default_factory=GraphConfig)
    tele: TelemetryConfig = field(default_factory=TelemetryConfig)
    incident: IncidentConfig = field(default_factory=IncidentConfig)
    affinity: AffinityConfig = field(default_factory=AffinityConfig)
    operator: OperatorConfig = field(default_factory=OperatorConfig)
    embedding: EmbeddingConfig = field(default_factory=EmbeddingConfig)

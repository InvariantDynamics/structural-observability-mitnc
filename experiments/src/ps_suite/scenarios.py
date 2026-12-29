"""Bounded scenario grids for the structural-observability v4.4 suite."""

from __future__ import annotations

from dataclasses import replace
from typing import Iterable, List

from ._types import (
    AffinityConfig,
    EmbeddingConfig,
    ExperimentConfig,
    GraphConfig,
    IncidentConfig,
    OperatorConfig,
    TelemetryConfig,
)


def base_structural_observability_config() -> ExperimentConfig:
    """Return the default repeatable structural-observability pilot config."""

    return ExperimentConfig(
        graph=GraphConfig(
            n_services=80,
            n_domains=6,
            topology="sbm_hubs",
            intra_p=0.13,
            inter_p=0.025,
            hub_frac=0.04,
        ),
        tele=TelemetryConfig(
            T=96,
            t0=32,
            t1=64,
            n_metrics=5,
            base_sigma=0.6,
            missing_rate=0.05,
            confounder_rate=0.02,
        ),
        incident=IncidentConfig(mode="single_nonhub", root_seed=0),
        affinity=AffinityConfig(
            alpha=0.25,
            tele_k=14,
            topo_k=14,
            sigma_sp=3.0,
            topology_mode="reverse",
            symmetrize=False,
        ),
        operator=OperatorConfig(diffusion_t=4),
        embedding=EmbeddingConfig(method="pca", n_components=2),
    )


def structural_observability_pilot_configs(
    alphas: Iterable[float] = (0.0, 0.25, 0.5, 0.75, 1.0),
    embeddings: Iterable[str] = ("pca", "laplacian", "diffusion"),
    missing_rates: Iterable[float] = (0.0, 0.10),
    incident_modes: Iterable[str] = ("single_nonhub", "single_hub"),
    topology_modes: Iterable[str] = ("undirected", "reverse"),
    n_services: int = 80,
) -> List[ExperimentConfig]:
    """Generate the compact falsification-oriented v4.4 grid."""

    base = base_structural_observability_config()
    configs: List[ExperimentConfig] = []
    for incident_mode in incident_modes:
        for missing_rate in missing_rates:
            for embedding in embeddings:
                for topology_mode in topology_modes:
                    for alpha in alphas:
                        symmetrize = str(topology_mode) == "undirected"
                        configs.append(
                            replace(
                                base,
                                graph=replace(
                                    base.graph,
                                    n_services=int(n_services),
                                ),
                                tele=replace(
                                    base.tele,
                                    missing_rate=float(missing_rate),
                                ),
                                incident=replace(
                                    base.incident,
                                    mode=str(incident_mode),
                                ),
                                affinity=replace(
                                    base.affinity,
                                    alpha=float(alpha),
                                    topology_mode=str(topology_mode),
                                    symmetrize=symmetrize,
                                ),
                                embedding=replace(
                                    base.embedding,
                                    method=str(embedding),
                                ),
                            )
                        )
    return configs


def quick_structural_observability_configs() -> List[ExperimentConfig]:
    """Return a CI-friendly subset for tests and report smoke runs."""

    return structural_observability_pilot_configs(
        alphas=(0.0, 0.25, 0.75),
        embeddings=("pca", "laplacian"),
        missing_rates=(0.0, 0.10),
        incident_modes=("single_nonhub",),
        topology_modes=("undirected", "reverse"),
        n_services=60,
    )

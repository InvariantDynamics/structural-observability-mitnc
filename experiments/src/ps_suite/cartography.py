from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import numpy as np


def normalize_to_prob(score: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    """Convert arbitrary scores into a nonnegative probability vector."""

    values = np.asarray(score, dtype=float).ravel()
    if values.size == 0:
        raise ValueError("score must contain at least one value")

    finite = np.isfinite(values)
    if not finite.any():
        return np.ones_like(values, dtype=float) / float(len(values))

    values = values - float(np.nanmin(values[finite]))
    values = np.where(np.isfinite(values), values, 0.0)
    values = np.clip(values, 0.0, None)

    if float(values.max()) < eps:
        return np.ones_like(values, dtype=float) / float(len(values))

    values = values / (float(values.max()) + eps)
    total = float(values.sum())
    if total < eps:
        return np.ones_like(values, dtype=float) / float(len(values))
    return values / total


def set_seeds(seed: int) -> None:
    np.random.seed(seed)


def procrustes_align(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """Rigid Procrustes alignment: align Y onto X (translation + rotation), no scaling."""
    X0 = X - X.mean(axis=0, keepdims=True)
    Y0 = Y - Y.mean(axis=0, keepdims=True)

    U, _, Vt = np.linalg.svd(Y0.T @ X0)
    R = U @ Vt
    return (Y0 @ R) + X.mean(axis=0, keepdims=True)


def ranks_from_scores(scores: np.ndarray) -> np.ndarray:
    order = np.argsort(-scores)
    ranks = np.empty_like(order)
    ranks[order] = np.arange(1, len(scores) + 1)
    return ranks


def mrr_from_rank(rank: int) -> float:
    return 1.0 / float(rank)


def topk_hits(rank: int, ks: Tuple[int, ...] = (1, 3, 5, 10, 15)) -> Dict[str, bool]:
    return {f"hit_top{k}": (rank <= k) for k in ks}


def bootstrap_ci(
    values: np.ndarray,
    n_boot: int = 2000,
    alpha: float = 0.05,
    seed: int = 0,
) -> Tuple[float, float]:
    rng = np.random.default_rng(seed)
    n = len(values)
    if n == 0:
        return (np.nan, np.nan)
    boots = np.empty(n_boot)
    for i in range(n_boot):
        samp = rng.choice(values, size=n, replace=True)
        boots[i] = np.nanmean(samp)
    lo = float(np.quantile(boots, alpha / 2))
    hi = float(np.quantile(boots, 1 - alpha / 2))
    return (lo, hi)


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


@dataclass
class ShadowScanConfig:
    t: int = 12
    p_emit: float = 0.18
    p_mutual: float = 0.5
    noise: float = 0.02


@dataclass
class SuiteConfig:
    seed: int = 7
    graph: GraphConfig = field(default_factory=GraphConfig)
    scan: ShadowScanConfig = field(default_factory=ShadowScanConfig)


def _require(extra: str) -> None:
    raise ImportError(
        "This function requires optional dependencies not currently imported. "
        f"Install/enable: {extra}"
    )


def build_graph(*args, **kwargs):
    _require("networkx")


def run_shadowscan(*args, **kwargs):
    _require("scipy, scikit-image")


def cartography_embedding(*args, **kwargs):
    _require("scikit-learn")

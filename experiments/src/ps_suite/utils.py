from __future__ import annotations

from typing import Any, Dict, Iterable, List, Tuple

import numpy as np


def set_seeds(seed: int) -> None:
    np.random.seed(seed)


def procrustes_align(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """Rigid Procrustes alignment: align Y onto X (translation + rotation), no scaling."""
    X0 = X - X.mean(axis=0, keepdims=True)
    Y0 = Y - Y.mean(axis=0, keepdims=True)
    U, _, Vt = np.linalg.svd(Y0.T @ X0, full_matrices=False)
    R = U @ Vt
    return (Y0 @ R) + X.mean(axis=0, keepdims=True)


def entropy(p: np.ndarray, eps: float = 1e-12) -> float:
    p = np.asarray(p, dtype=float).ravel()
    p = np.clip(p, eps, 1.0)
    p = p / p.sum()
    return float(-(p * np.log(p)).sum())


def ranks_from_scores(scores: np.ndarray) -> np.ndarray:
    order = np.argsort(-scores)
    ranks = np.empty_like(order)
    ranks[order] = np.arange(1, len(scores) + 1)
    return ranks


def mrr_from_rank(rank: int) -> float:
    return 1.0 / float(rank)


def topk_hits(rank: int, ks: Tuple[int, ...] = (1, 3, 5, 10, 15)) -> Dict[str, bool]:
    return {f"hit_top{k}": (rank <= k) for k in ks}


def rank_metrics(true_node: str, ranked_nodes: List[str], k_list: Tuple[int, ...] = (1, 3, 5, 10, 15)) -> Dict[str, Any]:
    true_rank = ranked_nodes.index(true_node) + 1
    out: Dict[str, Any] = {"true_rank": true_rank}
    for k in k_list:
        out[f"hit_top{k}"] = (true_rank <= k)
    return out


def bootstrap_ci(
    values: np.ndarray,
    n_boot: int = 2000,
    alpha: float = 0.05,
    seed: int = 0,
) -> Tuple[float, float]:
    rng = np.random.default_rng(seed)
    values = np.asarray(values, dtype=float)
    n = len(values)
    if n == 0:
        return (float("nan"), float("nan"))
    boots = np.empty(n_boot)
    for i in range(n_boot):
        samp = rng.choice(values, size=n, replace=True)
        boots[i] = float(np.mean(samp))
    lo = float(np.quantile(boots, alpha / 2))
    hi = float(np.quantile(boots, 1 - alpha / 2))
    return (lo, hi)


def permutation_test_lift(
    a: np.ndarray,
    b: np.ndarray,
    n_perm: int = 5000,
    seed: int = 0,
) -> float:
    rng = np.random.default_rng(seed)
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    obs = float(np.mean(a) - np.mean(b))
    pooled = np.concatenate([a, b]).copy()
    n_a = len(a)
    count = 0
    for _ in range(n_perm):
        rng.shuffle(pooled)
        diff = float(np.mean(pooled[:n_a]) - np.mean(pooled[n_a:]))
        if diff >= obs:
            count += 1
    return (count + 1) / (n_perm + 1)


def safe_hist(values: np.ndarray) -> np.ndarray | None:
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    if len(values) == 0:
        return None
    return values

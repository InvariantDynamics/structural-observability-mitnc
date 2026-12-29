from __future__ import annotations

from typing import Dict, List, Tuple

import numpy as np

from ._types import AffinityConfig


def _require_scipy_sklearn_nx():
    import networkx as nx
    import scipy.sparse as sp
    from sklearn.metrics.pairwise import cosine_similarity
    from sklearn.preprocessing import StandardScaler

    return nx, sp, cosine_similarity, StandardScaler


def extract_node_features(tele: Dict[str, np.ndarray], t0: int, t1: int):
    _, _, _, StandardScaler = _require_scipy_sklearn_nx()

    nodes = sorted(list(tele.keys()))
    feats = []
    anom = []
    for n in nodes:
        X = tele[n][t0:t1]
        mu = np.nanmean(X, axis=0)
        mx = np.nanmax(X, axis=0)

        t = np.arange(X.shape[0])
        slopes = []
        for j in range(X.shape[1]):
            y = X[:, j]
            mask = ~np.isnan(y)
            if mask.sum() < 3:
                slopes.append(0.0)
            else:
                tj = t[mask]
                yj = y[mask]
                A = np.vstack([tj, np.ones_like(tj)]).T
                m, _ = np.linalg.lstsq(A, yj, rcond=None)[0]
                slopes.append(float(m))

        v = np.concatenate([mu, mx, np.array(slopes)], axis=0)
        feats.append(v)
        anom.append(float(np.nanmean(np.abs(mx - mu))))

    feats = np.array(feats, dtype=float)
    feats = StandardScaler().fit_transform(np.nan_to_num(feats, nan=0.0))

    anom = np.array(anom, dtype=float)
    anom = (anom - anom.mean()) / (anom.std() + 1e-9)
    anom = np.clip(anom, 0, None)

    return nodes, feats, anom


def topology_similarity_knn(
    G,
    nodes: List[str],
    k: int,
    sigma_sp: float,
    mode: str = "undirected",
):
    nx, sp, _, _ = _require_scipy_sklearn_nx()

    mode = str(mode).lower()
    if mode == "undirected":
        graph = G.to_undirected()
    elif mode == "forward":
        graph = G
    elif mode == "reverse":
        graph = G.reverse(copy=False)
    else:
        raise ValueError(f"Unknown topology similarity mode: {mode}")

    idx = {n: i for i, n in enumerate(nodes)}
    N = len(nodes)
    rows: List[int] = []
    cols: List[int] = []
    data: List[float] = []

    max_depth = int(max(5, sigma_sp * 3))
    for n in nodes:
        i = idx[n]
        lengths = nx.single_source_shortest_path_length(graph, n, cutoff=max_depth)
        items = [(m, d) for m, d in lengths.items() if m != n]
        items.sort(key=lambda x: x[1])
        for m, d in items[:k]:
            j = idx[m]
            s = float(np.exp(-(d**2) / (2 * (sigma_sp**2))))
            rows.append(i)
            cols.append(j)
            data.append(s)

    return sp.csr_matrix((data, (rows, cols)), shape=(N, N))


def telemetry_similarity_knn(feats: np.ndarray, k: int):
    _, sp, cosine_similarity, _ = _require_scipy_sklearn_nx()

    sims = cosine_similarity(feats)
    np.fill_diagonal(sims, -np.inf)
    N = sims.shape[0]
    rows: List[int] = []
    cols: List[int] = []
    data: List[float] = []
    for i in range(N):
        nn = np.argpartition(-sims[i], kth=min(k, N - 1))[:k]
        for j in nn:
            s = float(max(0.0, sims[i, j]))
            rows.append(i)
            cols.append(j)
            data.append(s)
    return sp.csr_matrix((data, (rows, cols)), shape=(N, N))


def blend_affinity(St, Se, cfg: AffinityConfig):
    _, sp, _, _ = _require_scipy_sklearn_nx()

    def _row_norm(A):
        rs = np.array(A.sum(axis=1)).ravel()
        rs[rs == 0] = 1.0
        return sp.diags(1.0 / rs) @ A

    Stn = _row_norm(St)
    Sen = _row_norm(Se)
    S = (cfg.alpha * Stn) + ((1.0 - cfg.alpha) * Sen)

    if cfg.symmetrize:
        S = 0.5 * (S + S.T)

    S = S.maximum(0.0).tocsr()
    S.setdiag(0.0)
    S.eliminate_zeros()
    return S

from __future__ import annotations

from typing import Dict, List, Tuple

import numpy as np

from ._types import OperatorConfig


def row_stochastic(A):
    import scipy.sparse as sp

    rs = np.array(A.sum(axis=1)).ravel()
    rs[rs == 0] = 1.0
    return sp.diags(1.0 / rs) @ A


def mat_power(P, t: int):
    R = P.copy()
    if t <= 1:
        return R
    for _ in range(t - 1):
        R = R @ P
    return R


def backward_diffusion_root_score(S, anomaly: np.ndarray, t: int) -> np.ndarray:
    P = row_stochastic(S)
    Pt = mat_power(P.T.tocsr(), t)
    score = np.asarray(Pt @ anomaly).ravel()
    return score


def forward_diffusion_sink_score(S, anomaly: np.ndarray, t: int) -> np.ndarray:
    P = row_stochastic(S)
    Pt = mat_power(P, t)
    score = np.asarray(Pt @ anomaly).ravel()
    return score


def compute_node_anomaly_ts(tele: Dict[str, np.ndarray]):
    nodes = sorted(list(tele.keys()))
    X = np.stack([tele[n] for n in nodes], axis=0)  # (N,T,M)

    Xm = np.nanmean(X, axis=1, keepdims=True)
    X = np.where(np.isnan(X), Xm, X)

    mu = X.mean(axis=1, keepdims=True)
    sd = X.std(axis=1, keepdims=True) + 1e-9
    Z = (X - mu) / sd
    a = np.mean(np.abs(Z), axis=2)  # (N,T)
    return nodes, a


def leadlag_flow_root_score(G, tele: Dict[str, np.ndarray], ocfg: OperatorConfig):
    import numpy as np

    nodes, ats = compute_node_anomaly_ts(tele)
    idx = {n: i for i, n in enumerate(nodes)}

    out_w = np.zeros(len(nodes), dtype=float)
    in_w = np.zeros(len(nodes), dtype=float)

    for u, v in G.edges():
        if u not in idx or v not in idx:
            continue
        i, j = idx[u], idx[v]
        x = ats[i]
        y = ats[j]
        best = 0.0
        best_lag = 0
        for lag in range(0, ocfg.leadlag_max_lag + 1):
            if lag == 0:
                xx, yy = x, y
            else:
                xx, yy = x[:-lag], y[lag:]
            if xx.std() < 1e-9 or yy.std() < 1e-9:
                continue
            c = float(np.corrcoef(xx, yy)[0, 1])
            if np.isnan(c):
                continue
            if c > best:
                best, best_lag = c, lag
        if best >= ocfg.leadlag_corr_thr and best_lag > 0:
            out_w[i] += best
            in_w[j] += best

    return out_w - in_w, nodes

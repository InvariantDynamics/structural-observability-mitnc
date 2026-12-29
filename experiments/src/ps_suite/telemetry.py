from __future__ import annotations

from typing import Dict, List, Tuple

import numpy as np

from ._types import IncidentConfig, TelemetryConfig
from .utils import set_seeds


def _require_nx():
    import networkx as nx

    return nx


def _ar1_noise(T: int, sigma: float, ar: float) -> np.ndarray:
    x = np.zeros(T, dtype=float)
    eps = np.random.normal(scale=sigma, size=T)
    for t in range(1, T):
        x[t] = ar * x[t - 1] + eps[t]
    return x


def _match_metric_count(values: np.ndarray, n_metrics: int) -> np.ndarray:
    values = np.asarray(values, dtype=float).ravel()
    if values.size == n_metrics:
        return values
    if values.size > n_metrics:
        return values[:n_metrics]
    return np.pad(values, (0, n_metrics - values.size), mode="constant")


def simulate_telemetry(
    G,
    hubs: List[str],
    non_hubs: List[str],
    tcfg: TelemetryConfig,
    icfg: IncidentConfig,
    seed: int,
):
    nx = _require_nx()

    set_seeds(seed)
    nodes = list(G.nodes())
    T, M = tcfg.T, tcfg.n_metrics

    types = np.random.choice(["compute", "db", "gateway", "cache", "worker"], size=len(nodes), replace=True)
    type_vec = {n: types[i] for i, n in enumerate(nodes)}
    base_type_bias = {
        "compute": np.array([0.2, 0.0, 0.35, 0.1, -0.1]),
        "db": np.array([0.5, 0.1, 0.2, 0.35, -0.2]),
        "gateway": np.array([0.35, 0.05, 0.25, 0.15, -0.1]),
        "cache": np.array([0.25, 0.0, 0.2, 0.1, -0.1]),
        "worker": np.array([0.15, 0.0, 0.3, 0.15, -0.05]),
    }
    type_bias = {
        name: _match_metric_count(values, M)
        for name, values in base_type_bias.items()
    }

    set_seeds(icfg.root_seed)
    if icfg.mode == "single_hub":
        roots = [str(np.random.choice(hubs))]
    elif icfg.mode == "two_roots":
        roots = list(np.random.choice(non_hubs, size=2, replace=False))
    elif icfg.mode == "external_root":
        roots = [str(np.random.choice(hubs))]
    elif icfg.mode == "shifting":
        roots = list(np.random.choice(non_hubs, size=2, replace=False))
    else:
        roots = [str(np.random.choice(non_hubs))]

    dist = {n: np.inf for n in nodes}
    for r in roots:
        dist[r] = 0
        lengths = nx.single_source_shortest_path_length(G, r)
        for n, d in lengths.items():
            dist[n] = min(dist[n], d)

    tele: Dict[str, np.ndarray] = {}
    for n in nodes:
        X = np.zeros((T, M), dtype=float)
        for m in range(M):
            X[:, m] = _ar1_noise(T, sigma=tcfg.base_sigma, ar=tcfg.ar)
        X += type_bias[type_vec[n]]
        tele[n] = X

    incident_window = np.zeros(T, dtype=float)
    incident_window[tcfg.t0 : tcfg.t1] = 1.0

    for n in nodes:
        d = dist[n]
        if not np.isfinite(d):
            continue
        lag = int(max(0, np.random.poisson(lam=tcfg.lag_mean * d))) if d > 0 else 0
        amp = tcfg.incident_amp * (tcfg.atten**d)

        sens = np.random.uniform(0.6, 1.4, size=M)
        sens[0] *= 1.6
        sens[1] *= 1.4

        sig = np.roll(incident_window, lag) * amp
        if icfg.mode == "shifting" and len(roots) > 1 and n == roots[1]:
            late = np.zeros(T, dtype=float)
            late[(tcfg.t0 + 15) : (tcfg.t1 + 10)] = 1.0
            sig += late * (tcfg.incident_amp * 0.9)

        tele[n] += sig[:, None] * sens[None, :]

    for n in nodes:
        for t in range(T):
            if np.random.rand() < tcfg.confounder_rate:
                bump = np.random.rand() * tcfg.confounder_amp
                m = np.random.randint(0, M)
                tele[n][t, m] += bump

    if tcfg.missing_rate > 0:
        for n in nodes:
            mask = np.random.rand(T, M) < tcfg.missing_rate
            tele[n][mask] = np.nan

    true_root = roots[0]
    return tele, true_root, roots

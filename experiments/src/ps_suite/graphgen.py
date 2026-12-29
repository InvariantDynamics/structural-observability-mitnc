from __future__ import annotations

from typing import Dict, List, Tuple

import numpy as np

from ._types import GraphConfig
from .utils import set_seeds


def _require_nx():
    import networkx as nx

    return nx


def _assign_weights(G, rng: np.random.Generator, mu: float, sigma: float) -> None:
    for (u, v) in G.edges():
        w = float(max(0.05, rng.normal(mu, sigma)))
        G[u][v]["weight"] = w


def build_graph(cfg: GraphConfig, seed: int):
    """Return (G, services, domain_map, hubs)."""
    nx = _require_nx()

    set_seeds(seed)
    rng = np.random.default_rng(seed)

    n = cfg.n_services
    services = [f"svc_{i:03d}" for i in range(n)]

    domain_sizes = [n // cfg.n_domains] * cfg.n_domains
    for i in range(n % cfg.n_domains):
        domain_sizes[i] += 1
    domain_labels: List[int] = []
    for d, sz in enumerate(domain_sizes):
        domain_labels += [d] * sz
    rng.shuffle(domain_labels)
    domain_map: Dict[str, int] = {services[i]: int(domain_labels[i]) for i in range(n)}

    topo = cfg.topology.lower()

    if topo == "sbm_hubs":
        G = nx.DiGraph()
        G.add_nodes_from(services)
        for i, u in enumerate(services):
            for j, v in enumerate(services):
                if i == j:
                    continue
                same = domain_labels[i] == domain_labels[j]
                p = cfg.intra_p if same else cfg.inter_p
                if (not same) and rng.random() < 0.10:
                    p += cfg.cross_domain_extra_p
                if rng.random() < p:
                    G.add_edge(u, v)

        n_hubs = max(1, int(cfg.hub_frac * n))
        hubs = rng.choice(services, size=n_hubs, replace=False).tolist()
        for h in hubs:
            for v in services:
                if h == v:
                    continue
                if rng.random() < cfg.hub_out_p:
                    G.add_edge(h, v)
                if rng.random() < cfg.hub_in_p:
                    G.add_edge(v, h)

    elif topo == "scale_free":
        G = nx.DiGraph()
        G.add_nodes_from(services)
        m0 = max(cfg.sf_m + 1, 5)
        for i in range(m0):
            for j in range(m0):
                if i != j:
                    G.add_edge(services[i], services[j])

        for i in range(m0, n):
            existing = services[:i]
            deg = np.array([G.in_degree(s) + 1 for s in existing], dtype=float)
            probs = deg / deg.sum()
            targets = rng.choice(existing, size=cfg.sf_m, replace=False, p=probs)
            for t in targets:
                G.add_edge(services[i], t)
                if rng.random() < 0.2:
                    G.add_edge(t, services[i])
        hubs = []

    elif topo == "small_world":
        k = min(cfg.sw_k, n - 1 if (n % 2 == 1) else n - 2)
        if k % 2 == 1:
            k += 1
        UG = nx.watts_strogatz_graph(n, k, cfg.sw_beta, seed=seed)
        G = nx.DiGraph()
        G.add_nodes_from(services)
        for (u_i, v_i) in UG.edges():
            u = services[u_i]
            v = services[v_i]
            if rng.random() < 0.5:
                G.add_edge(u, v)
            else:
                G.add_edge(v, u)
            if rng.random() < 0.1:
                if G.has_edge(u, v):
                    G.add_edge(v, u)
                else:
                    G.add_edge(u, v)
        hubs = []

    elif topo == "erdos_renyi":
        G = nx.gnp_random_graph(n, cfg.er_p, seed=seed, directed=True)
        mapping = {i: services[i] for i in range(n)}
        G = nx.relabel_nodes(G, mapping, copy=True)
        hubs = []

    else:
        raise ValueError(f"Unknown topology: {cfg.topology}")

    _assign_weights(G, rng, cfg.weight_mu, cfg.weight_sigma)
    return G, services, domain_map, hubs

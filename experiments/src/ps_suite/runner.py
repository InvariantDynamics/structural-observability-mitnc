"""Canonical v4.4.1 structural-observability experiment runner."""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, replace
from typing import Any, Dict, List

import numpy as np

from ._types import ExperimentConfig
from .affinity import (
    blend_affinity,
    extract_node_features,
    telemetry_similarity_knn,
    topology_similarity_knn,
)
from .cartography import normalize_to_prob
from .embedding import (
    CHART_COMPARISON_METHOD,
    CHART_DEGENERACY_RTOL,
    CHART_SCORE_TIE_DECIMALS,
    SPECTRAL_EMBEDDINGS,
    chart_divergence_score,
    embed_features,
    embedding_diagnostics,
)
from .graphgen import build_graph
from .operators import backward_diffusion_root_score, leadlag_flow_root_score
from .telemetry import simulate_telemetry
from .utils import entropy, rank_metrics


RANK_COLS = [
    "bd_true_rank",
    "ll_true_rank",
    "chart_true_rank",
    "deg_true_rank",
    "rand_true_rank",
    "bd_shuf_anom_rank",
    "bd_shuf_tele_rank",
    "bd_time_shuf_rank",
    "topo_only_true_rank",
    "tele_only_true_rank",
]

RUNNER_VERSION = "v4.4.1-chart-stability"


def _ranked_nodes(nodes: List[str], scores: np.ndarray) -> List[str]:
    return [
        node
        for node, _ in sorted(
            zip(nodes, scores),
            key=lambda item: -float(item[1]),
        )
    ]


def _ranked_chart_nodes(nodes: List[str], scores: np.ndarray) -> List[str]:
    """Rank chart scores after declared precision ties, then by node id."""

    return [
        node
        for node, _ in sorted(
            zip(nodes, scores),
            key=lambda item: (
                -round(float(item[1]), CHART_SCORE_TIE_DECIMALS),
                item[0],
            ),
        )
    ]


def _chart_evaluation(
    method: str,
    baseline: Dict[str, Any],
    incident: Dict[str, Any],
) -> Dict[str, Any]:
    """Apply the bounded applicability and degeneracy policy."""

    if method == "none":
        status = "not_applicable_no_chart"
        reason = "No chart was requested for this configuration."
    elif method in SPECTRAL_EMBEDDINGS:
        status = "not_applicable_shared_operator"
        reason = (
            "Baseline and incident spectral charts use the same incident "
            "affinity operator, so this runner has no before/after spectral "
            "deformation input."
        )
    elif baseline.get("rank_deficient") or incident.get("rank_deficient"):
        status = "abstain_rank_deficient"
        reason = (
            "The requested PCA chart dimension exceeds the effective feature "
            "rank in at least one comparison frame."
        )
    elif baseline.get("boundary_degenerate") or incident.get(
        "boundary_degenerate"
    ):
        status = "abstain_boundary_degeneracy"
        reason = (
            "At least one selected PCA subspace has an unresolved spectral "
            "boundary under the declared degeneracy tolerance."
        )
    else:
        status = "evaluated"
        reason = (
            "Local log-distance strain is evaluated on a non-degenerate PCA "
            "comparison."
        )
    return {
        "status": status,
        "claim_bearing": status == "evaluated",
        "warrant_scope": "auxiliary_internal_diagnostic_only",
        "reason": reason,
        "comparison_method": CHART_COMPARISON_METHOD,
        "invariances": [
            "translation",
            "axis_sign",
            "reflection",
            "orthogonal_basis",
        ],
        "score_tie_decimals": CHART_SCORE_TIE_DECIMALS,
        "degeneracy_rtol": CHART_DEGENERACY_RTOL,
        "baseline_embedding": baseline,
        "incident_embedding": incident,
    }


def _json_vector(
    values: np.ndarray | List[float] | None,
) -> List[float] | None:
    if values is None:
        return None
    array = np.asarray(values, dtype=float).ravel()
    return [float(value) for value in array]


def _json_scalar(value: Any) -> Any:
    if isinstance(value, (bool, np.bool_)):
        return bool(value)
    if isinstance(value, (int, np.integer)):
        return int(value)
    if isinstance(value, (float, np.floating)):
        return float(value)
    return value


def _json_matrix(values: Any) -> List[List[float]] | List[None]:
    if values is None:
        return []
    array = (
        values.toarray()
        if hasattr(values, "toarray")
        else np.asarray(values, dtype=float)
    )
    return [
        [float(value) for value in row]
        for row in np.asarray(array, dtype=float)
    ]


def _config_hash(config: ExperimentConfig) -> str:
    payload = json.dumps(
        {
            "runner_version": RUNNER_VERSION,
            "config": asdict(config),
        },
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _operator_family(config: ExperimentConfig) -> List[Dict[str, Any]]:
    return [
        {
            "name": "backward_diffusion",
            "kind": "finite_step_transpose_diffusion",
            "parameters": {"t": int(config.operator.diffusion_t)},
        },
        {
            "name": "lead_lag_flow",
            "kind": "lagged_correlation_flow",
            "parameters": {
                "max_lag": int(config.operator.leadlag_max_lag),
                "corr_threshold": float(config.operator.leadlag_corr_thr),
            },
        },
        {
            "name": "chart_divergence",
            "kind": CHART_COMPARISON_METHOD,
            "parameters": {
                "chart": config.embedding.method,
                "epsilon": 1e-9,
                "score_tie_decimals": CHART_SCORE_TIE_DECIMALS,
            },
        },
    ]


def _controls() -> List[str]:
    return [
        "random_rank",
        "weighted_out_degree",
        "shuffled_anomaly",
        "shuffled_telemetry",
        "time_permuted_telemetry",
        "topology_only",
        "telemetry_only",
        "best_single_channel",
    ]


def _fallback_policy() -> Dict[str, str]:
    return {
        "empty_neighborhood": "undefined",
        "zero_row_affinity": "zero",
        "missing_chart_coordinate": "undefined",
    }


def _frame_id(config: ExperimentConfig, config_hash: str) -> str:
    return (
        f"ps_v4_4_1_alpha_{config.affinity.alpha:g}_"
        f"topology_{config.affinity.topology_mode}_"
        f"embedding_{config.embedding.method}_"
        f"{config_hash[:10]}"
    )


def _frame_record(
    config: ExperimentConfig,
    seed_graph: int,
    seed_telemetry: int,
    chart_evaluation: Dict[str, Any],
) -> Dict[str, Any]:
    config_hash = _config_hash(config)
    return {
        "frame_id": _frame_id(config, config_hash),
        "projection_spec": {
            "method": "identity",
            "telemetry_window": [int(config.tele.t0), int(config.tele.t1)],
            "feature_projection": "all_metrics",
        },
        "topology_affinity_spec": {
            "method": "shortest_path_knn",
            "k": int(config.affinity.topo_k),
            "sigma_sp": float(config.affinity.sigma_sp),
            "mode": config.affinity.topology_mode,
        },
        "telemetry_affinity_spec": {
            "method": "cosine_knn",
            "k": int(config.affinity.tele_k),
            "feature_window": [int(config.tele.t0), int(config.tele.t1)],
        },
        "normalization_spec": {
            "method": "row_normalized",
            "custom_description": (
                "Topology and telemetry affinities are row-normalized "
                "separately, then blended with alpha as topology weight and "
                "diagonal cleared."
            ),
        },
        "alpha": float(config.affinity.alpha),
        "chart_spec": {
            "method": config.embedding.method,
            "dimension": (
                int(config.embedding.n_components)
                if config.embedding.method != "none"
                else 0
            ),
            "random_state": 0 if config.embedding.method == "pca" else None,
            "comparison_method": CHART_COMPARISON_METHOD,
            "comparison_status": chart_evaluation["status"],
            "comparison_claim_bearing": chart_evaluation["claim_bearing"],
            "score_tie_decimals": CHART_SCORE_TIE_DECIMALS,
            "degeneracy_rtol": CHART_DEGENERACY_RTOL,
            "raw_coordinates_claim_bearing": False,
        },
        "neighborhood_spec": {
            "method": "custom",
            "k": int(max(config.affinity.topo_k, config.affinity.tele_k)),
            "include_self": False,
            "tie_policy": "score_descending_then_node_id",
        },
        "potential_spec": {
            "window": [int(config.tele.t0), int(config.tele.t1)],
            "decay": "none",
            "aggregation": "standardized_abs_max_minus_mean",
            "normalization": "zscore_then_positive_clip",
        },
        "operator_family": _operator_family(config),
        "controls": _controls(),
        "fallback_policy": _fallback_policy(),
        "epsilon": 1e-9,
        "seeds": [int(seed_graph), int(seed_telemetry)],
        "config_hash": config_hash,
        "runner_version": RUNNER_VERSION,
    }


def _frame_metadata(frame_record: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "frame_id": frame_record["frame_id"],
        "alpha": frame_record["alpha"],
        "normalization_spec": frame_record["normalization_spec"],
        "chart_spec": frame_record["chart_spec"],
        "neighborhood_spec": frame_record["neighborhood_spec"],
        "potential_spec": frame_record["potential_spec"],
        "operator_family": frame_record["operator_family"],
        "fallback_policy": frame_record["fallback_policy"],
        "epsilon": frame_record["epsilon"],
        "seeds": frame_record["seeds"],
        "config_hash": frame_record["config_hash"],
    }


def _neighborhoods_from_affinity(
    affinity,
    nodes: List[str],
) -> Dict[str, List[str]]:
    compressed = affinity.tocsr()
    neighborhoods: Dict[str, List[str]] = {}
    for row_index, node in enumerate(nodes):
        start = compressed.indptr[row_index]
        end = compressed.indptr[row_index + 1]
        columns = compressed.indices[start:end]
        data = compressed.data[start:end]
        order = sorted(
            range(len(columns)),
            key=lambda index: (
                -float(data[index]),
                nodes[int(columns[index])],
            ),
        )
        neighborhoods[node] = [
            nodes[int(columns[index])]
            for index in order
        ]
    return neighborhoods


def _mof_record(
    nodes: List[str],
    affinity,
    incident_coordinates,
    anomaly: np.ndarray,
    diagnostic_fields: Dict[str, Any],
    frame_record: Dict[str, Any],
) -> Dict[str, Any]:
    chart_coordinates: List[List[float]] | List[None]
    if incident_coordinates is None:
        chart_coordinates = [None for _ in nodes]
    else:
        chart_coordinates = _json_matrix(incident_coordinates)  # type: ignore[assignment]
    return {
        "nodes": list(nodes),
        "S_frame": _json_matrix(affinity),
        "chart_coordinates": chart_coordinates,
        "neighborhoods": _neighborhoods_from_affinity(affinity, nodes),
        "diagnostic_potential": _json_vector(anomaly),
        "diagnostic_fields": diagnostic_fields,
        "frame_metadata": _frame_metadata(frame_record),
    }


def _ranking_record(
    nodes: List[str],
    backward_diffusion: np.ndarray,
    ranked_backward_diffusion: List[str],
    true_root: str,
    metrics: Dict[str, Any],
) -> Dict[str, Any]:
    candidate_ranks = {
        node: int(rank + 1)
        for rank, node in enumerate(ranked_backward_diffusion)
    }
    return {
        "candidate_scores": {
            node: float(score)
            for node, score in zip(nodes, backward_diffusion)
        },
        "candidate_ranks": candidate_ranks,
        "top_k": {
            "top1": ranked_backward_diffusion[:1],
            "top3": ranked_backward_diffusion[:3],
            "top5": ranked_backward_diffusion[:5],
            "top10": ranked_backward_diffusion[:10],
        },
        "true_root_if_known": true_root,
        "reciprocal_rank_if_known": float(1.0 / candidate_ranks[true_root]),
        "metrics": {
            key: _json_scalar(value)
            for key, value in metrics.items()
        },
    }


def _mrr(rank: int) -> float:
    return float(1.0 / float(rank))


def _calibration_record(ranks: Dict[str, Any]) -> Dict[str, Any]:
    structural = _mrr(ranks["bd_true_rank"])
    random_baseline = _mrr(ranks["rand_true_rank"])
    degree = _mrr(ranks["deg_true_rank"])
    shuffled_anomaly = _mrr(ranks["bd_shuf_anom_rank"])
    shuffled_telemetry = _mrr(ranks["bd_shuf_tele_rank"])
    time_permuted = _mrr(ranks["bd_time_shuf_rank"])
    topology = _mrr(ranks["topo_only_true_rank"])
    telemetry = _mrr(ranks["tele_only_true_rank"])
    best_single = float(max(topology, telemetry))
    denominator = float(telemetry - random_baseline)
    denominator_valid = bool(denominator > 0.0)
    recovery = (
        float((structural - random_baseline) / denominator)
        if denominator_valid
        else None
    )
    inverse_gap = float(1.0 - recovery) if recovery is not None else None
    absolute_lift = float(structural - random_baseline)
    gate_results = {
        "lift_vs_random": bool(structural > random_baseline),
        "lift_vs_degree": bool(structural > degree),
        "lift_vs_shuffled_anomaly": bool(structural > shuffled_anomaly),
        "lift_vs_shuffled_telemetry": bool(structural > shuffled_telemetry),
        "lift_vs_time_permuted": bool(structural > time_permuted),
        "lift_vs_best_single_channel": bool(structural > best_single),
    }
    return {
        "M_SO": structural,
        "M_random": random_baseline,
        "M_degree": degree,
        "M_shuffled_anomaly": shuffled_anomaly,
        "M_shuffled_telemetry": shuffled_telemetry,
        "M_time_permuted": time_permuted,
        "M_topology": topology,
        "M_telemetry": telemetry,
        "M_best_single_channel": best_single,
        "R_obs": recovery,
        "Delta_obs": inverse_gap,
        "Delta_abs": absolute_lift,
        "denominator": denominator,
        "denominator_valid": denominator_valid,
        "gate_results": gate_results,
    }


def _shadow_record(
    frame_record: Dict[str, Any],
    calibration_record: Dict[str, Any],
) -> Dict[str, Any]:
    recovery = calibration_record.get("R_obs")
    return {
        "source_frame": "telemetry_only_reference",
        "restricted_frame": frame_record["frame_id"],
        "affinity_distortion": None,
        "neighborhood_distortion": None,
        "diagnostic_field_distortion": None,
        "guidance_inconsistency": None,
        "blind_set_summary": {
            "status": "not_evaluated_in_root_localization_suite",
            "projected_shadow_detectable": bool(
                recovery is not None and recovery > 0.0
            ),
            "denominator_valid": bool(
                calibration_record["denominator_valid"]
            ),
            "Delta_abs": float(calibration_record["Delta_abs"]),
        },
    }


def _finite_fraction(
    telemetry: Dict[str, np.ndarray],
    start: int,
    end: int,
) -> float:
    if not telemetry:
        return 0.0
    block = np.stack(
        [telemetry[node][start:end] for node in sorted(telemetry)],
        axis=0,
    )
    return float(np.isfinite(block).mean())


def _time_permute_telemetry(
    telemetry: Dict[str, np.ndarray],
    seed: int,
) -> Dict[str, np.ndarray]:
    rng = np.random.default_rng(seed)
    output: Dict[str, np.ndarray] = {}
    for node, values in telemetry.items():
        array = np.array(values, copy=True)
        output[node] = array[rng.permutation(array.shape[0]), :]
    return output


def _causal_distances(
    graph,
    true_root: str,
    nodes: List[str],
    unreachable: int = 10**9,
) -> Dict[str, int]:
    import networkx as nx

    try:
        lengths = nx.single_source_shortest_path_length(graph, true_root)
    except Exception:
        lengths = {}
    return {
        node: int(lengths.get(node, unreachable))
        for node in nodes
    }


def run_trial(
    config: ExperimentConfig,
    seed_graph: int,
    seed_telemetry: int,
) -> Dict[str, Any]:
    """Run one v4.4.1 operator/cartography experiment trial."""

    graph, services, _, hubs = build_graph(config.graph, seed_graph)
    hub_set = set(hubs)
    non_hubs = [service for service in services if service not in hub_set]
    telemetry, true_root, _ = simulate_telemetry(
        graph,
        hubs,
        non_hubs,
        config.tele,
        config.incident,
        seed_telemetry,
    )

    nodes, incident_features, anomaly = extract_node_features(
        telemetry,
        config.tele.t0,
        config.tele.t1,
    )
    window = config.tele.t1 - config.tele.t0
    baseline_start = max(0, config.tele.t0 - window)
    baseline_end = config.tele.t0
    _, baseline_features, _ = extract_node_features(
        telemetry,
        baseline_start,
        baseline_end,
    )

    topology_affinity = topology_similarity_knn(
        graph,
        nodes,
        k=config.affinity.topo_k,
        sigma_sp=config.affinity.sigma_sp,
        mode=config.affinity.topology_mode,
    )
    telemetry_affinity = telemetry_similarity_knn(
        incident_features,
        k=config.affinity.tele_k,
    )
    affinity = blend_affinity(
        topology_affinity,
        telemetry_affinity,
        config.affinity,
    )
    topology_only_affinity = blend_affinity(
        topology_affinity,
        telemetry_affinity,
        replace(config.affinity, alpha=1.0),
    )
    telemetry_only_affinity = blend_affinity(
        topology_affinity,
        telemetry_affinity,
        replace(config.affinity, alpha=0.0),
    )

    rng = np.random.default_rng(seed_telemetry + 12345)
    degree_score = np.array(
        [graph.out_degree(node, weight="weight") for node in nodes],
        dtype=float,
    )
    random_ranked = rng.permutation(nodes).tolist()

    shuffled_anomaly = rng.permutation(anomaly)
    permutation = rng.permutation(len(nodes))
    shuffled_features = incident_features[permutation, :]
    shuffled_telemetry_affinity = telemetry_similarity_knn(
        shuffled_features,
        k=config.affinity.tele_k,
    )
    shuffled_affinity = blend_affinity(
        topology_affinity,
        shuffled_telemetry_affinity,
        config.affinity,
    )
    time_shuffled_telemetry = _time_permute_telemetry(
        telemetry,
        seed_telemetry + 54321,
    )
    time_nodes, time_features, time_anomaly = extract_node_features(
        time_shuffled_telemetry,
        config.tele.t0,
        config.tele.t1,
    )
    if time_nodes != nodes:
        raise ValueError("time-shuffled telemetry node order changed")
    time_telemetry_affinity = telemetry_similarity_knn(
        time_features,
        k=config.affinity.tele_k,
    )
    time_affinity = blend_affinity(
        topology_affinity,
        time_telemetry_affinity,
        config.affinity,
    )

    backward_diffusion = backward_diffusion_root_score(
        affinity,
        anomaly,
        config.operator.diffusion_t,
    )
    shuffled_anomaly_score = backward_diffusion_root_score(
        affinity,
        shuffled_anomaly,
        config.operator.diffusion_t,
    )
    shuffled_telemetry_score = backward_diffusion_root_score(
        shuffled_affinity,
        anomaly,
        config.operator.diffusion_t,
    )
    time_shuffled_score = backward_diffusion_root_score(
        time_affinity,
        time_anomaly,
        config.operator.diffusion_t,
    )
    topology_only_score = backward_diffusion_root_score(
        topology_only_affinity,
        anomaly,
        config.operator.diffusion_t,
    )
    telemetry_only_score = backward_diffusion_root_score(
        telemetry_only_affinity,
        anomaly,
        config.operator.diffusion_t,
    )

    lead_lag, lead_lag_nodes = leadlag_flow_root_score(
        graph,
        telemetry,
        config.operator,
    )
    if lead_lag_nodes != nodes:
        lead_lag_index = {
            node: index
            for index, node in enumerate(lead_lag_nodes)
        }
        lead_lag = np.array(
            [lead_lag[lead_lag_index[node]] for node in nodes],
            dtype=float,
        )

    baseline_diagnostics = embedding_diagnostics(
        baseline_features,
        affinity,
        config.embedding,
    )
    incident_diagnostics = embedding_diagnostics(
        incident_features,
        affinity,
        config.embedding,
    )
    if config.embedding.method in SPECTRAL_EMBEDDINGS:
        # Spectral coordinates depend only on the affinity operator. This
        # runner currently supplies the same incident affinity for both labels,
        # so compute the chart once and explicitly abstain from a deformation
        # claim rather than ranking eigensolver basis noise.
        incident_coordinates = embed_features(
            incident_features,
            affinity,
            config.embedding,
        )
        baseline_coordinates = (
            None
            if incident_coordinates is None
            else np.array(incident_coordinates, copy=True)
        )
    else:
        baseline_coordinates = embed_features(
            baseline_features,
            affinity,
            config.embedding,
        )
        incident_coordinates = embed_features(
            incident_features,
            affinity,
            config.embedding,
        )
    chart_evaluation = _chart_evaluation(
        config.embedding.method,
        baseline_diagnostics,
        incident_diagnostics,
    )
    chart_divergence = (
        chart_divergence_score(
            baseline_coordinates,
            incident_coordinates,
            affinity,
        )
        if chart_evaluation["claim_bearing"]
        else np.zeros(len(nodes), dtype=float)
    )

    ranked_backward_diffusion = _ranked_nodes(nodes, backward_diffusion)
    ranked_lead_lag = _ranked_nodes(nodes, lead_lag)
    ranked_chart = _ranked_chart_nodes(nodes, chart_divergence)
    ranked_degree = _ranked_nodes(nodes, degree_score)
    ranked_shuffled_anomaly = _ranked_nodes(nodes, shuffled_anomaly_score)
    ranked_shuffled_telemetry = _ranked_nodes(nodes, shuffled_telemetry_score)
    ranked_time = _ranked_nodes(nodes, time_shuffled_score)
    ranked_topology = _ranked_nodes(nodes, topology_only_score)
    ranked_telemetry = _ranked_nodes(nodes, telemetry_only_score)

    metrics = rank_metrics(
        true_root,
        ranked_backward_diffusion,
        k_list=(1, 3, 5, 10, 15),
    )
    basin = set(ranked_backward_diffusion[:10])
    probability = normalize_to_prob(backward_diffusion)
    causal_distances = _causal_distances(graph, true_root, nodes)
    top5_distances = [
        causal_distances[node]
        for node in ranked_backward_diffusion[:5]
    ]
    top10_distances = [
        causal_distances[node]
        for node in ranked_backward_diffusion[:10]
    ]

    ranks = {
        "bd_true_rank": rank_metrics(
            true_root,
            ranked_backward_diffusion,
        )["true_rank"],
        "ll_true_rank": rank_metrics(true_root, ranked_lead_lag)["true_rank"],
        "chart_true_rank": (
            rank_metrics(true_root, ranked_chart)["true_rank"]
            if chart_evaluation["claim_bearing"]
            else None
        ),
        "deg_true_rank": rank_metrics(true_root, ranked_degree)["true_rank"],
        "rand_true_rank": rank_metrics(true_root, random_ranked)["true_rank"],
        "bd_shuf_anom_rank": rank_metrics(
            true_root,
            ranked_shuffled_anomaly,
        )["true_rank"],
        "bd_shuf_tele_rank": rank_metrics(
            true_root,
            ranked_shuffled_telemetry,
        )["true_rank"],
        "bd_time_shuf_rank": rank_metrics(true_root, ranked_time)["true_rank"],
        "topo_only_true_rank": rank_metrics(
            true_root,
            ranked_topology,
        )["true_rank"],
        "tele_only_true_rank": rank_metrics(
            true_root,
            ranked_telemetry,
        )["true_rank"],
    }
    frame_record = _frame_record(
        config,
        seed_graph,
        seed_telemetry,
        chart_evaluation,
    )
    diagnostic_fields = {
        "backward_diffusion": _json_vector(backward_diffusion),
        "lead_lag_flow": _json_vector(lead_lag),
        "chart_divergence": _json_vector(chart_divergence),
        "chart_evaluation": chart_evaluation,
        "controls": {
            "shuffled_anomaly_backward_diffusion": _json_vector(
                shuffled_anomaly_score
            ),
            "shuffled_telemetry_backward_diffusion": _json_vector(
                shuffled_telemetry_score
            ),
            "time_permuted_backward_diffusion": _json_vector(
                time_shuffled_score
            ),
            "topology_only_backward_diffusion": _json_vector(
                topology_only_score
            ),
            "telemetry_only_backward_diffusion": _json_vector(
                telemetry_only_score
            ),
        },
    }
    calibration_record = _calibration_record(ranks)

    return {
        "true_root": true_root,
        "pred_top1": ranked_backward_diffusion[0],
        "incident_mode": config.incident.mode,
        "embedding": config.embedding.method,
        "alpha": config.affinity.alpha,
        "topology_mode": config.affinity.topology_mode,
        "symmetrize": config.affinity.symmetrize,
        "n_services": config.graph.n_services,
        "topology": config.graph.topology,
        "missing_rate": config.tele.missing_rate,
        "base_sigma": config.tele.base_sigma,
        "seed_graph": seed_graph,
        "seed_tele": seed_telemetry,
        "chart_evaluation_status": chart_evaluation["status"],
        "chart_rank_claim_bearing": chart_evaluation["claim_bearing"],
        "observable_fraction_all": _finite_fraction(
            telemetry,
            0,
            config.tele.T,
        ),
        "observable_fraction_baseline": _finite_fraction(
            telemetry,
            baseline_start,
            baseline_end,
        ),
        "observable_fraction_incident": _finite_fraction(
            telemetry,
            config.tele.t0,
            config.tele.t1,
        ),
        "entropy": entropy(probability),
        "true_in_basin": true_root in basin,
        "top1_causal_distance": causal_distances[
            ranked_backward_diffusion[0]
        ],
        "top5_min_causal_distance": int(min(top5_distances)),
        "top10_min_causal_distance": int(min(top10_distances)),
        "top5_has_within_2_hops": min(top5_distances) <= 2,
        "top10_has_within_2_hops": min(top10_distances) <= 2,
        **metrics,
        **ranks,
        "frame_record": frame_record,
        "mof_record": _mof_record(
            nodes,
            affinity,
            incident_coordinates,
            anomaly,
            diagnostic_fields,
            frame_record,
        ),
        "ranking_record": _ranking_record(
            nodes,
            backward_diffusion,
            ranked_backward_diffusion,
            true_root,
            metrics,
        ),
        "calibration_record": calibration_record,
        "shadow_record": _shadow_record(frame_record, calibration_record),
    }


def run_grid(
    configs: List[ExperimentConfig],
    n_trials: int = 30,
    base_seed: int = 0,
):
    """Run a deterministic grid of trial configs and return a DataFrame."""

    import pandas as pd

    rows: List[Dict[str, Any]] = []
    for config_index, config in enumerate(configs):
        for trial_index in range(int(n_trials)):
            seed_graph = int(
                base_seed + (config_index * 10000) + (trial_index * 17)
            )
            seed_telemetry = int(seed_graph + 5)
            rows.append(
                {
                    **run_trial(config, seed_graph, seed_telemetry),
                    "cfg_id": int(config_index),
                }
            )
    return pd.DataFrame(rows)


def enrich_results(dataframe):
    """Add MRR and lift columns used by the v4.4.1 pilot summaries."""

    dataframe = dataframe.copy()
    for column in RANK_COLS:
        if column in dataframe.columns:
            dataframe[f"mrr_{column}"] = 1.0 / dataframe[column].astype(float)
    if {"mrr_bd_true_rank", "mrr_rand_true_rank"}.issubset(dataframe.columns):
        dataframe["mrr_lift_vs_random"] = (
            dataframe["mrr_bd_true_rank"] - dataframe["mrr_rand_true_rank"]
        )
    if {"mrr_bd_true_rank", "mrr_deg_true_rank"}.issubset(dataframe.columns):
        dataframe["mrr_lift_vs_degree"] = (
            dataframe["mrr_bd_true_rank"] - dataframe["mrr_deg_true_rank"]
        )
    if {
        "mrr_bd_true_rank",
        "mrr_bd_shuf_anom_rank",
    }.issubset(dataframe.columns):
        dataframe["mrr_lift_vs_shuffled_anomaly"] = (
            dataframe["mrr_bd_true_rank"]
            - dataframe["mrr_bd_shuf_anom_rank"]
        )
    if {
        "mrr_bd_true_rank",
        "mrr_bd_shuf_tele_rank",
    }.issubset(dataframe.columns):
        dataframe["mrr_lift_vs_shuffled_telemetry"] = (
            dataframe["mrr_bd_true_rank"]
            - dataframe["mrr_bd_shuf_tele_rank"]
        )
    if {
        "mrr_bd_true_rank",
        "mrr_bd_time_shuf_rank",
    }.issubset(dataframe.columns):
        dataframe["mrr_lift_vs_time_shuffled"] = (
            dataframe["mrr_bd_true_rank"]
            - dataframe["mrr_bd_time_shuf_rank"]
        )
    if {
        "mrr_bd_true_rank",
        "mrr_topo_only_true_rank",
        "mrr_tele_only_true_rank",
    }.issubset(dataframe.columns):
        dataframe["mrr_best_single_channel"] = dataframe[
            ["mrr_topo_only_true_rank", "mrr_tele_only_true_rank"]
        ].max(axis=1)
        dataframe["mrr_lift_vs_best_single_channel"] = (
            dataframe["mrr_bd_true_rank"]
            - dataframe["mrr_best_single_channel"]
        )
    if {
        "mrr_bd_true_rank",
        "mrr_tele_only_true_rank",
        "mrr_rand_true_rank",
    }.issubset(dataframe.columns):
        telemetry = dataframe["mrr_tele_only_true_rank"].astype(float)
        random_baseline = dataframe["mrr_rand_true_rank"].astype(float)
        structural = dataframe["mrr_bd_true_rank"].astype(float)
        dataframe["mrr_structural_to_telemetry_ratio"] = (
            structural / telemetry.replace(0.0, np.nan)
        )
        denominator = telemetry - random_baseline
        denominator_valid = denominator > 0.0
        dataframe["mrr_recovery_denominator"] = denominator
        dataframe["mrr_recovery_denominator_valid"] = denominator_valid
        dataframe["mrr_delta_abs"] = structural - random_baseline
        dataframe["mrr_null_adjusted_observability_recovery"] = np.where(
            denominator_valid,
            (structural - random_baseline) / denominator,
            np.nan,
        )
        dataframe["mrr_inverse_observability_gap"] = np.where(
            denominator_valid,
            1.0 - dataframe["mrr_null_adjusted_observability_recovery"],
            np.nan,
        )
    gate_columns = [
        "mrr_lift_vs_random",
        "mrr_lift_vs_degree",
        "mrr_lift_vs_shuffled_anomaly",
        "mrr_lift_vs_shuffled_telemetry",
        "mrr_lift_vs_time_shuffled",
    ]
    if all(column in dataframe.columns for column in gate_columns):
        dataframe["passes_control_lift_gate"] = dataframe[
            gate_columns
        ].gt(0.0).all(axis=1)
    if "true_rank" in dataframe.columns:
        dataframe["passes_top10_gate"] = (
            dataframe["true_rank"].astype(float) <= 10.0
        )
    if {
        "passes_control_lift_gate",
        "passes_top10_gate",
    }.issubset(dataframe.columns):
        dataframe["passes_structural_observability_gate"] = (
            dataframe["passes_control_lift_gate"]
            & dataframe["passes_top10_gate"]
        )
    return dataframe


def summarize(dataframe):
    """Aggregate v4.4.1 pilot outcomes by experiment configuration."""

    dataframe = enrich_results(dataframe)
    group_columns = [
        "incident_mode",
        "embedding",
        "alpha",
        "topology_mode",
        "symmetrize",
        "missing_rate",
        "base_sigma",
        "n_services",
        "topology",
    ]
    grouped = dataframe.groupby(group_columns, dropna=False)
    aggregation = {
        "n": ("true_root", "count"),
        "basin_recall": ("true_in_basin", "mean"),
        "top1": ("hit_top1", "mean"),
        "top3": ("hit_top3", "mean"),
        "top5": ("hit_top5", "mean"),
        "mean_rank": ("true_rank", "mean"),
        "median_rank": ("true_rank", "median"),
        "mean_entropy": ("entropy", "mean"),
        "mean_mrr_bd": ("mrr_bd_true_rank", "mean"),
        "mean_mrr_tele": ("mrr_tele_only_true_rank", "mean"),
        "mean_mrr_topo": ("mrr_topo_only_true_rank", "mean"),
        "mean_mrr_rand": ("mrr_rand_true_rank", "mean"),
        "mean_mrr_deg": ("mrr_deg_true_rank", "mean"),
        "mean_lift_rand": ("mrr_lift_vs_random", "mean"),
        "mean_lift_deg": ("mrr_lift_vs_degree", "mean"),
    }
    optional = {
        "mean_lift_shuf_anom": (
            "mrr_lift_vs_shuffled_anomaly",
            "mean",
        ),
        "mean_lift_shuf_tele": (
            "mrr_lift_vs_shuffled_telemetry",
            "mean",
        ),
        "mean_lift_time_shuf": ("mrr_lift_vs_time_shuffled", "mean"),
        "mean_lift_best_single": (
            "mrr_lift_vs_best_single_channel",
            "mean",
        ),
        "mean_structural_to_telemetry_ratio": (
            "mrr_structural_to_telemetry_ratio",
            "mean",
        ),
        "mean_null_adjusted_observability_recovery": (
            "mrr_null_adjusted_observability_recovery",
            "mean",
        ),
        "mean_inverse_observability_gap": (
            "mrr_inverse_observability_gap",
            "mean",
        ),
        "mean_delta_abs": ("mrr_delta_abs", "mean"),
        "recovery_denominator_valid_rate": (
            "mrr_recovery_denominator_valid",
            "mean",
        ),
        "control_lift_gate_rate": ("passes_control_lift_gate", "mean"),
        "structural_observability_gate_rate": (
            "passes_structural_observability_gate",
            "mean",
        ),
        "mean_observable_fraction_incident": (
            "observable_fraction_incident",
            "mean",
        ),
        "mean_top1_causal_distance": ("top1_causal_distance", "mean"),
        "top5_within_2_hops": ("top5_has_within_2_hops", "mean"),
        "top10_within_2_hops": ("top10_has_within_2_hops", "mean"),
    }
    for output_column, (input_column, function) in optional.items():
        if input_column in dataframe.columns:
            aggregation[output_column] = (input_column, function)

    summary = grouped.agg(**aggregation).reset_index()
    return summary.sort_values(
        ["mean_lift_rand", "basin_recall", "top5"],
        ascending=False,
    )

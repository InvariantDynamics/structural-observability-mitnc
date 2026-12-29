from __future__ import annotations

import copy
from dataclasses import replace
import importlib.util
from pathlib import Path
import unittest

import numpy as np
import scipy.sparse as sp

from ps_suite._types import EmbeddingConfig
from ps_suite.embedding import (
    CHART_COMPARISON_METHOD,
    chart_divergence_score,
    embedding_diagnostics,
)
from ps_suite.runner import _ranked_chart_nodes, run_trial
from ps_suite.scenarios import base_structural_observability_config


ROOT = Path(__file__).resolve().parents[2]
VERIFY_SCRIPT = (
    ROOT
    / "experiments"
    / "scripts"
    / "verify_structural_observability_chart_stability.py"
)


def load_verification_script():
    spec = importlib.util.spec_from_file_location(
        "verify_structural_observability_chart_stability",
        VERIFY_SCRIPT,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load chart-stability verification script")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ChartStabilityTests(unittest.TestCase):
    def test_local_distance_strain_is_orthogonal_basis_invariant(self) -> None:
        reference = np.array(
            [
                [0.0, 0.0],
                [1.0, 0.0],
                [0.0, 1.0],
                [1.0, 1.0],
            ]
        )
        current = np.array(
            [
                [0.0, 0.0],
                [0.8, 0.1],
                [-0.1, 1.2],
                [1.1, 0.9],
            ]
        )
        affinity = sp.csr_matrix(
            np.array(
                [
                    [0.0, 1.0, 0.5, 0.0],
                    [1.0, 0.0, 0.0, 0.8],
                    [0.5, 0.0, 0.0, 1.0],
                    [0.0, 0.8, 1.0, 0.0],
                ]
            )
        )
        rotation = np.array([[0.0, -1.0], [1.0, 0.0]])
        reflection = np.array([[1.0, 0.0], [0.0, -1.0]])

        expected = chart_divergence_score(reference, current, affinity)
        transformed = chart_divergence_score(
            reference @ rotation + np.array([7.0, -3.0]),
            current @ reflection + np.array([-11.0, 5.0]),
            affinity,
        )

        np.testing.assert_allclose(expected, transformed, atol=1e-14, rtol=0.0)

    def test_local_distance_strain_preserves_contraction_sign(self) -> None:
        reference = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0]])
        affinity = sp.csr_matrix(np.ones((3, 3)) - np.eye(3))

        contracted = chart_divergence_score(
            reference,
            reference * 0.5,
            affinity,
        )
        expanded = chart_divergence_score(
            reference,
            reference * 2.0,
            affinity,
        )

        self.assertTrue(np.all(contracted > 0.0))
        self.assertTrue(np.all(expanded < 0.0))

    def test_chart_ranking_uses_declared_precision_then_node_id(self) -> None:
        nodes = ["svc_003", "svc_001", "svc_002"]
        scores = np.array([1.0 + 2e-13, 1.0, 0.5])

        self.assertEqual(
            _ranked_chart_nodes(nodes, scores),
            ["svc_001", "svc_003", "svc_002"],
        )

    def test_pca_boundary_degeneracy_is_explicit(self) -> None:
        features = np.vstack([np.eye(3), -np.eye(3)])
        diagnostics = embedding_diagnostics(
            features,
            sp.eye(features.shape[0], format="csr"),
            EmbeddingConfig(method="pca", n_components=2),
        )

        self.assertEqual(diagnostics["boundary_gap_relative"], 0.0)
        self.assertTrue(diagnostics["boundary_degenerate"])

    def test_shared_spectral_operator_abstains_without_basis_noise(self) -> None:
        base = base_structural_observability_config()
        for method in ("laplacian", "diffusion"):
            with self.subTest(method=method):
                config = replace(
                    base,
                    graph=replace(base.graph, n_services=36),
                    tele=replace(base.tele, T=56, t0=18, t1=38),
                    affinity=replace(base.affinity, tele_k=8, topo_k=8),
                    embedding=replace(
                        base.embedding,
                        method=method,
                        n_components=2,
                    ),
                )

                first = run_trial(config, seed_graph=11, seed_telemetry=29)
                second = run_trial(config, seed_graph=11, seed_telemetry=29)

                self.assertEqual(
                    first["chart_evaluation_status"],
                    "not_applicable_shared_operator",
                )
                self.assertFalse(first["chart_rank_claim_bearing"])
                self.assertIsNone(first["chart_true_rank"])
                self.assertEqual(
                    first["mof_record"]["diagnostic_fields"][
                        "chart_divergence"
                    ],
                    [0.0] * config.graph.n_services,
                )
                self.assertEqual(
                    first["mof_record"]["chart_coordinates"],
                    second["mof_record"]["chart_coordinates"],
                )
                self.assertEqual(
                    first["frame_record"]["operator_family"][2]["kind"],
                    CHART_COMPARISON_METHOD,
                )

    def test_reference_projection_excludes_only_raw_coordinates(self) -> None:
        module = load_verification_script()
        report = {
            "suite": "structural_observability_pilot",
            "suite_version": "v4.4.1-chart-stability",
            "base_seed": 202,
            "config_count": 1,
            "n_trials_per_config": 1,
            "overall": {"n_trials": 1},
            "rows": [
                {
                    "chart_evaluation_status": "evaluated",
                    "chart_rank_claim_bearing": True,
                    "chart_true_rank": 1,
                    "mof_record": {
                        "chart_coordinates": [[1.0, 2.0]],
                        "diagnostic_fields": {
                            "chart_divergence": [0.5],
                        },
                    },
                }
            ],
        }
        exclusions = ["mof_record.chart_coordinates"]
        contract = {
            "suite": report["suite"],
            "suite_version": report["suite_version"],
            "base_seed": 202,
            "config_count": 1,
            "n_trials_per_config": 1,
            "expected_overall": {"n_trials": 1},
            "expected_chart": {
                "status_counts": {"evaluated": 1},
                "claim_bearing_rows": 1,
                "null_rank_rows": 0,
                "nonclaiming_nonzero_score_rows": 0,
            },
            "projection": {"excluded_row_paths": exclusions},
            "projected_report_sha256": module.projected_report_sha256(
                report,
                exclusions,
            ),
        }
        coordinate_changed = copy.deepcopy(report)
        coordinate_changed["rows"][0]["mof_record"]["chart_coordinates"] = [
            [-9.0, 4.0]
        ]
        score_changed = copy.deepcopy(report)
        score_changed["rows"][0]["mof_record"]["diagnostic_fields"][
            "chart_divergence"
        ] = [0.7]

        self.assertEqual(module.validate_report(report, contract), [])
        self.assertEqual(
            module.validate_report(coordinate_changed, contract),
            [],
        )
        self.assertTrue(module.validate_report(score_changed, contract))


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import unittest

import pandas as pd

from ps_suite._types import (
    AffinityConfig,
    EmbeddingConfig,
    ExperimentConfig,
    GraphConfig,
    IncidentConfig,
    OperatorConfig,
    TelemetryConfig,
)
from ps_suite.runner import enrich_results, run_trial, summarize
from ps_suite.scenarios import quick_structural_observability_configs


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "experiments" / "scripts" / "run_structural_observability_suite.py"
VERIFY_SCRIPT = (
    ROOT
    / "experiments"
    / "scripts"
    / "verify_structural_observability_freeze.py"
)


def load_suite_script():
    spec = importlib.util.spec_from_file_location(
        "run_structural_observability_suite",
        SCRIPT,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load structural-observability suite script")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_verification_script():
    spec = importlib.util.spec_from_file_location(
        "verify_structural_observability_freeze",
        VERIFY_SCRIPT,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load source-freeze verification script")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class StructuralObservabilityRunnerTests(unittest.TestCase):
    def test_run_trial_preserves_rank_control_and_record_contracts(self) -> None:
        config = ExperimentConfig(
            graph=GraphConfig(
                n_services=36,
                n_domains=4,
                hub_frac=0.08,
                intra_p=0.16,
                inter_p=0.03,
            ),
            tele=TelemetryConfig(
                T=56,
                t0=18,
                t1=38,
                n_metrics=4,
                missing_rate=0.0,
                base_sigma=0.5,
            ),
            incident=IncidentConfig(mode="single_nonhub", root_seed=4),
            affinity=AffinityConfig(
                alpha=0.35,
                tele_k=8,
                topo_k=8,
                topology_mode="reverse",
                symmetrize=False,
            ),
            operator=OperatorConfig(diffusion_t=3),
            embedding=EmbeddingConfig(method="pca", n_components=2),
        )

        row = run_trial(config, seed_graph=11, seed_telemetry=29)

        self.assertEqual(row["incident_mode"], "single_nonhub")
        self.assertEqual(row["embedding"], "pca")
        self.assertEqual(row["topology_mode"], "reverse")
        self.assertFalse(row["symmetrize"])
        self.assertGreaterEqual(row["bd_true_rank"], 1)
        self.assertLessEqual(row["bd_true_rank"], config.graph.n_services)
        for field in (
            "bd_shuf_anom_rank",
            "bd_shuf_tele_rank",
            "bd_time_shuf_rank",
            "topo_only_true_rank",
            "tele_only_true_rank",
            "frame_record",
            "mof_record",
            "ranking_record",
            "calibration_record",
            "shadow_record",
        ):
            self.assertIn(field, row)
        self.assertEqual(row["frame_record"]["alpha"], config.affinity.alpha)
        self.assertEqual(
            row["mof_record"]["frame_metadata"]["frame_id"],
            row["frame_record"]["frame_id"],
        )
        self.assertIn("Delta_abs", row["calibration_record"])
        self.assertIn("denominator_valid", row["calibration_record"])

    def test_enrich_and_summarize_preserve_calibration_columns(self) -> None:
        dataframe = pd.DataFrame(
            [
                {
                    "true_root": "svc_001",
                    "true_in_basin": True,
                    "hit_top1": False,
                    "hit_top3": True,
                    "hit_top5": True,
                    "true_rank": 3,
                    "entropy": 1.2,
                    "bd_true_rank": 3,
                    "ll_true_rank": 8,
                    "chart_true_rank": 5,
                    "deg_true_rank": 10,
                    "rand_true_rank": 14,
                    "bd_shuf_anom_rank": 12,
                    "bd_shuf_tele_rank": 11,
                    "bd_time_shuf_rank": 9,
                    "topo_only_true_rank": 6,
                    "tele_only_true_rank": 4,
                    "observable_fraction_incident": 0.95,
                    "incident_mode": "single_nonhub",
                    "embedding": "pca",
                    "alpha": 0.25,
                    "topology_mode": "reverse",
                    "symmetrize": False,
                    "missing_rate": 0.0,
                    "base_sigma": 0.6,
                    "n_services": 120,
                    "topology": "sbm_hubs",
                }
            ]
        )

        enriched = enrich_results(dataframe)
        self.assertGreater(float(enriched.loc[0, "mrr_lift_vs_random"]), 0.0)
        self.assertAlmostEqual(
            float(enriched.loc[0, "mrr_structural_to_telemetry_ratio"]),
            4.0 / 3.0,
        )
        self.assertTrue(
            bool(enriched.loc[0, "mrr_recovery_denominator_valid"])
        )
        self.assertAlmostEqual(
            float(enriched.loc[0, "mrr_delta_abs"]),
            11.0 / 42.0,
        )
        self.assertAlmostEqual(
            float(enriched.loc[0, "mrr_null_adjusted_observability_recovery"]),
            22.0 / 15.0,
        )

        summary = summarize(dataframe)
        self.assertEqual(int(summary.loc[0, "n"]), 1)
        self.assertAlmostEqual(float(summary.loc[0, "basin_recall"]), 1.0)
        self.assertIn("mean_delta_abs", summary.columns)
        self.assertIn("recovery_denominator_valid_rate", summary.columns)

    def test_invalid_recovery_denominator_preserves_absolute_lift(self) -> None:
        dataframe = pd.DataFrame(
            [
                {
                    "bd_true_rank": 4,
                    "ll_true_rank": 4,
                    "chart_true_rank": 4,
                    "deg_true_rank": 5,
                    "rand_true_rank": 5,
                    "bd_shuf_anom_rank": 6,
                    "bd_shuf_tele_rank": 6,
                    "bd_time_shuf_rank": 6,
                    "topo_only_true_rank": 4,
                    "tele_only_true_rank": 8,
                }
            ]
        )

        enriched = enrich_results(dataframe)

        self.assertFalse(
            bool(enriched.loc[0, "mrr_recovery_denominator_valid"])
        )
        self.assertTrue(
            pd.isna(
                enriched.loc[0, "mrr_null_adjusted_observability_recovery"]
            )
        )
        self.assertTrue(
            pd.isna(enriched.loc[0, "mrr_inverse_observability_gap"])
        )
        self.assertAlmostEqual(float(enriched.loc[0, "mrr_delta_abs"]), 0.05)

    def test_quick_grid_is_bounded_and_contains_reverse_topology(self) -> None:
        configs = quick_structural_observability_configs()

        self.assertGreater(len(configs), 0)
        self.assertLessEqual(
            max(config.graph.n_services for config in configs),
            60,
        )
        self.assertEqual(
            {config.incident.mode for config in configs},
            {"single_nonhub"},
        )
        self.assertIn(0.25, {config.affinity.alpha for config in configs})
        self.assertIn(
            "reverse",
            {config.affinity.topology_mode for config in configs},
        )

    def test_emitted_frame_and_mof_records_validate_against_schemas(self) -> None:
        from jsonschema import Draft202012Validator

        config = quick_structural_observability_configs()[0]
        row = run_trial(config, seed_graph=101, seed_telemetry=106)
        schema_dir = ROOT / "docs" / "library" / "schemas"
        frame_schema = json.loads(
            (schema_dir / "frame_record_v0_2.schema.json").read_text(
                encoding="utf-8"
            )
        )
        mof_schema = json.loads(
            (schema_dir / "mof_record_v0_2.schema.json").read_text(
                encoding="utf-8"
            )
        )

        Draft202012Validator.check_schema(frame_schema)
        Draft202012Validator.check_schema(mof_schema)
        Draft202012Validator(frame_schema).validate(row["frame_record"])
        Draft202012Validator(mof_schema).validate(row["mof_record"])

    def test_suite_config_selection_spans_the_grid(self) -> None:
        module = load_suite_script()

        self.assertEqual(module._select_configs(list(range(10)), 4), [0, 3, 6, 9])
        self.assertEqual(module._select_configs(list(range(3)), 10), [0, 1, 2])

    def test_external_output_paths_are_rendered_without_failure(self) -> None:
        module = load_suite_script()
        external = Path("/tmp/ps3-source-freeze/report.json")

        self.assertEqual(module._display_path(external), str(external))
        self.assertEqual(
            module._display_path(ROOT / "experiments" / "artifacts" / "x.json"),
            "experiments/artifacts/x.json",
        )

    def test_primary_digest_ignores_only_declared_chart_diagnostics(self) -> None:
        module = load_verification_script()
        report = {
            "rows": [
                {
                    "true_rank": 2,
                    "chart_true_rank": 3,
                    "mrr_chart_true_rank": 1.0 / 3.0,
                    "mof_record": {
                        "chart_coordinates": [[1.0, 2.0]],
                        "diagnostic_fields": {
                            "chart_divergence": [4.0],
                            "backward_diffusion": [5.0],
                        },
                    },
                }
            ]
        }
        chart_changed = {
            "rows": [
                {
                    "true_rank": 2,
                    "chart_true_rank": 9,
                    "mrr_chart_true_rank": 1.0 / 9.0,
                    "mof_record": {
                        "chart_coordinates": [[-8.0, 7.0]],
                        "diagnostic_fields": {
                            "chart_divergence": [-6.0],
                            "backward_diffusion": [5.0],
                        },
                    },
                }
            ]
        }
        primary_changed = {
            "rows": [
                {
                    **chart_changed["rows"][0],
                    "true_rank": 4,
                }
            ]
        }

        self.assertEqual(
            module.primary_report_sha256(report),
            module.primary_report_sha256(chart_changed),
        )
        self.assertNotEqual(
            module.primary_report_sha256(report),
            module.primary_report_sha256(primary_changed),
        )


if __name__ == "__main__":
    unittest.main()

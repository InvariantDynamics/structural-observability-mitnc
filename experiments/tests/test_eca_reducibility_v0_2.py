from __future__ import annotations

import copy
import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
from ps_suite.eca_reducibility_benchmark import evolve_eca
from ps_suite.eca_reducibility_benchmark_v0_2 import (
    timing_gain_summary,
    validate_benchmark_package,
    validate_benchmark_report,
    write_benchmark_package,
)
from ps_suite.eca_reducibility_protocol import load_json_object
from ps_suite.eca_reducibility_protocol_v0_2 import (
    AMORTIZATION_QUERY_COUNTS,
    QUERY_IDS,
    RECOGNITION_LIBRARY,
    TIMING_COMPONENTS,
    validate_eca_reducibility_protocol_v0_2,
)
from ps_suite.reducibility import ShortcutTrial

REPO_ROOT = Path(__file__).resolve().parents[2]
PROTOCOL_PATH = (
    REPO_ROOT
    / "projects"
    / "structural-observability-theory"
    / "computational-reducibility"
    / "protocols"
    / "eca-reducibility-benchmark.v0.2.json"
)


class EcaReducibilityProtocolV02Tests(unittest.TestCase):
    def protocol(self) -> dict:
        return load_json_object(PROTOCOL_PATH)

    def test_protocol_is_valid_and_result_free(self) -> None:
        validation = validate_eca_reducibility_protocol_v0_2(self.protocol())

        self.assertTrue(validation["valid"], validation["errors"])
        self.assertFalse(validation["scientific_claim_ready"])
        self.assertEqual(
            validation["protocol_id"],
            "eca_reducibility_benchmark_v0_2",
        )

    def test_protocol_rejects_claim_upgrade_and_result_injection(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["scientific_claim_ready"] = True
        protocol["results"] = [{"shortcut_gain_log": 1.0}]

        validation = validate_eca_reducibility_protocol_v0_2(protocol)

        self.assertFalse(validation["valid"])
        self.assertIn(
            "scientific_claim_ready_must_be_false",
            validation["errors"],
        )
        self.assertIn(
            "protocol_contains_prohibited_result_fields",
            validation["errors"],
        )

    def test_protocol_rejects_posthoc_timing_mutation(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["timing_policy"]["repeat_count"] = 30
        protocol["cost_policy"]["amortization_query_counts"][-1] = 32768

        validation = validate_eca_reducibility_protocol_v0_2(protocol)

        self.assertFalse(validation["valid"])
        self.assertIn("timing_policy_must_be_exact", validation["errors"])
        self.assertIn("cost_policy_must_be_exact", validation["errors"])


class EcaPositiveControlV02Tests(unittest.TestCase):
    def test_rule_204_preserves_nonconstant_states(self) -> None:
        initial = np.asarray(
            [
                [1, 0, 1, 1, 0, 0, 1, 0],
                [0, 1, 0, 0, 1, 1, 0, 1],
            ],
            dtype=np.uint8,
        )

        evolved = evolve_eca(initial, rule=204, steps=128)

        np.testing.assert_array_equal(evolved, initial)
        self.assertGreater(np.unique(evolved, axis=0).shape[0], 1)

    def test_timing_interval_distinguishes_crossover(self) -> None:
        samples = {
            "baseline_execution": [10.0] * 5,
            "baseline_verification": [0.0] * 5,
            "frame_construction": [1.0] * 5,
            "training": [9.0] * 5,
            "shortcut_inference": [1.0] * 5,
            "shortcut_verification": [0.0] * 5,
        }

        before = timing_gain_summary(
            samples,
            evaluation_queries=10,
            amortization_queries=1,
            interval_quantiles=(0.025, 0.975),
            minimum_log_gain=0.0,
        )
        after = timing_gain_summary(
            samples,
            evaluation_queries=10,
            amortization_queries=100,
            interval_quantiles=(0.025, 0.975),
            minimum_log_gain=0.0,
        )

        self.assertFalse(before["interval_positive"])
        self.assertTrue(after["interval_positive"])
        self.assertLess(before["median_log_gain"], 0.0)
        self.assertGreater(after["median_log_gain"], 0.0)

    def test_timing_components_require_matched_repeat_counts(self) -> None:
        samples = {component: [1.0, 1.0, 1.0] for component in TIMING_COMPONENTS}
        samples["training"] = [1.0, 1.0]

        with self.assertRaisesRegex(
            ValueError,
            "equal repeat counts",
        ):
            timing_gain_summary(
                samples,
                evaluation_queries=1,
                amortization_queries=1,
                interval_quantiles=(0.025, 0.975),
                minimum_log_gain=0.0,
            )


class EcaBenchmarkPackageV02Tests(unittest.TestCase):
    def test_benchmark_emits_valid_outside_git_package(self) -> None:
        protocol = load_json_object(PROTOCOL_PATH)
        with tempfile.TemporaryDirectory() as temporary:
            output_dir = Path(temporary) / "eca-benchmark-v0-2"

            write_benchmark_package(
                protocol_path=PROTOCOL_PATH,
                output_dir=output_dir,
                repo_root=REPO_ROOT,
            )

            self.assertEqual(
                {path.name for path in output_dir.iterdir()},
                {
                    "benchmark_report.json",
                    "validation.json",
                    "summary.md",
                    "manifest.json",
                },
            )
            package_validation = validate_benchmark_package(
                output_dir,
                protocol=protocol,
            )
            self.assertTrue(
                package_validation["valid"],
                package_validation["errors"],
            )
            report = json.loads(
                (output_dir / "benchmark_report.json").read_text(encoding="utf-8")
            )
            expected_conditions = len(RECOGNITION_LIBRARY) * len(QUERY_IDS)
            expected_trials = expected_conditions * len(AMORTIZATION_QUERY_COUNTS)
            self.assertEqual(
                report["result_summary"]["trial_count"],
                expected_trials,
            )
            self.assertEqual(
                len(report["timing_profiles"]),
                expected_conditions,
            )
            self.assertEqual(
                len(report["operation_count_diagnostics"]),
                expected_conditions,
            )
            self.assertIsInstance(
                report["calibration_gate"]["passed"],
                bool,
            )
            self.assertFalse(report["scientific_claim_ready"])
            self.assertFalse(
                report["evidence_boundary"]["general_irreducibility_claim_authorized"]
            )
            self.assertFalse(
                report["evidence_boundary"]["neural_geometry_validation_authorized"]
            )
            emitted_keys = self._iter_keys(report)
            self.assertNotIn("initial_states", emitted_keys)
            self.assertNotIn("observed_states", emitted_keys)
            for result in report["results"]:
                trial = ShortcutTrial.from_record(result["trial"])
                self.assertEqual(result["assessment"], trial.assess().value)

    def test_report_validator_rejects_claim_upgrade(self) -> None:
        protocol = load_json_object(PROTOCOL_PATH)
        with tempfile.TemporaryDirectory() as temporary:
            output_dir = Path(temporary) / "eca-benchmark-v0-2"
            write_benchmark_package(
                protocol_path=PROTOCOL_PATH,
                output_dir=output_dir,
                repo_root=REPO_ROOT,
            )
            report = load_json_object(output_dir / "benchmark_report.json")
            report["scientific_claim_ready"] = True

            validation = validate_benchmark_report(
                report,
                protocol=protocol,
            )

            self.assertFalse(validation["valid"])
            self.assertIn(
                "report_scientific_claim_ready_must_be_false",
                validation["errors"],
            )

    def test_benchmark_refuses_output_inside_repository(self) -> None:
        with self.assertRaisesRegex(
            RuntimeError,
            "refuse to write generated artifacts inside repo",
        ):
            write_benchmark_package(
                protocol_path=PROTOCOL_PATH,
                output_dir=REPO_ROOT / "artifacts" / "forbidden-v0-2",
                repo_root=REPO_ROOT,
            )

    def _iter_keys(self, value: object) -> set[str]:
        keys: set[str] = set()
        if isinstance(value, dict):
            for key, child in value.items():
                keys.add(str(key))
                keys.update(self._iter_keys(child))
        elif isinstance(value, list):
            for child in value:
                keys.update(self._iter_keys(child))
        return keys


if __name__ == "__main__":
    unittest.main()

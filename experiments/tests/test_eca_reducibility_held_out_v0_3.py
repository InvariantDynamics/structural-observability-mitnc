from __future__ import annotations

import copy
import math
import tempfile
import unittest
from pathlib import Path

import numpy as np
from ps_suite.eca_reducibility_calibration_v0_3 import (
    timing_gain_summary,
    write_calibration_package,
)
from ps_suite.eca_reducibility_held_out_v0_3 import (
    AUTHORIZATION_PHRASE,
    HELD_OUT_ROLES,
    assess_admission_gate,
    build_held_out_report,
    evaluate_realized_role,
    validate_held_out_package,
    validate_held_out_report,
    write_held_out_package,
    write_held_out_package_from_report,
)
from ps_suite.eca_reducibility_lineage_v0_3 import write_lineage_package
from ps_suite.eca_reducibility_protocol import load_json_object

REPO_ROOT = Path(__file__).resolve().parents[2]
PROTOCOL_PATH = (
    REPO_ROOT
    / "projects"
    / "structural-observability-theory"
    / "computational-reducibility"
    / "protocols"
    / "eca-reducibility-benchmark.v0.3.json"
)


class EcaReducibilityHeldOutV03Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temporary_directory = tempfile.TemporaryDirectory()
        root = Path(cls.temporary_directory.name)
        cls.lineage_dir = root / "lineage"
        cls.calibration_dir = root / "calibration"
        write_lineage_package(
            protocol_path=PROTOCOL_PATH,
            output_dir=cls.lineage_dir,
            repo_root=REPO_ROOT,
        )
        write_calibration_package(
            protocol_path=PROTOCOL_PATH,
            lineage_dir=cls.lineage_dir,
            output_dir=cls.calibration_dir,
            repo_root=REPO_ROOT,
        )
        cls.protocol = load_json_object(PROTOCOL_PATH)
        cls.generator = load_json_object(
            cls.calibration_dir / "generator_validation.json"
        )
        cls.analysis = load_json_object(cls.calibration_dir / "analysis_spec.json")
        cls.calibration = load_json_object(
            cls.calibration_dir / "calibration_lock.json"
        )
        cls.fixtures = [cls._synthetic_fixture(role) for role in HELD_OUT_ROLES]
        cls.roles = [
            cls._synthetic_role(role, fixture)
            for role, fixture in zip(HELD_OUT_ROLES, cls.fixtures, strict=True)
        ]
        cls.report = build_held_out_report(
            cls.protocol,
            generator_validation=cls.generator,
            analysis_spec=cls.analysis,
            calibration_lock=cls.calibration,
            fixtures=cls.fixtures,
            role_results=cls.roles,
        )

    @classmethod
    def tearDownClass(cls) -> None:
        cls.temporary_directory.cleanup()

    @classmethod
    def _synthetic_fixture(cls, role: str) -> dict:
        spec = next(
            item
            for item in cls.protocol["split_policy"]["roles"]
            if item["role"] == role
        )
        return {
            "split_role": role,
            "latent_instance_id_prefix": spec["latent_instance_id_prefix"],
            "seeds": {
                namespace: list(values) for namespace, values in spec["seeds"].items()
            },
            "instance_count": 128,
            "width": 521,
            "latent_state_digest": "a" * 64,
            "realized_system_initial_state_digest": "b" * 64,
            "binary": True,
            "raw_states_written": False,
        }

    @classmethod
    def _synthetic_role(cls, role: str, fixture: dict) -> dict:
        horizons = []
        for horizon in (32, 64, 128, 256):
            samples = []
            for index in range(51):
                baseline = 2.0 + index * 1e-6
                shortcut = 1.0 + index * 1e-6
                samples.append(
                    {
                        "repeat_index": index,
                        "order": (
                            "baseline_then_shortcut"
                            if index % 2 == 0
                            else "shortcut_then_baseline"
                        ),
                        "baseline_seconds": baseline,
                        "shortcut_seconds": shortcut,
                        "paired_log_gain": math.log(baseline / shortcut),
                        "baseline_exact": True,
                        "shortcut_exact": True,
                    }
                )
            profile = {
                "horizon": horizon,
                "clock": "perf_counter",
                "warmup_runs": 5,
                "repeat_count": 51,
                "aggregation": "median",
                "paired_order": "alternating_by_repeat",
                "scoring_target_materialization": (
                    "once_before_warmup_outside_timed_algorithms"
                ),
                "verification_included_in_each_timed_algorithm": True,
                "warmup_all_exact": True,
                "samples": samples,
                "gain_summary": timing_gain_summary(
                    [sample["baseline_seconds"] for sample in samples],
                    [sample["shortcut_seconds"] for sample in samples],
                    interval_quantiles=(0.025, 0.975),
                    minimum_log_gain=0.0,
                ),
            }
            rejected = {
                "prediction_digest": "c" * 64,
                "cell_error_by_instance": [1.0 / 521.0] * 128,
                "cell_error": 1.0 / 521.0,
                "exact": False,
            }
            horizons.append(
                {
                    "horizon": horizon,
                    "target_digest": "d" * 64,
                    "candidate_prediction_digest": "d" * 64,
                    "candidate_cell_error_by_instance": [0.0] * 128,
                    "candidate_cell_error": 0.0,
                    "candidate_exact": True,
                    "controls": {
                        "single_shift_ablation": copy.deepcopy(rejected),
                        "permuted_frame": copy.deepcopy(rejected),
                        "independent_bernoulli_no_geometry": copy.deepcopy(rejected),
                    },
                    "guardrail_rules": {
                        "30": copy.deepcopy(rejected),
                        "110": copy.deepcopy(rejected),
                    },
                    "timing_profile": profile,
                    "operation_count_diagnostic": {
                        "horizon": horizon,
                        "instance_count": 128,
                        "baseline_cell_updates": 521 * horizon * 128,
                        "shortcut_shifted_cells": 2 * 521 * 128,
                        "shortcut_xor_cells": 521 * 128,
                        "cross_operation_scalarization": "forbidden",
                        "atlas_eligible": False,
                    },
                }
            )
        return {
            "fixture_binding": fixture,
            "split_role": role,
            "instance_count": 128,
            "horizons": horizons,
        }

    def test_authorization_fails_before_fixture_access(self) -> None:
        called = False

        def sentinel_factory(protocol: dict, role: str) -> dict:
            nonlocal called
            called = True
            raise AssertionError("fixture factory must not be called")

        with (
            tempfile.TemporaryDirectory() as temp,
            self.assertRaises(PermissionError),
        ):
            write_held_out_package(
                protocol_path=PROTOCOL_PATH,
                calibration_dir=Path(temp) / "missing-calibration",
                output_dir=Path(temp) / "output",
                repo_root=REPO_ROOT,
                authorization="not-authorized",
                fixture_factory=sentinel_factory,
            )
        self.assertFalse(called)
        self.assertNotEqual(AUTHORIZATION_PHRASE, "not-authorized")

    def test_training_seed_rehearsal_exercises_candidate_without_heldout_factory(
        self,
    ) -> None:
        realized = np.random.default_rng(61001).integers(
            0,
            2,
            size=(4, 521),
            dtype=np.uint8,
        )
        timing_policy = {
            **self.protocol["timing_policy"],
            "warmup_runs": 0,
            "repeat_count": 3,
        }

        result = evaluate_realized_role(
            realized,
            split_role="METRIC_TRAINING_REHEARSAL",
            control_seeds=[61301],
            seed_slices=[(0, 4)],
            timing_policy=timing_policy,
        )

        self.assertEqual(result["split_role"], "METRIC_TRAINING_REHEARSAL")
        self.assertTrue(all(item["candidate_exact"] for item in result["horizons"]))
        self.assertEqual(
            [item["horizon"] for item in result["horizons"]],
            [32, 64, 128, 256],
        )

    def test_all_pass_gate_requires_two_independent_roles(self) -> None:
        gate = assess_admission_gate(self.roles, lineage_valid=True)

        self.assertTrue(gate["passed"])
        self.assertTrue(gate["replication_exact"])
        self.assertEqual(
            gate["roles"]["PRIMARY_EVALUATION"]["longest_adjacent_positive_timing_run"],
            4,
        )
        self.assertEqual(
            gate["roles"]["REPLICATION"]["longest_adjacent_positive_timing_run"],
            4,
        )

    def test_nonadjacent_timing_successes_fail_closed(self) -> None:
        roles = copy.deepcopy(self.roles)
        for index in (1, 3):
            roles[0]["horizons"][index]["timing_profile"]["gain_summary"][
                "interval_positive"
            ] = False

        gate = assess_admission_gate(roles, lineage_valid=True)

        self.assertFalse(gate["passed"])
        self.assertEqual(
            gate["roles"]["PRIMARY_EVALUATION"]["longest_adjacent_positive_timing_run"],
            1,
        )
        self.assertEqual(
            gate["failure_action"],
            "preserve_failure_and_stop_without_posthoc_protocol_widening",
        )

    def test_control_or_replication_failure_blocks_atlas(self) -> None:
        roles = copy.deepcopy(self.roles)
        roles[1]["horizons"][0]["candidate_exact"] = False
        gate = assess_admission_gate(roles, lineage_valid=True)
        self.assertFalse(gate["passed"])
        self.assertFalse(gate["replication_exact"])

        roles = copy.deepcopy(self.roles)
        roles[0]["horizons"][0]["controls"]["permuted_frame"]["exact"] = True
        gate = assess_admission_gate(roles, lineage_valid=True)
        self.assertFalse(gate["passed"])

    def test_synthetic_report_round_trips_through_typed_trials(self) -> None:
        validation = validate_held_out_report(
            self.report,
            protocol=self.protocol,
            generator_validation=self.generator,
            analysis_spec=self.analysis,
            calibration_lock=self.calibration,
        )

        self.assertTrue(validation["valid"], validation["errors"])
        self.assertTrue(validation["bounded_gate_passed"])
        self.assertEqual(len(self.report["trials"]), 8)
        self.assertEqual(
            {record["assessment"] for record in self.report["trials"]},
            {"supported_reducibility"},
        )
        self.assertEqual(len(self.report["atlas_entries"]), 4)
        self.assertFalse(self.report["scientific_claim_ready"])

    def test_synthetic_report_exercises_exact_package_writer_and_readback(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "held-out-package"
            write_held_out_package_from_report(
                protocol=self.protocol,
                calibration_dir=self.calibration_dir,
                output_dir=output,
                repo_root=REPO_ROOT,
                report=self.report,
            )

            validation = validate_held_out_package(
                output,
                protocol=self.protocol,
            )

            self.assertTrue(validation["valid"], validation["errors"])
            self.assertEqual(
                sorted(path.name for path in output.iterdir()),
                sorted(
                    [
                        "generator_validation.json",
                        "analysis_spec.json",
                        "calibration_lock.json",
                        "held_out_report.json",
                        "validation.json",
                        "summary.md",
                        "manifest.json",
                    ]
                ),
            )

    def test_report_rejects_lineage_raw_state_and_claim_mutations(self) -> None:
        mutated = copy.deepcopy(self.report)
        mutated["calibration_lock_binding"]["calibration_lock_id"] = "drift"
        validation = validate_held_out_report(
            mutated,
            protocol=self.protocol,
            generator_validation=self.generator,
            analysis_spec=self.analysis,
            calibration_lock=self.calibration,
        )
        self.assertFalse(validation["valid"])
        self.assertIn("calibration_lock_binding_mismatch", validation["errors"])

        mutated = copy.deepcopy(self.report)
        mutated["raw_payload"] = [[0, 1]]
        validation = validate_held_out_report(
            mutated,
            protocol=self.protocol,
            generator_validation=self.generator,
            analysis_spec=self.analysis,
            calibration_lock=self.calibration,
        )
        self.assertFalse(validation["valid"])
        self.assertIn(
            "report_contains_prohibited_raw_state_field", validation["errors"]
        )

        mutated = copy.deepcopy(self.report)
        mutated["scientific_claim_ready"] = True
        validation = validate_held_out_report(
            mutated,
            protocol=self.protocol,
            generator_validation=self.generator,
            analysis_spec=self.analysis,
            calibration_lock=self.calibration,
        )
        self.assertFalse(validation["valid"])
        self.assertIn("scientific_claim_ready_must_remain_false", validation["errors"])


if __name__ == "__main__":
    unittest.main()

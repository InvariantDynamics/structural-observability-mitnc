from __future__ import annotations

import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from ps_suite.eca_reducibility_calibration_v0_3 import (
    EXPECTED_PACKAGE_FILES,
    timing_gain_summary,
    validate_calibration_lock,
    validate_calibration_package,
    write_calibration_package,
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


class EcaReducibilityCalibrationV03Tests(unittest.TestCase):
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

    @classmethod
    def tearDownClass(cls) -> None:
        cls.temporary_directory.cleanup()

    def assert_calibration_invalid(
        self,
        artifact: dict,
        expected_error: str,
    ) -> None:
        validation = validate_calibration_lock(
            artifact,
            protocol=self.protocol,
            generator_validation=self.generator,
            analysis_spec=self.analysis,
        )
        self.assertFalse(validation["valid"])
        self.assertIn(expected_error, validation["errors"])
        self.assertFalse(validation["primary_evaluation_authorized"])
        self.assertFalse(validation["replication_authorized"])
        self.assertFalse(validation["scientific_claim_ready"])

    def test_calibration_lock_is_valid_and_calibration_only(self) -> None:
        validation = validate_calibration_lock(
            self.calibration,
            protocol=self.protocol,
            generator_validation=self.generator,
            analysis_spec=self.analysis,
        )

        self.assertTrue(validation["valid"], validation["errors"])
        self.assertTrue(validation["calibration_payload_read"])
        self.assertEqual(
            self.calibration["access_audit"]["roles_read_for_measurement"],
            ["CALIBRATION"],
        )
        self.assertFalse(
            self.calibration["access_audit"]["primary_evaluation_payload_read"]
        )
        self.assertFalse(self.calibration["access_audit"]["replication_payload_read"])

    def test_calibration_fixture_uses_only_frozen_calibration_seeds(self) -> None:
        fixture = self.calibration["calibration_fixture"]

        self.assertEqual(fixture["split_role"], "CALIBRATION")
        self.assertEqual(
            fixture["seeds"],
            {
                "latent_generation": [62001, 62002],
                "observation_noise": [62101, 62102],
                "missingness": [62201, 62202],
                "control_transform": [62301, 62302],
            },
        )
        self.assertEqual(fixture["instance_count"], 128)
        self.assertEqual(fixture["width"], 521)
        self.assertFalse(fixture["raw_states_written"])

    def test_timing_profiles_preserve_raw_pairs_and_exact_fidelity(self) -> None:
        self.assertEqual(
            [profile["horizon"] for profile in self.calibration["timing_profiles"]],
            [32, 64, 128, 256],
        )
        for profile in self.calibration["timing_profiles"]:
            self.assertEqual(profile["warmup_runs"], 5)
            self.assertEqual(profile["repeat_count"], 51)
            self.assertTrue(profile["warmup_all_exact"])
            self.assertEqual(len(profile["samples"]), 51)
            for index, sample in enumerate(profile["samples"]):
                self.assertEqual(sample["repeat_index"], index)
                self.assertEqual(
                    sample["order"],
                    (
                        "baseline_then_shortcut"
                        if index % 2 == 0
                        else "shortcut_then_baseline"
                    ),
                )
                self.assertTrue(sample["baseline_exact"])
                self.assertTrue(sample["shortcut_exact"])

    def test_calibration_binds_the_frozen_lineage(self) -> None:
        self.assertEqual(
            self.calibration["generator_validation_binding"]["generator_validation_id"],
            self.generator["artifact_id"],
        )
        self.assertEqual(
            self.calibration["analysis_spec_binding"]["analysis_spec_id"],
            self.analysis["artifact_id"],
        )
        self.assertEqual(
            self.calibration["timing_plan_binding"],
            self.analysis["timing_plan"],
        )
        self.assertEqual(
            self.calibration["cost_plan_binding"],
            self.analysis["cost_plan"],
        )

    def test_no_tuning_and_held_out_stop_are_explicit(self) -> None:
        self.assertEqual(
            self.calibration["no_tuning_lock"]["frozen_parameter_changes"],
            [],
        )
        self.assertTrue(
            self.calibration["next_stage_gate"][
                "lineage_complete_through_calibration_lock"
            ]
        )
        self.assertTrue(
            self.calibration["next_stage_gate"][
                "held_out_execution_requires_separate_authorization"
            ]
        )
        self.assertFalse(
            self.calibration["next_stage_gate"]["primary_evaluation_authorized"]
        )
        self.assertFalse(self.calibration["next_stage_gate"]["replication_authorized"])

    def test_timing_gain_summary_distinguishes_interval_sign(self) -> None:
        positive = timing_gain_summary(
            [4.0, 4.2, 3.8, 4.1, 4.0],
            [1.0, 1.1, 0.9, 1.0, 1.0],
            interval_quantiles=(0.025, 0.975),
            minimum_log_gain=0.0,
        )
        negative = timing_gain_summary(
            [1.0, 1.1, 0.9, 1.0, 1.0],
            [2.0, 2.1, 1.9, 2.0, 2.0],
            interval_quantiles=(0.025, 0.975),
            minimum_log_gain=0.0,
        )

        self.assertTrue(positive["interval_positive"])
        self.assertFalse(negative["interval_positive"])

    def test_rejects_lineage_binding_mutation(self) -> None:
        artifact = copy.deepcopy(self.calibration)
        artifact["analysis_spec_binding"]["analysis_spec_canonical_sha256"] = "0" * 64

        self.assert_calibration_invalid(
            artifact,
            "analysis_spec_binding_mismatch",
        )

    def test_rejects_measurement_role_mutation(self) -> None:
        artifact = copy.deepcopy(self.calibration)
        artifact["access_audit"]["roles_read_for_measurement"].append(
            "PRIMARY_EVALUATION"
        )

        self.assert_calibration_invalid(
            artifact,
            "calibration_access_boundary_mismatch",
        )

    def test_rejects_primary_or_replication_seed_injection(self) -> None:
        artifact = copy.deepcopy(self.calibration)
        artifact["calibration_fixture"]["seeds"]["latent_generation"][0] = 63001

        self.assert_calibration_invalid(
            artifact,
            "calibration_contains_primary_or_replication_seed",
        )

    def test_rejects_paired_order_mutation(self) -> None:
        artifact = copy.deepcopy(self.calibration)
        artifact["timing_profiles"][0]["samples"][1]["order"] = "baseline_then_shortcut"

        self.assert_calibration_invalid(
            artifact,
            "timing_sample_semantics_mismatch:32",
        )

    def test_rejects_timing_arithmetic_mutation(self) -> None:
        artifact = copy.deepcopy(self.calibration)
        artifact["timing_profiles"][0]["samples"][0]["paired_log_gain"] += 1.0

        self.assert_calibration_invalid(
            artifact,
            "timing_sample_arithmetic_mismatch:32",
        )

    def test_rejects_postcalibration_tuning(self) -> None:
        artifact = copy.deepcopy(self.calibration)
        artifact["no_tuning_lock"]["horizons_changed"] = True

        self.assert_calibration_invalid(
            artifact,
            "no_tuning_lock_mismatch",
        )

    def test_rejects_claim_or_held_out_authority_upgrade(self) -> None:
        artifact = copy.deepcopy(self.calibration)
        artifact["scientific_claim_ready"] = True
        artifact["next_stage_gate"]["primary_evaluation_authorized"] = True

        validation = validate_calibration_lock(
            artifact,
            protocol=self.protocol,
            generator_validation=self.generator,
            analysis_spec=self.analysis,
        )

        self.assertFalse(validation["valid"])
        self.assertIn(
            "calibration_claim_boundary_mismatch",
            validation["errors"],
        )
        self.assertIn(
            "held_out_execution_must_remain_unauthorized",
            validation["errors"],
        )

    def test_rejects_held_out_result_injection(self) -> None:
        artifact = copy.deepcopy(self.calibration)
        artifact["primary_results"] = [{"cell_error": 0.0}]

        self.assert_calibration_invalid(
            artifact,
            "calibration_contains_prohibited_held_out_results:primary_results",
        )

    def test_rejects_raw_state_injection(self) -> None:
        artifact = copy.deepcopy(self.calibration)
        artifact["timing_profiles"][0]["samples"][0]["raw_payload"] = [[0, 1]]

        self.assert_calibration_invalid(
            artifact,
            "calibration_contains_prohibited_raw_state_fields:raw_payload",
        )

    def test_package_is_exact_and_valid(self) -> None:
        self.assertEqual(
            tuple(sorted(path.name for path in self.calibration_dir.iterdir())),
            EXPECTED_PACKAGE_FILES,
        )
        validation = validate_calibration_package(
            self.calibration_dir,
            protocol=self.protocol,
        )
        self.assertTrue(validation["valid"], validation["errors"])

    def test_rejects_manifest_tampering(self) -> None:
        destination = Path(self.temporary_directory.name) / "tampered"
        shutil.copytree(self.calibration_dir, destination)
        manifest_path = destination / "manifest.json"
        manifest = load_json_object(manifest_path)
        manifest["primary_evaluation_authorized"] = True
        manifest_path.write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

        validation = validate_calibration_package(
            destination,
            protocol=self.protocol,
        )

        self.assertFalse(validation["valid"])
        self.assertIn(
            "calibration_manifest_claim_boundary_mismatch",
            validation["errors"],
        )

    def test_refuses_generated_lineage_inside_repo(self) -> None:
        with (
            tempfile.TemporaryDirectory() as temporary_directory,
            self.assertRaisesRegex(
                RuntimeError,
                "refuse to write generated artifacts inside repo",
            ),
        ):
            write_calibration_package(
                protocol_path=PROTOCOL_PATH,
                lineage_dir=REPO_ROOT / "artifacts" / "forbidden-lineage",
                output_dir=Path(temporary_directory) / "output",
                repo_root=REPO_ROOT,
            )

    def test_refuses_output_inside_repo(self) -> None:
        with self.assertRaisesRegex(
            RuntimeError,
            "refuse to write generated artifacts inside repo",
        ):
            write_calibration_package(
                protocol_path=PROTOCOL_PATH,
                lineage_dir=self.lineage_dir,
                output_dir=REPO_ROOT / "artifacts" / "forbidden-calibration",
                repo_root=REPO_ROOT,
            )

    def test_refuses_nonempty_output_directory(self) -> None:
        destination = Path(self.temporary_directory.name) / "nonempty"
        destination.mkdir()
        (destination / "preserve.txt").write_text(
            "preserve",
            encoding="utf-8",
        )

        with self.assertRaisesRegex(
            RuntimeError,
            "output directory must be absent or empty",
        ):
            write_calibration_package(
                protocol_path=PROTOCOL_PATH,
                lineage_dir=self.lineage_dir,
                output_dir=destination,
                repo_root=REPO_ROOT,
            )


if __name__ == "__main__":
    unittest.main()

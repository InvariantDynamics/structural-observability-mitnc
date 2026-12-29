from __future__ import annotations

import copy
import json
import tempfile
import unittest
from pathlib import Path

from ps_suite.eca_reducibility_lineage_v0_3 import (
    EXPECTED_PACKAGE_FILES,
    build_analysis_spec,
    build_generator_validation,
    validate_analysis_spec,
    validate_generator_validation,
    validate_lineage_package,
    write_lineage_package,
)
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


class EcaReducibilityLineageV03Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.protocol = load_json_object(PROTOCOL_PATH)
        cls.generator = build_generator_validation(cls.protocol)
        cls.analysis = build_analysis_spec(
            cls.protocol,
            generator_validation=cls.generator,
        )

    def assert_generator_invalid(
        self,
        artifact: dict,
        expected_error: str,
    ) -> None:
        validation = validate_generator_validation(
            artifact,
            protocol=self.protocol,
        )
        self.assertFalse(validation["valid"])
        self.assertIn(expected_error, validation["errors"])
        self.assertFalse(validation["scientific_claim_ready"])
        self.assertFalse(validation["held_out_execution_authorized"])

    def assert_analysis_invalid(
        self,
        artifact: dict,
        expected_error: str,
    ) -> None:
        validation = validate_analysis_spec(
            artifact,
            protocol=self.protocol,
            generator_validation=self.generator,
        )
        self.assertFalse(validation["valid"])
        self.assertIn(expected_error, validation["errors"])
        self.assertFalse(validation["scientific_claim_ready"])
        self.assertFalse(validation["held_out_execution_authorized"])

    def test_generator_is_training_only_and_exact_at_every_horizon(self) -> None:
        validation = validate_generator_validation(
            self.generator,
            protocol=self.protocol,
        )

        self.assertTrue(validation["valid"], validation["errors"])
        self.assertEqual(
            self.generator["access_audit"]["roles_read"],
            ["METRIC_TRAINING"],
        )
        self.assertFalse(self.generator["access_audit"]["calibration_payload_read"])
        self.assertFalse(
            self.generator["access_audit"]["primary_evaluation_payload_read"]
        )
        self.assertFalse(self.generator["access_audit"]["replication_payload_read"])
        self.assertTrue(
            all(
                check["all_training_instances_exact"]
                for check in self.generator["algebraic_identity_checks"]
            )
        )
        self.assertEqual(
            {check["horizon"] for check in self.generator["algebraic_identity_checks"]},
            {32, 64, 128, 256},
        )

    def test_generator_emits_digests_not_raw_states(self) -> None:
        def keys(value: object) -> set[str]:
            observed: set[str] = set()
            if isinstance(value, dict):
                for key, child in value.items():
                    observed.add(str(key))
                    observed.update(keys(child))
            elif isinstance(value, list):
                for child in value:
                    observed.update(keys(child))
            return observed

        self.assertTrue(
            {
                "initial_states",
                "latent_states",
                "realized_states",
                "future_states",
                "raw_payload",
            }.isdisjoint(keys(self.generator))
        )
        self.assertEqual(
            {
                seed
                for record in self.generator["semantic_records"]
                for seed in record["seeds"].values()
            },
            {
                61001,
                61002,
                61101,
                61102,
                61201,
                61202,
                61301,
                61302,
            },
        )

    def test_analysis_spec_binds_generator_and_stops_before_calibration(self) -> None:
        validation = validate_analysis_spec(
            self.analysis,
            protocol=self.protocol,
            generator_validation=self.generator,
        )

        self.assertTrue(validation["valid"], validation["errors"])
        self.assertEqual(
            self.analysis["generator_validation_binding"]["generator_validation_id"],
            self.generator["artifact_id"],
        )
        self.assertTrue(
            self.analysis["next_stage_gate"][
                "calibration_lock_generation_eligible_after_validation"
            ]
        )
        self.assertFalse(self.analysis["access_audit"]["calibration_payload_read"])
        self.assertFalse(
            self.analysis["next_stage_gate"]["primary_evaluation_authorized"]
        )
        self.assertFalse(self.analysis["next_stage_gate"]["replication_authorized"])

    def test_rejects_generator_protocol_binding_mutation(self) -> None:
        artifact = copy.deepcopy(self.generator)
        artifact["protocol_binding"]["protocol_canonical_sha256"] = "0" * 64

        self.assert_generator_invalid(
            artifact,
            "generator_validation_does_not_match_frozen_reconstruction",
        )

    def test_rejects_generator_access_boundary_mutation(self) -> None:
        artifact = copy.deepcopy(self.generator)
        artifact["access_audit"]["roles_read"].append("CALIBRATION")
        artifact["access_audit"]["calibration_payload_read"] = True

        self.assert_generator_invalid(
            artifact,
            "generator_access_boundary_must_be_training_only",
        )

    def test_rejects_raw_state_injection(self) -> None:
        artifact = copy.deepcopy(self.generator)
        artifact["raw_payload"] = [[0, 1]]

        self.assert_generator_invalid(
            artifact,
            "raw_state_payload_key_present:raw_payload",
        )

    def test_rejects_failed_rule90_identity_check(self) -> None:
        artifact = copy.deepcopy(self.generator)
        artifact["algebraic_identity_checks"][0]["all_training_instances_exact"] = False

        self.assert_generator_invalid(
            artifact,
            "rule90_training_identity_must_pass",
        )

    def test_rejects_failed_control_constructor_check(self) -> None:
        artifact = copy.deepcopy(self.generator)
        artifact["control_constructor_checks"]["same_realized_state_source"] = False

        self.assert_generator_invalid(
            artifact,
            "control_constructor_checks_must_pass",
        )

    def test_rejects_posthoc_timing_rule_change(self) -> None:
        artifact = copy.deepcopy(self.analysis)
        artifact["decision_rules"]["minimum_adjacent_positive_timing_horizons"] = 2

        self.assert_analysis_invalid(
            artifact,
            "analysis_spec_does_not_match_frozen_reconstruction",
        )

    def test_rejects_result_injection_into_analysis_spec(self) -> None:
        artifact = copy.deepcopy(self.analysis)
        artifact["calibration_results"] = [{"shortcut_gain_log": 1.0}]

        validation = validate_analysis_spec(
            artifact,
            protocol=self.protocol,
            generator_validation=self.generator,
        )

        self.assertFalse(validation["valid"])
        self.assertIn(
            "analysis_spec_contains_prohibited_results",
            validation["errors"],
        )

    def test_writes_exact_valid_package_outside_git(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "report"
            write_lineage_package(
                protocol_path=PROTOCOL_PATH,
                output_dir=output,
                repo_root=REPO_ROOT,
            )

            self.assertEqual(
                tuple(sorted(path.name for path in output.iterdir())),
                EXPECTED_PACKAGE_FILES,
            )
            validation = validate_lineage_package(
                output,
                protocol=self.protocol,
            )
            self.assertTrue(validation["valid"], validation["errors"])
            stored_validation = load_json_object(output / "validation.json")
            self.assertTrue(stored_validation["calibration_lock_generation_eligible"])
            self.assertFalse(stored_validation["calibration_payload_read"])

    def test_rejects_manifest_tampering(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "report"
            write_lineage_package(
                protocol_path=PROTOCOL_PATH,
                output_dir=output,
                repo_root=REPO_ROOT,
            )
            manifest_path = output / "manifest.json"
            manifest = load_json_object(manifest_path)
            manifest["scientific_claim_ready"] = True
            manifest_path.write_text(
                json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )

            validation = validate_lineage_package(
                output,
                protocol=self.protocol,
            )

            self.assertFalse(validation["valid"])
            self.assertIn(
                "manifest_claim_boundary_mismatch",
                validation["errors"],
            )

    def test_refuses_output_inside_repo(self) -> None:
        with self.assertRaisesRegex(
            RuntimeError,
            "refuse to write generated artifacts inside repo",
        ):
            write_lineage_package(
                protocol_path=PROTOCOL_PATH,
                output_dir=REPO_ROOT / "artifacts" / "forbidden-v0-3-lineage",
                repo_root=REPO_ROOT,
            )

    def test_refuses_nonempty_output_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "report"
            output.mkdir()
            (output / "existing.txt").write_text("preserve", encoding="utf-8")

            with self.assertRaisesRegex(
                RuntimeError,
                "output directory must be absent or empty",
            ):
                write_lineage_package(
                    protocol_path=PROTOCOL_PATH,
                    output_dir=output,
                    repo_root=REPO_ROOT,
                )


if __name__ == "__main__":
    unittest.main()

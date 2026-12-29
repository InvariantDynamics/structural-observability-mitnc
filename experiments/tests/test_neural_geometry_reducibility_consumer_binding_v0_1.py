from __future__ import annotations

import copy
import unittest
from pathlib import Path

from ps_suite.eca_reducibility_protocol import load_json_object
from ps_suite.neural_geometry_reducibility_consumer_binding_v0_1 import (
    BINDING_CANONICAL_SHA256,
    build_metadata_roster,
    validate_neural_geometry_reducibility_consumer_binding_v0_1,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
MODULE_ROOT = (
    REPO_ROOT
    / "projects"
    / "structural-observability-theory"
    / "computational-reducibility"
)
BINDING_PATH = (
    MODULE_ROOT
    / "protocols"
    / "neural-geometry-reducibility-consumer-binding.v0.1.json"
)
BRIDGE_PATH = (
    MODULE_ROOT / "protocols" / "neural-geometry-reducibility-bridge.v0.1.json"
)


class NeuralGeometryReducibilityConsumerBindingV01Tests(unittest.TestCase):
    def binding(self) -> dict:
        return load_json_object(BINDING_PATH)

    def bridge(self) -> dict:
        return load_json_object(BRIDGE_PATH)

    def validate(self, binding: dict, bridge: dict | None = None) -> dict:
        return validate_neural_geometry_reducibility_consumer_binding_v0_1(
            binding,
            self.bridge() if bridge is None else bridge,
        )

    def assert_invalid(self, binding: dict, error: str) -> None:
        validation = self.validate(binding)
        self.assertFalse(validation["valid"])
        self.assertIn(error, validation["errors"])
        self.assertFalse(validation["roster_and_generator_validation_eligible"])
        self.assertFalse(validation["prompt_materialization_authorized"])
        self.assertFalse(validation["model_or_measurement_execution_authorized"])
        self.assertFalse(validation["scientific_claim_ready"])

    def test_binding_is_exact_and_only_next_contract_is_eligible(self) -> None:
        validation = self.validate(self.binding())

        self.assertTrue(validation["valid"], validation["errors"])
        self.assertEqual(
            validation["binding_canonical_sha256"],
            BINDING_CANONICAL_SHA256,
        )
        self.assertTrue(validation["roster_and_generator_validation_eligible"])
        self.assertFalse(validation["prompt_materialization_authorized"])
        self.assertFalse(validation["model_or_measurement_execution_authorized"])
        self.assertFalse(validation["scientific_claim_ready"])

    def test_metadata_roster_reconstructs_exact_roles_and_subpartitions(self) -> None:
        roster = build_metadata_roster()

        self.assertEqual(len(roster), 100)
        self.assertEqual(
            sum(row["role"] == "METRIC_TRAINING" for row in roster),
            60,
        )
        self.assertEqual(
            sum(row["role"] == "CALIBRATION" for row in roster),
            15,
        )
        self.assertEqual(
            sum(row["role"] == "PRIMARY_EVALUATION" for row in roster),
            15,
        )
        self.assertEqual(
            sum(row["role"] == "REPLICATION" for row in roster),
            10,
        )
        self.assertEqual(
            sum(row["training_subpartition"] == "FRAME_FIT" for row in roster),
            30,
        )
        self.assertEqual(
            sum(row["training_subpartition"] == "SHORTCUT_FIT" for row in roster),
            20,
        )
        self.assertEqual(
            sum(row["training_subpartition"] == "METRIC_SCALE_FIT" for row in roster),
            10,
        )
        self.assertEqual(len({row["group_id"] for row in roster}), 100)
        self.assertEqual(len({row["template_id"] for row in roster}), 100)
        self.assertEqual(len({row["semantic_seed"] for row in roster}), 100)

    def test_rejects_parent_bridge_or_hash_drift(self) -> None:
        binding = copy.deepcopy(self.binding())
        binding["parent_bridge_binding"]["protocol_canonical_sha256"] = "0" * 64

        self.assert_invalid(
            binding,
            "parent_bridge_and_consumer_lineage_must_be_exact",
        )

    def test_rejects_invalid_parent_bridge_payload(self) -> None:
        bridge = copy.deepcopy(self.bridge())
        bridge["scientific_claim_ready"] = True
        validation = self.validate(self.binding(), bridge)

        self.assertFalse(validation["valid"])
        self.assertIn("parent_bridge_must_validate", validation["errors"])
        self.assertFalse(validation["model_or_measurement_execution_authorized"])

    def test_rejects_every_execution_authority_upgrade(self) -> None:
        for field in (
            "prompt_materialization_authorized",
            "model_load_authorized",
            "model_weight_access_authorized",
            "activation_access_authorized",
            "shortcut_training_authorized",
            "calibration_access_authorized",
            "primary_evaluation_authorized",
            "replication_authorized",
            "atlas_admission_authorized",
        ):
            with self.subTest(field=field):
                binding = copy.deepcopy(self.binding())
                binding["stage_scope"][field] = True
                self.assert_invalid(
                    binding,
                    "stage_scope_must_allow_metadata_only_and_block_execution",
                )

    def test_rejects_payload_result_or_claim_injection(self) -> None:
        binding = copy.deepcopy(self.binding())
        binding["scientific_claim_ready"] = True
        binding["results"] = {"crg_value": 1.0}
        binding["prompt_text"] = "do not persist"

        validation = self.validate(binding)

        self.assertFalse(validation["valid"])
        self.assertIn("scientific_claim_ready_must_be_false", validation["errors"])
        self.assertIn(
            "binding_contains_prohibited_payload_or_result_fields",
            validation["errors"],
        )

    def test_rejects_fabricated_snapshot_attestation(self) -> None:
        binding = copy.deepcopy(self.binding())
        binding["expected_model_binding"]["snapshot_byte_attestation"][
            "attestation_canonical_sha256"
        ] = "1" * 64

        self.assert_invalid(
            binding,
            "expected_model_identity_must_be_exact_without_attestation_claim",
        )

    def test_rejects_layer_horizon_or_vector_dimension_drift(self) -> None:
        mutations = (
            ("continuation_boundary", "source_layer_index", 11),
            ("query_binding", "horizon_blocks", 11),
            ("query_binding", "target_vector_dimension", 2048),
        )
        for section, field, value in mutations:
            with self.subTest(section=section, field=field):
                binding = copy.deepcopy(self.binding())
                binding[section][field] = value
                validation = self.validate(binding)
                self.assertFalse(validation["valid"])
                self.assertIn(
                    "binding_canonical_sha256_mismatch",
                    validation["errors"],
                )

    def test_rejects_target_or_baseline_private_state_leakage(self) -> None:
        for field in (
            "baseline_private_state_available_to_shortcut",
            "target_available_to_shortcut_or_frame_fit",
        ):
            with self.subTest(field=field):
                binding = copy.deepcopy(self.binding())
                binding["continuation_boundary"][field] = True
                self.assert_invalid(
                    binding,
                    "continuation_query_boundary_must_be_exact_and_leak_free",
                )

    def test_rejects_claim_threshold_calibration_or_coverage_weakening(self) -> None:
        mutations = (
            ("claim_threshold_calibration", "CALIBRATION_allowed"),
            ("claim_thresholds", {"minimum_coverage": 0.5}),
        )
        for field, value in mutations:
            with self.subTest(field=field):
                binding = copy.deepcopy(self.binding())
                if field == "claim_thresholds":
                    binding["query_binding"][field].update(value)
                else:
                    binding["query_binding"][field] = value
                self.assert_invalid(
                    binding,
                    "query_identity_thresholds_and_coverage_must_be_exact",
                )

    def test_rejects_frame_or_candidate_scope_expansion(self) -> None:
        mutations = (
            ("observer_frame_binding", "fit_support", "CALIBRATION"),
            ("candidate_algorithm_binding", "algorithm_class_count", 2),
            ("candidate_algorithm_binding", "post_calibration_refit", True),
        )
        for section, field, value in mutations:
            with self.subTest(section=section, field=field):
                binding = copy.deepcopy(self.binding())
                binding[section][field] = value
                validation = self.validate(binding)
                self.assertFalse(validation["valid"])
                self.assertIn(
                    "binding_canonical_sha256_mismatch",
                    validation["errors"],
                )

    def test_rejects_roster_or_training_subpartition_drift(self) -> None:
        binding = copy.deepcopy(self.binding())
        binding["metadata_roster_binding"]["training_subpartition_ranges"][0][
            "canonical_sha256"
        ] = "0" * 64

        self.assert_invalid(
            binding,
            "metadata_roster_must_reconstruct_exactly_and_keep_reuse_blocked",
        )

    def test_rejects_self_attested_prior_role_disposition(self) -> None:
        binding = copy.deepcopy(self.binding())
        disposition = binding["metadata_roster_binding"][
            "prior_consumed_role_disposition"
        ]
        disposition["self_attestation_sufficient"] = True
        disposition["artifact_canonical_sha256"] = "2" * 64

        self.assert_invalid(
            binding,
            "metadata_roster_must_reconstruct_exactly_and_keep_reuse_blocked",
        )

    def test_rejects_formal_metric_support_omission_or_ome_promotion(self) -> None:
        mutations = (
            ("PSE_v1_status", "optional"),
            ("OME_status", "required_formal_metric"),
        )
        for field, value in mutations:
            with self.subTest(field=field):
                binding = copy.deepcopy(self.binding())
                binding["formal_metric_support_binding"][field] = value
                self.assert_invalid(
                    binding,
                    "formal_metric_supports_must_be_explicit_and_unbound_parts_block",
                )

    def test_rejects_fabricated_topology_result(self) -> None:
        binding = copy.deepcopy(self.binding())
        binding["formal_metric_support_binding"]["SO_v1"][
            "topology_result_canonical_sha256"
        ] = "3" * 64

        self.assert_invalid(
            binding,
            "formal_metric_supports_must_be_explicit_and_unbound_parts_block",
        )

    def test_rejects_control_seed_leakage_or_capacity_advantage(self) -> None:
        mutations = (
            (
                "negative_controls",
                1,
                "predictor_access_to_transform_seed",
                True,
            ),
            (
                "predictive_baselines",
                1,
                "trainable_parameter_count",
                100,
            ),
        )
        for collection, index, field, value in mutations:
            with self.subTest(collection=collection, field=field):
                binding = copy.deepcopy(self.binding())
                binding["baseline_and_control_binding"][collection][index][field] = (
                    value
                )
                self.assert_invalid(
                    binding,
                    "baselines_controls_and_capacity_match_must_be_exact",
                )

    def test_malformed_nested_structure_fails_closed_without_exception(self) -> None:
        binding = copy.deepcopy(self.binding())
        binding["baseline_and_control_binding"]["negative_controls"] = [1]

        self.assert_invalid(binding, "binding_structure_must_fail_closed")

    def test_rejects_hidden_amortization_or_underpowered_timing(self) -> None:
        mutations = (
            ("hidden_or_unreported_amortization", "allowed"),
            ("minimum_paired_repeats", 3),
            ("amortization_query_count", 1000000),
        )
        for field, value in mutations:
            with self.subTest(field=field):
                binding = copy.deepcopy(self.binding())
                binding["cost_binding"][field] = value
                self.assert_invalid(
                    binding,
                    "cost_components_timing_and_amortization_must_be_exact",
                )

    def test_rejects_primary_replication_pooling_or_threshold_selection(self) -> None:
        mutations = (
            ("primary_replication_pooling", "allowed"),
            ("calibration_may_select", "ridge_lambda_and_claim_threshold"),
        )
        for field, value in mutations:
            with self.subTest(field=field):
                binding = copy.deepcopy(self.binding())
                binding["analysis_binding"][field] = value
                self.assert_invalid(
                    binding,
                    "analysis_threshold_and_replication_policy_must_be_exact",
                )

    def test_rejects_fake_runner_implementation_binding(self) -> None:
        binding = copy.deepcopy(self.binding())
        runner = binding["execution_blockers"]["consumer_runner_contract"]
        runner["reviewed_implementation_commit"] = "4" * 40
        runner["implementation_source_sha256"] = "5" * 64

        self.assert_invalid(
            binding,
            "execution_blockers_must_remain_explicit_and_unresolved",
        )


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import copy
import unittest
from pathlib import Path

from ps_suite.eca_reducibility_protocol import load_json_object
from ps_suite.neural_geometry_reducibility_protocol_v0_1 import (
    PROTOCOL_CANONICAL_SHA256,
    validate_neural_geometry_reducibility_protocol_v0_1,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
PROTOCOL_PATH = (
    REPO_ROOT
    / "projects"
    / "structural-observability-theory"
    / "computational-reducibility"
    / "protocols"
    / "neural-geometry-reducibility-bridge.v0.1.json"
)


class NeuralGeometryReducibilityBridgeV01Tests(unittest.TestCase):
    def protocol(self) -> dict:
        return load_json_object(PROTOCOL_PATH)

    def assert_invalid(self, protocol: dict, error: str) -> None:
        validation = validate_neural_geometry_reducibility_protocol_v0_1(protocol)
        self.assertFalse(validation["valid"])
        self.assertIn(error, validation["errors"])
        self.assertFalse(validation["scientific_claim_ready"])
        self.assertFalse(validation["model_or_measurement_execution_authorized"])

    def test_protocol_is_exact_result_free_and_execution_blocked(self) -> None:
        validation = validate_neural_geometry_reducibility_protocol_v0_1(
            self.protocol()
        )

        self.assertTrue(validation["valid"], validation["errors"])
        self.assertEqual(
            validation["protocol_id"],
            "neural_geometry_reducibility_bridge_v0_1",
        )
        self.assertEqual(
            validation["protocol_canonical_sha256"],
            PROTOCOL_CANONICAL_SHA256,
        )
        self.assertFalse(validation["scientific_claim_ready"])
        self.assertFalse(validation["model_or_measurement_execution_authorized"])

    def test_rejects_claim_upgrade_result_injection_and_hash_drift(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["scientific_claim_ready"] = True
        protocol["results"] = {"crg_value": 1.0}

        validation = validate_neural_geometry_reducibility_protocol_v0_1(protocol)

        self.assertFalse(validation["valid"])
        self.assertIn("scientific_claim_ready_must_be_false", validation["errors"])
        self.assertIn(
            "protocol_contains_prohibited_result_fields",
            validation["errors"],
        )
        self.assertIn("protocol_canonical_sha256_mismatch", validation["errors"])

    def test_rejects_model_or_measurement_authority(self) -> None:
        for field in (
            "model_load_authorized",
            "activation_access_authorized",
            "shortcut_training_authorized",
            "calibration_access_authorized",
            "primary_evaluation_authorized",
            "replication_authorized",
            "atlas_admission_authorized",
        ):
            with self.subTest(field=field):
                protocol = copy.deepcopy(self.protocol())
                protocol["stage_scope"][field] = True
                self.assert_invalid(
                    protocol,
                    "stage_scope_must_remain_contract_only",
                )

    def test_rejects_neural_geometry_source_binding_drift(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["source_bindings"]["neural_geometry"][
            "formal_metric_protocol_canonical_sha256"
        ] = "0" * 64

        self.assert_invalid(protocol, "source_bindings_must_be_exact")

    def test_rejects_query_mismatch(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["query_contract"]["baseline_and_shortcut_same_query"] = False

        self.assert_invalid(
            protocol,
            "query_identity_and_consumer_binding_must_be_exact",
        )

    def test_rejects_target_or_split_role_in_observer_inputs(self) -> None:
        for forbidden_input in ("scoring_target", "split_role"):
            with self.subTest(forbidden_input=forbidden_input):
                protocol = copy.deepcopy(self.protocol())
                protocol["observer_frame_contract"]["allowed_inputs"].append(
                    forbidden_input
                )
                self.assert_invalid(
                    protocol,
                    "observer_frame_firewall_must_be_exact",
                )

    def test_rejects_postcalibration_refit(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["shortcut_contract"]["refit_after_calibration"] = True

        self.assert_invalid(
            protocol,
            "shortcut_selection_and_refit_boundary_must_be_exact",
        )

    def test_rejects_missing_negative_control(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["baseline_and_comparator_contract"]["required_negative_controls"].pop()

        self.assert_invalid(
            protocol,
            "baseline_and_control_contract_must_be_exact",
        )

    def test_rejects_metric_conflation_or_ome_promotion(self) -> None:
        for field, value in (
            ("metric_thresholds_for_shortcut_admission", "PS_v1_above_0_9"),
            ("OME_status", "required_formal_metric"),
        ):
            with self.subTest(field=field):
                protocol = copy.deepcopy(self.protocol())
                protocol["metric_crosswalk"][field] = value
                self.assert_invalid(
                    protocol,
                    "metric_crosswalk_must_preserve_semantic_separation",
                )

    def test_formal_metric_identifiers_and_directions_are_exact(self) -> None:
        crosswalk = self.protocol()["metric_crosswalk"]

        self.assertEqual(
            crosswalk["required_neural_geometry_context"],
            ["PSE_v1", "PS_v1", "SO_v1", "LGD_v1"],
        )
        self.assertEqual(
            crosswalk["optional_neural_geometry_context"],
            ["LGDisc_v1"],
        )
        self.assertEqual(
            crosswalk["formal_metric_directions"],
            {
                "PSE_v1": "lower_is_better",
                "PS_v1": "higher_is_better",
                "SO_v1": "higher_is_better",
                "LGD_v1": "lower_is_better",
                "LGDisc_v1": "lower_is_better",
            },
        )
        self.assertEqual(
            crosswalk["OME_status"],
            "deferred_unbound_no_formal_v1_contract",
        )

    def test_rejects_primary_replication_pooling(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["split_contract"]["primary_replication_pooling"] = "allowed"

        self.assert_invalid(
            protocol,
            "split_and_group_isolation_must_be_exact",
        )

    def test_rejects_prior_consumed_measurement_reuse(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["leakage_firewall"][
            "past_G4_or_other_consumed_measurements_can_satisfy_new_primary_or_replication"
        ] = True

        self.assert_invalid(protocol, "leakage_firewall_must_be_exact")

    def test_rejects_cost_scalarization_and_underpowered_timing(self) -> None:
        for field, value in (
            ("cross_unit_scalarization", "weighted_sum"),
            ("minimum_paired_repeats", 3),
        ):
            with self.subTest(field=field):
                protocol = copy.deepcopy(self.protocol())
                protocol["cost_policy"][field] = value
                self.assert_invalid(
                    protocol,
                    "cost_boundary_and_profiles_must_be_exact",
                )

    def test_rejects_replication_before_primary(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["analysis_policy"][
            "passing_primary_required_before_replication_access"
        ] = False

        self.assert_invalid(
            protocol,
            "analysis_and_ordered_access_policy_must_be_exact",
        )


if __name__ == "__main__":
    unittest.main()

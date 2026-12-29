from __future__ import annotations

import copy
import unittest
from pathlib import Path

from ps_suite.eca_reducibility_protocol import load_json_object
from ps_suite.eca_reducibility_protocol_v0_3 import (
    validate_eca_reducibility_protocol_v0_3,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
PROTOCOL_PATH = (
    REPO_ROOT
    / "projects"
    / "structural-observability-theory"
    / "computational-reducibility"
    / "protocols"
    / "eca-reducibility-benchmark.v0.3.json"
)


class EcaReducibilityProtocolV03Tests(unittest.TestCase):
    def protocol(self) -> dict:
        return load_json_object(PROTOCOL_PATH)

    def assert_invalid(self, protocol: dict, error: str) -> None:
        validation = validate_eca_reducibility_protocol_v0_3(protocol)
        self.assertFalse(validation["valid"])
        self.assertIn(error, validation["errors"])
        self.assertFalse(validation["scientific_claim_ready"])
        self.assertFalse(validation["measurement_execution_authorized"])

    def test_protocol_is_valid_result_free_and_execution_blocked(self) -> None:
        validation = validate_eca_reducibility_protocol_v0_3(self.protocol())

        self.assertTrue(validation["valid"], validation["errors"])
        self.assertEqual(
            validation["protocol_id"],
            "eca_reducibility_benchmark_v0_3",
        )
        self.assertFalse(validation["scientific_claim_ready"])
        self.assertFalse(validation["measurement_execution_authorized"])

    def test_rejects_claim_upgrade_and_result_injection(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["scientific_claim_ready"] = True
        protocol["results"] = [{"shortcut_gain_log": 1.0}]

        validation = validate_eca_reducibility_protocol_v0_3(protocol)

        self.assertFalse(validation["valid"])
        self.assertIn(
            "scientific_claim_ready_must_be_false",
            validation["errors"],
        )
        self.assertIn(
            "protocol_contains_prohibited_result_fields",
            validation["errors"],
        )

    def test_rejects_execution_authority_in_preregistration(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["stage_scope"]["measurement_execution_authorized"] = True

        self.assert_invalid(
            protocol,
            "stage_scope_must_remain_contract_only",
        )

    def test_rejects_non_power_of_two_horizon(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["queries"][0]["horizon"] = 31
        protocol["queries"][0]["query_id"] = "exact_state_h31"

        self.assert_invalid(
            protocol,
            "queries_must_use_frozen_power_of_two_horizons",
        )

    def test_rejects_cross_role_seed_overlap(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["split_policy"]["roles"][1]["seeds"]["latent_generation"][0] = (
            protocol["split_policy"]["roles"][0]["seeds"]["latent_generation"][0]
        )

        self.assert_invalid(
            protocol,
            "cross_role_or_namespace_seed_overlap",
        )

    def test_rejects_nuisance_seed_without_realized_state_semantics(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["initial_state_realization_policy"]["observer_receives"] = (
            "pre_nuisance_latent"
        )

        self.assert_invalid(
            protocol,
            "initial_state_realization_policy_must_be_exact",
        )

    def test_rejects_future_state_leakage(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["provenance_firewall"]["observer_adapter_allowed_inputs"].append(
            "future_state"
        )

        self.assert_invalid(protocol, "provenance_firewall_must_be_exact")

    def test_rejects_posthoc_analysis_spec(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["precalibration_analysis_spec"][
            "required_before_calibration_payload_read"
        ] = False

        self.assert_invalid(
            protocol,
            "precalibration_analysis_spec_must_be_exact",
        )

    def test_rejects_control_claim_inversion(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["control_policy"]["controls"][0]["expected_decision"] = "PRESERVE"

        self.assert_invalid(protocol, "control_policy_must_be_exact")

    def test_rejects_broken_lineage_binding(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["artifact_lineage_policy"]["required_binding_chain"][3][
            "must_bind"
        ].pop()

        self.assert_invalid(
            protocol,
            "artifact_lineage_bindings_must_be_exact",
        )

    def test_rejects_neural_geometry_contract_drift(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["neural_geometry_alignment"][
            "known_geometry_protocol_canonical_sha256"
        ] = "0" * 64

        self.assert_invalid(
            protocol,
            "neural_geometry_alignment_binding_must_be_exact",
        )


if __name__ == "__main__":
    unittest.main()

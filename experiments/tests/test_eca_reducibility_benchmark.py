from __future__ import annotations

import copy
import json
from pathlib import Path
import tempfile
import unittest

import numpy as np

from ps_suite.eca_reducibility_benchmark import (
    build_split_data,
    evolve_eca,
    validate_benchmark_package,
    write_benchmark_package,
)
from ps_suite.eca_reducibility_protocol import (
    FORMAL_METRIC_PROTOCOL_SHA256,
    KNOWN_GEOMETRY_PROTOCOL_SHA256,
    canonical_json_sha256,
    load_json_object,
    validate_eca_reducibility_protocol,
)
from ps_suite.reducibility import ShortcutTrial


REPO_ROOT = Path(__file__).resolve().parents[2]
PROTOCOL_PATH = (
    REPO_ROOT
    / "projects"
    / "structural-observability-theory"
    / "computational-reducibility"
    / "protocols"
    / "eca-reducibility-benchmark.v0.1.json"
)


class EcaReducibilityProtocolTests(unittest.TestCase):
    def protocol(self) -> dict:
        return load_json_object(PROTOCOL_PATH)

    def test_protocol_is_valid_and_binds_neural_geometry_contracts(self) -> None:
        protocol = self.protocol()

        validation = validate_eca_reducibility_protocol(protocol)

        self.assertTrue(validation["valid"], validation["errors"])
        self.assertEqual(
            validation["protocol_canonical_sha256"],
            canonical_json_sha256(protocol),
        )
        alignment = protocol["neural_geometry_alignment"]
        self.assertEqual(
            alignment["known_geometry_protocol_canonical_sha256"],
            KNOWN_GEOMETRY_PROTOCOL_SHA256,
        )
        self.assertEqual(
            alignment["formal_metric_protocol_canonical_sha256"],
            FORMAL_METRIC_PROTOCOL_SHA256,
        )
        self.assertEqual(
            alignment["metric_relation"],
            "CRG_is_distinct_from_PS_SO_LGD_OME_and_does_not_validate_them",
        )

    def test_protocol_rejects_cross_role_seed_overlap(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        roles = protocol["split_policy"]["roles"]
        training_seed = roles[0]["seeds"]["latent_generation"][0]
        roles[2]["seeds"]["latent_generation"][0] = training_seed

        validation = validate_eca_reducibility_protocol(protocol)

        self.assertFalse(validation["valid"])
        self.assertIn(
            "latent_generation_seed_overlap_across_split_roles",
            validation["errors"],
        )

    def test_protocol_rejects_claim_upgrade_and_result_injection(self) -> None:
        protocol = copy.deepcopy(self.protocol())
        protocol["scientific_claim_ready"] = True
        protocol["results"] = [{"shortcut_gain_log": 1.0}]

        validation = validate_eca_reducibility_protocol(protocol)

        self.assertFalse(validation["valid"])
        self.assertIn(
            "scientific_claim_ready_must_be_false",
            validation["errors"],
        )
        self.assertIn(
            "protocol_contains_prohibited_result_fields",
            validation["errors"],
        )


class EcaDynamicsTests(unittest.TestCase):
    def test_rule_zero_reaches_all_zero_state(self) -> None:
        initial = np.asarray([[1, 0, 1, 1, 0, 1]], dtype=np.uint8)

        evolved = evolve_eca(initial, rule=0, steps=1)

        np.testing.assert_array_equal(evolved, np.zeros_like(initial))

    def test_same_seeds_reproduce_and_latent_seed_changes_payload(self) -> None:
        protocol = load_json_object(PROTOCOL_PATH)
        role = protocol["split_policy"]["roles"][0]
        kwargs = {
            "role_spec": role,
            "width": protocol["systems"]["width"],
            "instances_per_seed": protocol["systems"]["instances_per_seed"],
            "observation_noise_probability": protocol["observation_policy"][
                "observation_noise_bit_flip_probability"
            ],
            "missingness_probability": protocol["observation_policy"][
                "missingness_probability"
            ],
        }

        first = build_split_data(**kwargs)
        second = build_split_data(**kwargs)
        changed_role = copy.deepcopy(role)
        changed_role["seeds"]["latent_generation"][0] += 10_000
        changed = build_split_data(
            **{
                **kwargs,
                "role_spec": changed_role,
            }
        )

        self.assertEqual(
            first.latent_payload_sha256,
            second.latent_payload_sha256,
        )
        self.assertEqual(
            first.observed_payload_sha256,
            second.observed_payload_sha256,
        )
        self.assertNotEqual(
            first.latent_payload_sha256,
            changed.latent_payload_sha256,
        )


class EcaBenchmarkPackageTests(unittest.TestCase):
    def test_benchmark_emits_valid_outside_git_package(self) -> None:
        protocol = load_json_object(PROTOCOL_PATH)
        with tempfile.TemporaryDirectory() as temporary:
            output_dir = Path(temporary) / "eca-benchmark"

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
                (output_dir / "benchmark_report.json").read_text(
                    encoding="utf-8"
                )
            )
            self.assertEqual(report["result_summary"]["trial_count"], 36)
            self.assertFalse(report["scientific_claim_ready"])
            self.assertFalse(
                report["evidence_boundary"][
                    "general_irreducibility_claim_authorized"
                ]
            )
            self.assertFalse(
                report["evidence_boundary"][
                    "neural_geometry_validation_authorized"
                ]
            )
            emitted_keys = self._iter_keys(report)
            self.assertNotIn("initial_states", emitted_keys)
            self.assertNotIn("observed_states", emitted_keys)
            for result in report["results"]:
                trial = ShortcutTrial.from_record(result["trial"])
                self.assertEqual(result["trial"], trial.to_record())
                self.assertEqual(result["assessment"], trial.assess().value)

    def test_benchmark_refuses_output_inside_repository(self) -> None:
        with self.assertRaisesRegex(
            RuntimeError,
            "refuse to write generated artifacts inside repo",
        ):
            write_benchmark_package(
                protocol_path=PROTOCOL_PATH,
                output_dir=REPO_ROOT / "artifacts" / "forbidden",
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

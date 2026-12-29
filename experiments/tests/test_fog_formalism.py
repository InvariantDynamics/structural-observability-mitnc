from __future__ import annotations

import json
from pathlib import Path
import unittest

from ps_suite.fog_formalism import (
    FogDelta,
    ResourceProfile,
    bayes_accuracy,
    discrete_path_differences,
    metric_gradient,
    mutual_information_bits,
    path_derivative,
    plugin_histogram_accuracy,
    split_binary_channel,
)


ROOT = Path(__file__).resolve().parents[2]
FIXTURES = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "fog-formalism"
    / "fixtures"
)


class FogFormalismTests(unittest.TestCase):
    def load_fixture(self, name: str) -> dict:
        return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

    def test_volume_event_does_not_infer_task_information(self) -> None:
        profile = ResourceProfile(
            design_samples_per_class=8,
            estimator="unsmoothed relative-frequency cell classifier",
            compute_budget="same exact counting procedure",
            access_signature="same labeled design sample and observation cell",
            task="equal-prior binary classification",
            loss="zero-one loss",
        )
        event = FogDelta(
            signal_volume_delta=14.0,
            task_information_delta=None,
            recoverability_delta=-0.08,
            resource_profile=profile,
        )

        self.assertTrue(event.is_volume_conditioned_event())
        self.assertFalse(event.is_information_conditioned_event())

    def test_information_event_requires_independent_positive_measurement(self) -> None:
        profile = ResourceProfile(
            design_samples_per_class=8,
            estimator="fixed estimator",
            compute_budget="fixed compute",
            access_signature="fixed access",
            task="binary classification",
            loss="zero-one loss",
        )
        no_gain = FogDelta(4.0, -0.1, profile, task_information_delta=0.0)
        measured_gain = FogDelta(4.0, -0.1, profile, task_information_delta=0.02)

        self.assertFalse(no_gain.is_information_conditioned_event())
        self.assertTrue(measured_gain.is_information_conditioned_event())

    def test_hughes_style_fixture_has_bounded_decline_and_oracle_null(self) -> None:
        fixture = self.load_fixture("hughes-style-split-channel.v0.1.json")
        samples = fixture["resource_profile"]["design_samples_per_class"]
        probability = fixture["channel"]["correct_probability"]
        subcells = fixture["channel"]["subcells_per_signal"]

        rows = []
        for count in subcells:
            distributions = split_binary_channel(
                count,
                correct_probability=probability,
            )
            rows.append(
                {
                    "subcells": count,
                    "information": mutual_information_bits(*distributions),
                    "plugin": plugin_histogram_accuracy(
                        *distributions,
                        design_samples_per_class=samples,
                    ),
                    "oracle": bayes_accuracy(*distributions),
                }
            )

        self.assertTrue(
            all(
                abs(row["information"] - rows[0]["information"]) < 1e-12
                for row in rows
            )
        )
        self.assertTrue(
            all(abs(row["oracle"] - probability) < 1e-12 for row in rows)
        )
        self.assertLess(rows[-1]["plugin"], rows[0]["plugin"])
        self.assertGreater(rows[0]["plugin"] - rows[-1]["plugin"], 0.10)

    def test_smooth_path_derivative_and_parameter_rescaling(self) -> None:
        fixture = self.load_fixture("smooth-path.v0.1.json")
        derivative = path_derivative(
            fixture["fidelity_differential"],
            fixture["tangent"],
        )
        rescaled = path_derivative(
            fixture["fidelity_differential"],
            [
                fixture["parameter_rescale"] * component
                for component in fixture["tangent"]
            ],
        )

        self.assertAlmostEqual(derivative, fixture["expected_path_derivative"])
        self.assertAlmostEqual(
            rescaled,
            fixture["expected_rescaled_derivative"],
        )

    def test_gradient_requires_a_declared_metric(self) -> None:
        with self.assertRaisesRegex(ValueError, "inverse metric"):
            metric_gradient([2.0, -1.0], None)

        self.assertEqual(
            metric_gradient([2.0, -1.0], [[1.0, 0.0], [0.0, 1.0]]),
            (2.0, -1.0),
        )
        with self.assertRaisesRegex(ValueError, "positive definite"):
            metric_gradient([2.0, -1.0], [[1.0, 2.0], [2.0, 1.0]])

    def test_discrete_edge_differences_are_typed_and_telescope(self) -> None:
        fixture = self.load_fixture("discrete-path.v0.1.json")
        raw = discrete_path_differences(fixture["fidelity_values"])
        normalized = discrete_path_differences(
            fixture["fidelity_values"],
            edge_lengths=fixture["edge_lengths"],
        )

        self.assertEqual(raw, tuple(fixture["expected_edge_differences"]))
        self.assertEqual(
            normalized,
            tuple(fixture["expected_normalized_differences"]),
        )
        self.assertAlmostEqual(
            sum(raw),
            fixture["fidelity_values"][-1] - fixture["fidelity_values"][0],
        )

    def test_discrete_normalization_rejects_invalid_edge_lengths(self) -> None:
        with self.assertRaisesRegex(ValueError, "strictly positive"):
            discrete_path_differences([0.0, 1.0], edge_lengths=[0.0])


if __name__ == "__main__":
    unittest.main()

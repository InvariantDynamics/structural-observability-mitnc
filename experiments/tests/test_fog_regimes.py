from __future__ import annotations

import unittest

from ps_suite.fog_regimes import (
    ComparisonControls,
    Estimate,
    FogCondition,
    FogConditionLabel,
    FogThresholds,
    RepresentationComparisonLabel,
    assess_representation_comparison,
    classify_condition,
)


THRESHOLDS = FogThresholds(
    signal_volume_high=100.0,
    task_information_high=0.5,
    recoverability_adequate=0.8,
)


def controls(**overrides: bool) -> ComparisonControls:
    values = {
        "task_matched": True,
        "accessible_data_matched": True,
        "model_capacity_matched": True,
        "compute_matched": True,
        "training_effort_matched": True,
        "access_matched": True,
        "estimator_family_matched": True,
    }
    values.update(overrides)
    return ComparisonControls(**values)


class FogRegimeTests(unittest.TestCase):
    def test_threshold_uncertainty_blocks_classification(self) -> None:
        condition = FogCondition(
            "near-volume-threshold",
            Estimate(100.0, 2.0),
            Estimate(0.2, 0.01),
            Estimate(0.3, 0.01),
        )

        self.assertEqual(
            classify_condition(condition, THRESHOLDS),
            FogConditionLabel.AMBIGUOUS_THRESHOLD,
        )

    def test_high_volume_low_information_is_not_called_saturation(self) -> None:
        condition = FogCondition(
            "many-irrelevant-measurements",
            Estimate(140.0, 2.0),
            Estimate(0.2, 0.02),
            Estimate(0.85, 0.01),
        )

        self.assertEqual(
            classify_condition(condition, THRESHOLDS),
            FogConditionLabel.VOLUME_RELEVANCE_IMBALANCE,
        )

    def test_high_information_low_recovery_requires_oracle_control(self) -> None:
        condition = FogCondition(
            "bounded-observer",
            Estimate(80.0, 1.0),
            Estimate(0.7, 0.02),
            Estimate(0.5, 0.02),
        )

        self.assertEqual(
            classify_condition(condition, THRESHOLDS),
            FogConditionLabel.ORACLE_CONTROL_REQUIRED,
        )

        with_oracle = FogCondition(
            condition.condition_id,
            condition.signal_volume,
            condition.task_information,
            condition.bounded_recoverability,
            oracle_recoverability=Estimate(0.9, 0.02),
        )
        self.assertEqual(
            classify_condition(with_oracle, THRESHOLDS),
            FogConditionLabel.BOUNDED_RECOVERY_GAP,
        )

    def test_unmatched_controls_leave_representation_mechanism_open(self) -> None:
        baseline = FogCondition(
            "baseline",
            Estimate(80.0, 0.5),
            Estimate(0.6, 0.005),
            Estimate(0.5, 0.01),
        )
        candidate = FogCondition(
            "candidate",
            Estimate(80.2, 0.5),
            Estimate(0.602, 0.005),
            Estimate(0.75, 0.01),
        )

        result = assess_representation_comparison(
            baseline,
            candidate,
            controls=controls(compute_matched=False),
            volume_match_tolerance=1.5,
            information_match_tolerance=0.02,
            minimum_recovery_gain=0.05,
        )

        self.assertEqual(
            result,
            RepresentationComparisonLabel.MECHANISM_UNDERDETERMINED,
        )

    def test_matched_comparison_is_still_only_a_candidate(self) -> None:
        baseline = FogCondition(
            "baseline",
            Estimate(80.0, 0.5),
            Estimate(0.6, 0.005),
            Estimate(0.5, 0.01),
        )
        candidate = FogCondition(
            "candidate",
            Estimate(80.2, 0.5),
            Estimate(0.602, 0.005),
            Estimate(0.75, 0.01),
        )

        result = assess_representation_comparison(
            baseline,
            candidate,
            controls=controls(),
            volume_match_tolerance=1.5,
            information_match_tolerance=0.02,
            minimum_recovery_gain=0.05,
        )

        self.assertEqual(
            result,
            RepresentationComparisonLabel.REPRESENTATION_GAIN_CANDIDATE,
        )


if __name__ == "__main__":
    unittest.main()

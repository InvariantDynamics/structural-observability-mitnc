from __future__ import annotations

import json
from pathlib import Path
import unittest

from ps_suite.correspondence import ComparisonStatus, CorrespondenceContract
from ps_suite.projection_shadow import (
    AttributionStatus,
    ShadowStatus,
    assess_perceptual_shadow,
    linearized_output_change,
    local_projection_error_upper_bound,
    measure_projection_discrepancy,
)


ROOT = Path(__file__).resolve().parents[2]
FIXTURES = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "frame-correspondence"
    / "fixtures"
)


class ProjectionShadowTests(unittest.TestCase):
    def contract(self, fixture_name: str) -> CorrespondenceContract:
        record = json.loads(
            (FIXTURES / fixture_name).read_text(encoding="utf-8")
        )
        return CorrespondenceContract.from_record(record["contract"])

    def affine_contract(self) -> CorrespondenceContract:
        return self.contract("affine-coordinate-frame-pair.v0.1.json")

    def test_projection_error_fails_closed_without_translation_warrant(self) -> None:
        contract = self.contract("missing-warrant-negative-control.v0.1.json")
        result = measure_projection_discrepancy(
            [1.0, 0.0, 0.0],
            [0.5, 0.5],
            contract,
        )

        self.assertEqual(result.comparison.status, ComparisonStatus.INCOMPARABLE)
        self.assertIsNone(result.comparison.divergence)
        self.assertFalse(result.cause_attributed)

    def test_projection_discrepancy_does_not_assign_a_cause(self) -> None:
        result = measure_projection_discrepancy(
            [1.0, 2.0],
            [8.25, -4.0],
            self.affine_contract(),
        )

        self.assertEqual(
            result.comparison.status,
            ComparisonStatus.OUTSIDE_TOLERANCE,
        )
        self.assertFalse(result.cause_attributed)

    def test_nonzero_frame_perturbation_can_be_a_null_direction(self) -> None:
        change = linearized_output_change([[1.0, 0.0]], [0.0, 3.0])

        self.assertEqual(change, (0.0,))
        self.assertEqual(
            local_projection_error_upper_bound(2.0, 3.0, 0.5),
            6.5,
        )

    def test_irrelevant_information_drop_is_not_a_shadow(self) -> None:
        result = assess_perceptual_shadow(
            task_distinction_collapsed=False,
            reference_representation=[1.0, 2.0],
            frame_representation=[99.0, -99.0],
            representation_correspondence=self.affine_contract(),
            attribution_status=AttributionStatus.NOT_TESTED,
        )

        self.assertEqual(result.status, ShadowStatus.NO_COLLAPSE)
        self.assertIsNone(result.representation_comparison)

    def test_collapse_without_downstream_divergence_is_blindness_only(self) -> None:
        result = assess_perceptual_shadow(
            task_distinction_collapsed=True,
            reference_representation=[1.0, 2.0],
            frame_representation=[8.0, -4.0],
            representation_correspondence=self.affine_contract(),
            attribution_status=AttributionStatus.NOT_TESTED,
        )

        self.assertEqual(result.status, ShadowStatus.BLINDNESS_ONLY)
        self.assertFalse(result.representation_distortion_observed)

    def test_downstream_divergence_without_control_is_underdetermined(self) -> None:
        result = assess_perceptual_shadow(
            task_distinction_collapsed=True,
            reference_representation=[1.0, 2.0],
            frame_representation=[8.25, -4.0],
            representation_correspondence=self.affine_contract(),
            attribution_status=AttributionStatus.NOT_TESTED,
        )

        self.assertEqual(
            result.status,
            ShadowStatus.DOWNSTREAM_ATTRIBUTION_UNDERDETERMINED,
        )
        self.assertTrue(result.representation_distortion_observed)

    def test_matched_control_yields_only_a_shadow_candidate(self) -> None:
        result = assess_perceptual_shadow(
            task_distinction_collapsed=True,
            reference_representation=[1.0, 2.0],
            frame_representation=[8.25, -4.0],
            representation_correspondence=self.affine_contract(),
            attribution_status=AttributionStatus.SUPPORTED_BY_MATCHED_CONTROL,
            reference_guidance=[1.0, 2.0],
            frame_guidance=[8.0, -3.5],
            guidance_correspondence=self.affine_contract(),
        )

        self.assertEqual(result.status, ShadowStatus.PERCEPTUAL_SHADOW_CANDIDATE)
        self.assertTrue(result.guidance_divergence_observed)

    def test_shadow_comparison_preserves_incomparability(self) -> None:
        contract = self.contract("missing-warrant-negative-control.v0.1.json")
        result = assess_perceptual_shadow(
            task_distinction_collapsed=True,
            reference_representation=[1.0, 0.0, 0.0],
            frame_representation=[0.5, 0.5],
            representation_correspondence=contract,
            attribution_status=AttributionStatus.SUPPORTED_BY_MATCHED_CONTROL,
        )

        self.assertEqual(result.status, ShadowStatus.INCOMPARABLE)
        self.assertIsNone(result.representation_comparison.divergence)


if __name__ == "__main__":
    unittest.main()

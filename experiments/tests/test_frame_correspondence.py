from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from ps_suite.correspondence import (
    ComparisonStatus,
    CorrespondenceContract,
)


ROOT = Path(__file__).resolve().parents[2]
PROJECT = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "frame-correspondence"
)
FIXTURES = PROJECT / "fixtures"


class FrameCorrespondenceTests(unittest.TestCase):
    def load_fixture(self, name: str) -> dict:
        return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

    def schema_registry(self) -> Registry:
        resources = []
        for path in (PROJECT / "schemas").glob("*.schema.json"):
            schema = json.loads(path.read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)
            resources.append((schema["$id"], Resource.from_contents(schema)))
        return Registry().with_resources(resources)

    def validate_fixture_schema(self, fixture: dict) -> None:
        schema = json.loads(
            (
                PROJECT
                / "schemas"
                / "correspondence-fixture.v0.1.schema.json"
            ).read_text(encoding="utf-8")
        )
        Draft202012Validator(
            schema,
            registry=self.schema_registry(),
        ).validate(fixture)

    def test_affine_coordinate_fixture_is_legal_and_exact(self) -> None:
        fixture = self.load_fixture("affine-coordinate-frame-pair.v0.1.json")
        self.validate_fixture_schema(fixture)
        result = CorrespondenceContract.from_record(fixture["contract"]).compare(
            fixture["source_observation"],
            fixture["target_observation"],
        )

        self.assertEqual(result.status, ComparisonStatus.WITHIN_TOLERANCE)
        self.assertAlmostEqual(result.divergence or 0.0, 0.0)

    def test_stochastic_kernel_fixture_is_legal_and_exact(self) -> None:
        fixture = self.load_fixture("coarse-graining-kernel-frame-pair.v0.1.json")
        self.validate_fixture_schema(fixture)
        result = CorrespondenceContract.from_record(fixture["contract"]).compare(
            fixture["source_observation"],
            fixture["target_observation"],
        )

        self.assertEqual(result.status, ComparisonStatus.WITHIN_TOLERANCE)
        self.assertAlmostEqual(result.divergence or 0.0, 0.0)

    def test_missing_warrant_fails_closed_without_distance(self) -> None:
        fixture = self.load_fixture("missing-warrant-negative-control.v0.1.json")
        self.validate_fixture_schema(fixture)
        result = CorrespondenceContract.from_record(fixture["contract"]).compare(
            fixture["source_observation"],
            fixture["target_observation"],
        )

        self.assertEqual(result.status, ComparisonStatus.INCOMPARABLE)
        self.assertIsNone(result.divergence)

    def test_perturbed_target_is_outside_tolerance(self) -> None:
        fixture = self.load_fixture("affine-coordinate-frame-pair.v0.1.json")
        fixture["target_observation"][0] += 0.25
        result = CorrespondenceContract.from_record(fixture["contract"]).compare(
            fixture["source_observation"],
            fixture["target_observation"],
        )

        self.assertEqual(result.status, ComparisonStatus.OUTSIDE_TOLERANCE)
        self.assertGreater(result.divergence or 0.0, fixture["contract"]["tolerance"])

    def test_invalid_stochastic_kernel_is_rejected(self) -> None:
        fixture = self.load_fixture("coarse-graining-kernel-frame-pair.v0.1.json")
        invalid = deepcopy(fixture["contract"])
        invalid["transform_spec"]["kernel"][0] = [0.8, 0.8]

        with self.assertRaisesRegex(ValueError, "must sum to 1"):
            CorrespondenceContract.from_record(invalid)

    def test_singular_affine_map_is_rejected(self) -> None:
        fixture = self.load_fixture("affine-coordinate-frame-pair.v0.1.json")
        invalid = deepcopy(fixture["contract"])
        invalid["transform_spec"]["matrix"] = [[1.0, 2.0], [2.0, 4.0]]

        with self.assertRaisesRegex(ValueError, "nonsingular"):
            CorrespondenceContract.from_record(invalid)

    def test_declared_domain_must_match_transform_dimensions(self) -> None:
        fixture = self.load_fixture("coarse-graining-kernel-frame-pair.v0.1.json")
        invalid = deepcopy(fixture["contract"])
        invalid["comparison_domain"]["support"]["source_dimension"] = 4

        with self.assertRaisesRegex(ValueError, "match the comparison domain"):
            CorrespondenceContract.from_record(invalid)


if __name__ == "__main__":
    unittest.main()

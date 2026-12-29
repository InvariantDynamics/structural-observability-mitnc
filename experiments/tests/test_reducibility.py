from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from ps_suite.reducibility import (
    ReducibilityAtlasEntry,
    ShortcutTrial,
    TrialStatus,
)


ROOT = Path(__file__).resolve().parents[2]
PROJECT = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "computational-reducibility"
)
FIXTURE = PROJECT / "fixtures" / "supported-shortcut-trial.v0.1.json"


class ShortcutTrialTests(unittest.TestCase):
    def load_record(self) -> dict:
        return json.loads(FIXTURE.read_text(encoding="utf-8"))

    def schema_registry(self) -> Registry:
        schema_resources = []
        for path in (PROJECT / "schemas").glob("*.schema.json"):
            stored_schema = json.loads(path.read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(stored_schema)
            schema_resources.append(
                (
                    stored_schema["$id"],
                    Resource.from_contents(stored_schema),
                )
            )
        return Registry().with_resources(schema_resources)

    def test_supported_fixture_reaches_supported_gate(self) -> None:
        trial = ShortcutTrial.from_record(self.load_record())

        self.assertEqual(trial.assess(), TrialStatus.SUPPORTED_REDUCIBILITY)
        self.assertGreater(trial.shortcut_gain_log, 0)

    def test_fixture_conforms_to_json_schema(self) -> None:
        schema_path = PROJECT / "schemas" / "shortcut-trial.v0.1.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))

        Draft202012Validator(
            schema,
            registry=self.schema_registry(),
        ).validate(
            self.load_record()
        )

    def test_construction_and_training_are_amortized(self) -> None:
        trial = ShortcutTrial.from_record(self.load_record())

        self.assertAlmostEqual(trial.cost_model.baseline_per_query, 10.2)
        self.assertAlmostEqual(trial.cost_model.shortcut_per_query, 0.9)
        self.assertAlmostEqual(
            trial.shortcut_gain_log,
            2.4277482359480516,
        )

    def test_query_mismatch_invalidates_comparison(self) -> None:
        record = self.load_record()
        record["comparability"]["same_query"] = False

        self.assertEqual(
            ShortcutTrial.from_record(record).assess(),
            TrialStatus.INVALID_COMPARISON,
        )

    def test_fidelity_failure_is_not_a_shortcut(self) -> None:
        record = self.load_record()
        record["shortcut_error"] = 0.06

        self.assertEqual(
            ShortcutTrial.from_record(record).assess(),
            TrialStatus.FIDELITY_FAILURE,
        )

    def test_nonpositive_gain_is_no_observed_shortcut(self) -> None:
        record = self.load_record()
        record["cost_model"]["shortcut"]["inference"] = 2000.0

        self.assertEqual(
            ShortcutTrial.from_record(record).assess(),
            TrialStatus.NO_OBSERVED_SHORTCUT,
        )

    def test_missing_control_is_candidate_only(self) -> None:
        record = self.load_record()
        record["controls"] = record["controls"][:1]

        self.assertEqual(
            ShortcutTrial.from_record(record).assess(),
            TrialStatus.CANDIDATE_REDUCIBILITY,
        )

    def test_failed_control_blocks_positive_claim(self) -> None:
        record = self.load_record()
        record["controls"][0]["passed"] = False

        self.assertEqual(
            ShortcutTrial.from_record(record).assess(),
            TrialStatus.CONTROL_FAILURE,
        )

    def test_estimated_costs_are_candidate_only(self) -> None:
        record = self.load_record()
        record["cost_model"]["measurement_method"] = "estimated"

        self.assertEqual(
            ShortcutTrial.from_record(record).assess(),
            TrialStatus.CANDIDATE_REDUCIBILITY,
        )

    def test_positive_trial_can_create_atlas_entry(self) -> None:
        trial = ShortcutTrial.from_record(self.load_record())

        entry = ReducibilityAtlasEntry.from_trial(
            entry_id="atlas-rule110-density-h16",
            trial=trial,
            region_spec={"initial_density": [0.4, 0.6]},
            validity_scope="Synthetic Rule 110 fixtures under the declared split.",
            evidence_artifact="artifacts/rule110-density-h16.json",
        )

        self.assertEqual(
            entry.claim_status,
            TrialStatus.SUPPORTED_REDUCIBILITY,
        )
        self.assertEqual(
            entry.to_record()["claim_status"],
            "supported_reducibility",
        )
        schema_path = (
            PROJECT / "schemas" / "reducibility-atlas-entry.v0.1.schema.json"
        )
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator(
            schema,
            registry=self.schema_registry(),
        ).validate(entry.to_record())

    def test_no_shortcut_trial_cannot_create_atlas_entry(self) -> None:
        record = deepcopy(self.load_record())
        record["cost_model"]["shortcut"]["inference"] = 2000.0
        trial = ShortcutTrial.from_record(record)

        with self.assertRaisesRegex(ValueError, "cannot produce an atlas entry"):
            ReducibilityAtlasEntry.from_trial(
                entry_id="invalid-entry",
                trial=trial,
                region_spec={"all": True},
                validity_scope="Should not be created.",
                evidence_artifact="artifacts/invalid.json",
            )


if __name__ == "__main__":
    unittest.main()

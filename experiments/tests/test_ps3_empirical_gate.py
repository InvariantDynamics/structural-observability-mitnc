from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from ps_suite.ps3_empirical_gate import (
    AccessManifest,
    PS3GateStatus,
    ReproductionStatus,
    assess_equal_access,
    assess_matched_attribution,
    audit_legacy_ps3_controls,
    build_gate_report,
    compare_suite_reports,
    run_control_fixtures,
)


def minimal_report(*, rank: int = 2, chart_rank: int = 3) -> dict:
    row = {
        "true_rank": rank,
        "mrr_bd_true_rank": 1.0 / rank,
        "chart_true_rank": chart_rank,
        "mrr_chart_true_rank": 1.0 / chart_rank,
        "mof_record": {"chart_coordinates": [[0.0, 1.0]]},
        "frame_record": {
            "projection_spec": {"method": "identity"},
        },
        "calibration_record": {},
        "shadow_record": {
            "affinity_distortion": None,
            "guidance_inconsistency": None,
            "blind_set_summary": {
                "status": "not_evaluated_in_root_localization_suite"
            },
        },
    }
    return {
        "suite": "fixture",
        "base_seed": 202,
        "config_count": 1,
        "n_trials_per_config": 1,
        "scientific_contract": ["fixture"],
        "overall": {"n_trials": 1, "mean_rank": rank},
        "stratified_overall": [],
        "best_summary_rows": [],
        "summary": [],
        "interpretation_boundary": ["fixture only"],
        "rows": [row],
    }


class PS3EmpiricalGateTests(unittest.TestCase):
    def write_report(self, root: Path, name: str, report: dict) -> Path:
        path = root / name
        path.write_text(json.dumps(report, sort_keys=True), encoding="utf-8")
        return path

    def test_exact_reports_are_exact(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = minimal_report()
            saved = self.write_report(root, "saved.json", report)
            reproduced = self.write_report(root, "reproduced.json", report)

            result = compare_suite_reports(saved, reproduced)

        self.assertEqual(result["status"], ReproductionStatus.EXACT.value)
        self.assertTrue(result["primary_fields_match"])

    def test_auxiliary_chart_divergence_preserves_primary_match(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            saved_report = minimal_report()
            reproduced_report = minimal_report(chart_rank=7)
            reproduced_report["rows"][0]["mof_record"]["chart_coordinates"] = [
                [9.0, -3.0]
            ]
            saved = self.write_report(root, "saved.json", saved_report)
            reproduced = self.write_report(
                root,
                "reproduced.json",
                reproduced_report,
            )

            result = compare_suite_reports(saved, reproduced)

        self.assertEqual(
            result["status"],
            ReproductionStatus.PRIMARY_MATCH_AUXILIARY_DIVERGENCE.value,
        )
        self.assertEqual(result["difference_groups"]["chart_true_rank"], 1)
        self.assertTrue(result["primary_fields_match"])

    def test_primary_rank_mismatch_fails_reproduction(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            saved = self.write_report(root, "saved.json", minimal_report(rank=2))
            reproduced = self.write_report(
                root,
                "reproduced.json",
                minimal_report(rank=4),
            )

            result = compare_suite_reports(saved, reproduced)

        self.assertEqual(
            result["status"],
            ReproductionStatus.PRIMARY_MISMATCH.value,
        )
        self.assertFalse(result["primary_fields_match"])

    def test_equal_access_detects_a_seed_difference(self) -> None:
        left = AccessManifest("task", ("case",), ("scale",), (202,))
        right = AccessManifest("task", ("case",), ("scale",), (203,))

        result = assess_equal_access(left, right)

        self.assertFalse(result.passes)

    def test_matched_attribution_requires_uncertainty_clear_threshold(self) -> None:
        supported = assess_matched_attribution(
            baseline_losses=(0.1, 0.1, 0.1, 0.1),
            sham_losses=(0.11, 0.12, 0.10, 0.11),
            restricted_losses=(0.5, 0.52, 0.48, 0.51),
            minimum_effect=0.2,
            bootstrap_seed=4,
        )
        contested = assess_matched_attribution(
            baseline_losses=(0.1, 0.1, 0.1, 0.1),
            sham_losses=(0.11, 0.12, 0.10, 0.11),
            restricted_losses=(0.12, 0.13, 0.11, 0.12),
            minimum_effect=0.2,
            bootstrap_seed=4,
        )

        self.assertTrue(supported.supported)
        self.assertFalse(contested.supported)

    def test_all_four_control_contract_fixtures_pass(self) -> None:
        result = run_control_fixtures()

        self.assertTrue(result["all_pass"])
        self.assertEqual(
            set(result["fixtures"]),
            {
                "task_preserving_abstraction",
                "equal_access",
                "null_direction",
                "matched_attribution",
            },
        )

    def test_legacy_identity_suite_does_not_pass_ps3_audit(self) -> None:
        result = audit_legacy_ps3_controls(minimal_report())

        self.assertFalse(result["all_ps3_requirements_present"])
        self.assertEqual(result["projection_methods"], ["identity"])
        self.assertFalse(result["checks"]["matched_attribution_control_passed"])

    def test_gate_fails_closed_after_reproduction_and_fixture_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = minimal_report()
            saved = self.write_report(root, "saved.json", report)
            reproduced = self.write_report(root, "reproduced.json", report)

            result = build_gate_report(saved, reproduced)

        self.assertEqual(
            result["gate_status"],
            PS3GateStatus.NOT_ESTABLISHED.value,
        )
        self.assertEqual(
            result["bounded_warrant"],
            "INTERNAL_V4_4_PRIMARY_METRICS_REEXECUTED",
        )


if __name__ == "__main__":
    unittest.main()

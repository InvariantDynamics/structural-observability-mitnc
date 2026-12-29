from __future__ import annotations

import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DECISION = (
    REPO_ROOT
    / "meta"
    / "decisions"
    / "2026-08-computational-reducibility-canonical-promotion.md"
)
FORMAL_SPEC = (
    REPO_ROOT
    / "projects"
    / "structural-observability-theory"
    / "computational-reducibility"
    / "formal-spec.md"
)
PROJECT_README = (
    REPO_ROOT / "projects" / "structural-observability-theory" / "README.md"
)
MODULE_README = FORMAL_SPEC.parent / "README.md"


class ComputationalReducibilityCanonicalPromotionTests(unittest.TestCase):
    def test_decision_binds_exact_reviewed_evidence(self) -> None:
        decision = DECISION.read_text(encoding="utf-8")

        for value in (
            "**Status:** Accepted",
            "Canonical methodological contract; not a new ontological",
            "45b39c0cf08a16f044124259b87f095ae71ce2ed",
            "145997c77c79644c924bf4dd2f8bf19e8d52e82f",
            "eca_rule90_generator_validation_0735c3592995e74f",
            "be6f77bf2198ab2a702423e4d60ab4b1a5a4331a9ab9eeae8924d6225116895b",
            "eca_rule90_analysis_spec_0b2fa33970e26b44",
            "29ac1ce771a6673203024189ed515531616c37dc7659fc80cdcbf377ba796382",
            "eca_rule90_calibration_lock_f3f8f2b291788351",
            "9feb11e64a65bbe31627aa05586627e3675ca665687ccd9b4d43ced319b379df",
            "eca_rule90_held_out_b617ae96334876ad",
            "3a04dbbcaa0c60ddb88790ff365d5e5a8b044cd87153f84f5e1ed881f575f393",
            "63d9393544ac898d880f40a87bdc4ee7c3e2df714797021b8a0ed2cb18e105e5",
            "outside_git_operator_custody:2026-08-05",
            "eca-v0.3-rule90-h32",
            "eca-v0.3-rule90-h256",
            "scientific_claim_ready = false",
        ):
            self.assertIn(value, decision)

    def test_formal_contract_is_canonical_but_not_global(self) -> None:
        formal_spec = FORMAL_SPEC.read_text(encoding="utf-8")

        self.assertIn("**Status:** canonical methodological contract", formal_spec)
        self.assertIn("does not add or redefine an ontological primitive", formal_spec)
        self.assertIn("a global reducibility classification", formal_spec)
        self.assertIn("validation of Projection Shadow", formal_spec)
        self.assertNotIn("**Status:** proposed extension; non-canonical", formal_spec)

    def test_canonical_indices_expose_the_same_bounded_classification(self) -> None:
        context = (REPO_ROOT / "CONTEXT.md").read_text(encoding="utf-8")
        projects = (REPO_ROOT / "PROJECTS.md").read_text(encoding="utf-8")
        project_readme = PROJECT_README.read_text(encoding="utf-8")
        module_readme = MODULE_README.read_text(encoding="utf-8")

        self.assertIn("## Canonical methodological extensions", context)
        self.assertIn("not a global reducibility classification", context)
        self.assertIn("computational-reducibility/", projects)
        self.assertIn("## Canonical methodological extensions", project_readme)
        self.assertIn(
            "**Status:** canonical Structural Observability methodological contract",
            module_readme,
        )


if __name__ == "__main__":
    unittest.main()

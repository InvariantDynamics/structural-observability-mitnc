from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
VERIFY_SCRIPT = ROOT / "experiments/scripts/verify_ps3_guidance_adapter_rehearsal.py"
REFERENCE = (
    ROOT
    / "experiments/contracts/ps3_constructed_guidance_adapter_v4_4_6_rehearsal_reference.json"
)
RAW_DIR = ROOT.parent / "ps3-v4.4.6-adapter-rehearsal-seed303"


def load_verification_script():
    spec = importlib.util.spec_from_file_location(
        "verify_ps3_guidance_adapter_rehearsal",
        VERIFY_SCRIPT,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load PS-3 adapter rehearsal verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PS3GuidanceAdapterRehearsalVerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.verifier = load_verification_script()
        cls.reference = json.loads(REFERENCE.read_text(encoding="utf-8"))

    def test_missing_raw_directory_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            errors = self.verifier.validate_rehearsal(Path(temporary), self.reference)
        self.assertTrue(errors)
        self.assertTrue(any(err.startswith("missing_raw_file:") for err in errors))

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_preserved_rehearsal_matches_reference(self) -> None:
        errors = self.verifier.validate_rehearsal(RAW_DIR, self.reference)

        self.assertEqual(errors, [])

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_scientific_result_mutation_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "raw"
            shutil.copytree(RAW_DIR, candidate)
            report_path = candidate / "rehearsal-report.json"
            report = json.loads(report_path.read_text(encoding="utf-8"))
            report["scientific_result_emitted"] = True
            report_path.write_text(
                json.dumps(report, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )

            errors = self.verifier.validate_rehearsal(candidate, self.reference)

        self.assertIn("raw_file_hash_mismatch:rehearsal-report.json", errors)
        self.assertIn("rehearsal_report_mismatch", errors)

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_heldout_access_mutation_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "raw"
            shutil.copytree(RAW_DIR, candidate)
            report_path = candidate / "rehearsal-report.json"
            report = json.loads(report_path.read_text(encoding="utf-8"))
            report["heldout_access_in_this_rehearsal"]["seed_606"] = True
            report_path.write_text(
                json.dumps(report, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )

            errors = self.verifier.validate_rehearsal(candidate, self.reference)

        self.assertIn("raw_file_hash_mismatch:rehearsal-report.json", errors)
        self.assertIn("rehearsal_report_mismatch", errors)


if __name__ == "__main__":
    unittest.main()

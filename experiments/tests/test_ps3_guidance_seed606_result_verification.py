from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
VERIFY_SCRIPT = ROOT / "experiments/scripts/verify_ps3_guidance_seed606_result.py"
REFERENCE = (
    ROOT
    / "experiments/contracts/ps3_constructed_guidance_seed606_v4_4_7_reference.json"
)
RAW_DIR = ROOT.parent / "ps3-v4.4.7-constructed-guidance-seed606"


def load_verification_script():
    spec = importlib.util.spec_from_file_location(
        "verify_ps3_guidance_seed606_result",
        VERIFY_SCRIPT,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load seed-606 result verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PS3GuidanceSeed606ResultVerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.verifier = load_verification_script()
        cls.reference = json.loads(REFERENCE.read_text(encoding="utf-8"))

    def test_missing_raw_directory_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            errors = self.verifier.validate_result(Path(temporary), self.reference)
        self.assertTrue(errors)

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_preserved_result_matches_reference(self) -> None:
        errors = self.verifier.validate_result(RAW_DIR, self.reference)

        self.assertEqual(errors, [])

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_rerun_authorization_mutation_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "raw"
            shutil.copytree(RAW_DIR, candidate)
            path = candidate / "execution-state.json"
            state = json.loads(path.read_text(encoding="utf-8"))
            state["rerun_authorized"] = True
            path.write_text(
                json.dumps(state, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )

            errors = self.verifier.validate_result(candidate, self.reference)

        self.assertIn("raw_file_hash_mismatch:execution-state.json", errors)
        self.assertIn("execution_state_mismatch", errors)

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_result_status_mutation_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "raw"
            shutil.copytree(RAW_DIR, candidate)
            path = candidate / "constructed-guidance-report.json"
            report = json.loads(path.read_text(encoding="utf-8"))
            report["analysis"][
                "gate_status"
            ] = "internal_constructed_ps3_candidate_contested"
            path.write_text(
                json.dumps(report, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )

            errors = self.verifier.validate_result(candidate, self.reference)

        self.assertIn(
            "raw_file_hash_mismatch:constructed-guidance-report.json",
            errors,
        )
        self.assertIn("analysis_result_mismatch", errors)
        self.assertIn("state_report_binding_mismatch", errors)

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_extra_raw_file_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "raw"
            shutil.copytree(RAW_DIR, candidate)
            (candidate / "unexpected.json").write_text("{}\n", encoding="utf-8")

            errors = self.verifier.validate_result(candidate, self.reference)

        self.assertIn("raw_file_set_mismatch", errors)


if __name__ == "__main__":
    unittest.main()

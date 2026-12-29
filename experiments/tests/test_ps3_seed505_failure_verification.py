from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
VERIFY_SCRIPT = ROOT / "experiments/scripts/verify_ps3_seed505_failure.py"
REFERENCE = (
    ROOT
    / "experiments/contracts/ps3_constructed_guidance_v4_4_5_failure_reference.json"
)
RAW_DIR = ROOT.parent / "ps3-v4.4.5-constructed-guidance-seed505"


def load_verification_script():
    spec = importlib.util.spec_from_file_location(
        "verify_ps3_seed505_failure",
        VERIFY_SCRIPT,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load seed-505 failure verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PS3Seed505FailureVerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.verifier = load_verification_script()
        cls.reference = json.loads(REFERENCE.read_text(encoding="utf-8"))

    def test_missing_raw_directory_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            errors = self.verifier.validate_failure(Path(temporary), self.reference)
        self.assertTrue(errors)
        self.assertTrue(any(err.startswith("missing_raw_file:") for err in errors))

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_preserved_failure_matches_reference(self) -> None:
        errors = self.verifier.validate_failure(RAW_DIR, self.reference)

        self.assertEqual(errors, [])

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_rerun_authorization_mutation_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "raw"
            shutil.copytree(RAW_DIR, candidate)
            state_path = candidate / "execution-state.json"
            state = json.loads(state_path.read_text(encoding="utf-8"))
            state["rerun_authorized"] = True
            state_path.write_text(
                json.dumps(state, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )

            errors = self.verifier.validate_failure(candidate, self.reference)

        self.assertIn("raw_file_hash_mismatch:execution-state.json", errors)
        self.assertIn("execution_state_mismatch", errors)

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_injected_scientific_result_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "raw"
            shutil.copytree(RAW_DIR, candidate)
            (candidate / "constructed-guidance-report.json").write_text(
                "{}\n",
                encoding="utf-8",
            )

            errors = self.verifier.validate_failure(candidate, self.reference)

        self.assertIn(
            "prohibited_result_file:constructed-guidance-report.json",
            errors,
        )


if __name__ == "__main__":
    unittest.main()

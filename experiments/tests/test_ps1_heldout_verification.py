from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
VERIFY_SCRIPT = ROOT / "experiments/scripts/verify_ps1_heldout_confirmation.py"
REFERENCE = (
    ROOT / "experiments/contracts/ps1_heldout_confirmation_v4_4_4_reference.json"
)
RAW_DIR = ROOT.parent / "ps1-v4.4.4-heldout-confirmation-seed404"


def load_verification_script():
    spec = importlib.util.spec_from_file_location(
        "verify_ps1_heldout_confirmation",
        VERIFY_SCRIPT,
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load held-out verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PS1HeldoutVerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.verifier = load_verification_script()
        cls.reference = json.loads(REFERENCE.read_text(encoding="utf-8"))

    def test_missing_raw_directory_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            errors = self.verifier.validate_raw_execution(Path(temporary), self.reference)
        self.assertTrue(errors)
        self.assertTrue(any(err.startswith("missing_raw_file:") for err in errors))

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_preserved_execution_matches_reference(self) -> None:
        errors = self.verifier.validate_raw_execution(RAW_DIR, self.reference)

        self.assertEqual(errors, [])

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_execution_count_mutation_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "raw"
            shutil.copytree(RAW_DIR, candidate)
            state_path = candidate / "execution-state.json"
            state = json.loads(state_path.read_text(encoding="utf-8"))
            state["execution_count"] = 2
            state_path.write_text(
                json.dumps(state, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )

            errors = self.verifier.validate_raw_execution(candidate, self.reference)

        self.assertIn("raw_file_hash_mismatch:execution-state.json", errors)
        self.assertIn("execution_state_mismatch", errors)

    @unittest.skipUnless(RAW_DIR.is_dir(), f"external out-of-tree raw artifact directory absent: {RAW_DIR}")
    def test_core_row_seed_mutation_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "raw"
            shutil.copytree(RAW_DIR, candidate)
            core_path = candidate / "frozen-suite-report.json"
            core = json.loads(core_path.read_text(encoding="utf-8"))
            core["rows"][0]["seed_graph"] = 405
            core_path.write_text(
                json.dumps(core, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )

            errors = self.verifier.validate_raw_execution(candidate, self.reference)

        self.assertIn("raw_file_hash_mismatch:frozen-suite-report.json", errors)
        self.assertIn("row_seed_mismatch:0:0", errors)


if __name__ == "__main__":
    unittest.main()

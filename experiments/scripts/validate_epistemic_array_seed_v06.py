#!/usr/bin/env python3
"""Validate the Epistemic Array evidence seed v0.6 package."""

from __future__ import annotations

import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from ps_suite.epistemic_array_seed_v06 import PACKAGE_RELATIVE, validate_epistemic_array_seed_v06


def main() -> int:
    result = validate_epistemic_array_seed_v06(ROOT / PACKAGE_RELATIVE, ROOT)
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

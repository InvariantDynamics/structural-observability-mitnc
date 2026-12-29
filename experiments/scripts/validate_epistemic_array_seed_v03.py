#!/usr/bin/env python3
"""Validate Epistemic Array evidence seed v0.3."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))

from ps_suite.epistemic_array_seed_v03 import (  # noqa: E402
    PACKAGE_RELATIVE,
    validate_epistemic_array_seed_v03,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate the provenance-bound v0.3 Epistemic Array rebuild.")
    parser.add_argument("--package", type=Path, default=ROOT / PACKAGE_RELATIVE)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    args = parser.parse_args()
    result = validate_epistemic_array_seed_v03(args.package, args.repo_root)
    print(json.dumps(result, indent=2, sort_keys=True))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

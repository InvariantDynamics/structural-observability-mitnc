#!/usr/bin/env python3
"""Validate the MOF-1 / MOF-2 / MOF-3 internal adjudication."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))

from ps_suite.critical_band_mof123_internal_adjudication import (  # noqa: E402
    PACKAGE_RELATIVE,
    validate_critical_band_mof123_internal_adjudication,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate the hash-bound MOF family internal adjudication.")
    parser.add_argument("--package", type=Path, default=ROOT / PACKAGE_RELATIVE)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    args = parser.parse_args()
    result = validate_critical_band_mof123_internal_adjudication(args.package, args.repo_root)
    print(json.dumps(result, indent=2, sort_keys=True))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

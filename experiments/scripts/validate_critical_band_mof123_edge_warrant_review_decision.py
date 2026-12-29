#!/usr/bin/env python3
"""Validate the accepted MOF-family edge-warrant review decision."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.critical_band_mof123_edge_warrant_review_decision import (  # noqa: E402
    PACKAGE_RELATIVE,
    validate_critical_band_mof123_edge_warrant_review_decision,
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate accept-all-eleven review completion without integrating warrants."
    )
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--package", type=Path)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    package = args.package.resolve() if args.package else root / PACKAGE_RELATIVE
    result = validate_critical_band_mof123_edge_warrant_review_decision(package, root)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

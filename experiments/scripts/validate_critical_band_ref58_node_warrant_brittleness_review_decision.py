#!/usr/bin/env python3
"""Validate the accepted REF-5 / REF-8 node-warrant and brittleness decision."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.critical_band_ref58_node_warrant_brittleness_review_decision import (  # noqa: E402
    PACKAGE_RELATIVE,
    validate_ref58_node_warrant_brittleness_review_decision_package,
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate acceptance of all thirteen items without applying changes."
    )
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--package", type=Path)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    package = args.package.resolve() if args.package else root / PACKAGE_RELATIVE
    result = validate_ref58_node_warrant_brittleness_review_decision_package(
        package, root
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())


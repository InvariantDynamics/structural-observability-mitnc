#!/usr/bin/env python3
"""Validate the accepted node-warrant and brittleness review decision."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.ps3_natural_frame_methods_node_warrant_brittleness_review_decision import (  # noqa: E402
    validate_node_warrant_brittleness_review_decision_package,
)

DEFAULT_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "ps3-natural-frame-methods-node-warrant-brittleness-review-decision-v0.1"
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate the accepted review decision without applying it.")
    parser.add_argument("--package", type=Path, default=DEFAULT_PACKAGE)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    args = parser.parse_args()
    result = validate_node_warrant_brittleness_review_decision_package(args.package, args.repo_root)
    print(json.dumps(result, indent=2, sort_keys=True))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

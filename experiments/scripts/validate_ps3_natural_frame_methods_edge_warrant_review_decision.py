#!/usr/bin/env python3
"""Validate the accepted PS-3 natural-frame methods warrant-review decision."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.ps3_natural_frame_methods_edge_warrant_review_decision import (  # noqa: E402
    validate_edge_warrant_review_decision_package,
)

DEFAULT_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "ps3-natural-frame-methods-edge-warrant-review-decision-v0.1"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Validate accepted warrant recommendations without granting warrants."
        )
    )
    parser.add_argument("--package", type=Path, default=DEFAULT_PACKAGE)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = validate_edge_warrant_review_decision_package(
        args.package,
        args.repo_root,
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

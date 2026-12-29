#!/usr/bin/env python3
"""Validate the pending PS-3 methods source-matching review package."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.ps3_natural_frame_methods_source_matching_review import (  # noqa: E402
    validate_source_matching_review_package,
)

DEFAULT_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "ps3-natural-frame-methods-source-matching-review-v0.1"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate the search-free methods source-matching review."
    )
    parser.add_argument("--package", type=Path, default=DEFAULT_PACKAGE)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    validation = validate_source_matching_review_package(
        args.package,
        args.repo_root,
    )
    print(json.dumps(validation, indent=2, sort_keys=True))
    if not validation["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()


#!/usr/bin/env python3
"""Validate the pending REF-5 / REF-8 node-warrant and brittleness review."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.critical_band_ref58_node_warrant_brittleness_review import (  # noqa: E402
    validate_ref58_node_warrant_brittleness_review_package,
)

DEFAULT_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "critical-band-node-warrant-brittleness-review-ref-5-ref-8-v0.1"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate thirteen pending REF-5 / REF-8 warrant and brittleness recommendations."
    )
    parser.add_argument("--package", type=Path, default=DEFAULT_PACKAGE)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = validate_ref58_node_warrant_brittleness_review_package(
        args.package,
        args.repo_root,
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Validate the pending MOF-1/MOF-2/MOF-3 node-warrant and brittleness review."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "src"))

from ps_suite.critical_band_mof123_node_warrant_brittleness_review import (  # noqa: E402
    validate_mof123_node_warrant_brittleness_review_package,
)


DEFAULT_PACKAGE = ROOT / "projects/structural-observability-theory/research-monograph/critical-band-node-warrant-brittleness-review-mof-1-mof-2-mof-3-v0.1"


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate seventeen pending MOF-1/MOF-2/MOF-3 claim, node, and brittleness recommendations.")
    parser.add_argument("--package", type=Path, default=DEFAULT_PACKAGE)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    args = parser.parse_args()
    result = validate_mof123_node_warrant_brittleness_review_package(args.package, args.repo_root)
    print(json.dumps(result, indent=2, sort_keys=True))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

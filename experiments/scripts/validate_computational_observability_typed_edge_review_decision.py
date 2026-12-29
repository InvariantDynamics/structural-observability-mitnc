#!/usr/bin/env python3
"""Validate the accepted computational-observability edge-review decision."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from ps_suite.computational_observability_typed_edge_review_decision import (
    PACKAGE_RELATIVE,
    validate_computational_observability_typed_edge_review_decision,
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--package", type=Path)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    package = args.package.resolve() if args.package else root / PACKAGE_RELATIVE
    result = validate_computational_observability_typed_edge_review_decision(
        package, root
    )
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

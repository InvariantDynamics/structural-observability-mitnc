#!/usr/bin/env python3
"""Validate the locked, dataset-unbound PS-3 natural-frame design."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.ps3_natural_frame_empirical_contract import (  # noqa: E402
    validate_contract,
)

DEFAULT_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "ps3-natural-frame-empirical-design-v0.1"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate the result-free PS-3 natural-frame design."
    )
    parser.add_argument("--package", type=Path, default=DEFAULT_PACKAGE)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    validation = validate_contract(args.package, args.repo_root)
    print(json.dumps(validation, indent=2, sort_keys=True))
    if not validation["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()


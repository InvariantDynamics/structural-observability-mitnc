#!/usr/bin/env python3
"""Execute the locked seed-606 constructed PS-3 design exactly once."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.ps3_constructed_guidance_heldout_execution import (  # noqa: E402
    execute_guidance_once,
)

CONTRACT_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "ps3-constructed-guidance-heldout-v0.1"
)
READINESS_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "ps3-constructed-guidance-heldout-execution-readiness-v0.1"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Consume the locked seed-606 PS-3 design once."
    )
    parser.add_argument("--contract-package", type=Path, default=CONTRACT_PACKAGE)
    parser.add_argument("--readiness-package", type=Path, default=READINESS_PACKAGE)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--authorize-seed606-once", required=True)
    parser.add_argument("--authorizing-instruction", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output = execute_guidance_once(
        contract_package_dir=args.contract_package,
        readiness_package_dir=args.readiness_package,
        repo_root=args.repo_root,
        output_dir=args.output_dir,
        authorization=args.authorize_seed606_once,
        authorizing_instruction=args.authorizing_instruction,
    )
    print(output)


if __name__ == "__main__":
    main()

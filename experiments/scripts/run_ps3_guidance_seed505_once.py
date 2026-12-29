#!/usr/bin/env python3
"""Execute the locked seed-505 constructed PS-3 design exactly once."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.ps3_constructed_guidance_execution import (  # noqa: E402
    execute_guidance_once,
)

DEFAULT_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "ps3-constructed-guidance-attribution-v0.1"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Consume the locked seed-505 PS-3 design once."
    )
    parser.add_argument("--package", type=Path, default=DEFAULT_PACKAGE)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--authorize-seed505-once", required=True)
    parser.add_argument("--authorizing-instruction", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output = execute_guidance_once(
        package_dir=args.package,
        repo_root=args.repo_root,
        output_dir=args.output_dir,
        authorization=args.authorize_seed505_once,
        authorizing_instruction=args.authorizing_instruction,
    )
    print(output)


if __name__ == "__main__":
    main()

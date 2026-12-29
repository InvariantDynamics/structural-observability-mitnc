#!/usr/bin/env python3
"""Run the additive PS-3 adapter against non-held-out seed 303."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.ps3_constructed_guidance_adapter import (  # noqa: E402
    execute_nonheldout_adapter_rehearsal,
)

PS3_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "ps3-constructed-guidance-attribution-v0.1"
)
PS1_PACKAGE = (
    ROOT
    / "projects"
    / "structural-observability-theory"
    / "research-monograph"
    / "ps1-constructed-collapse-calibration-v0.1"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Rehearse the v4.4.6 adapter on previously used seed 303."
    )
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--ps3-package", type=Path, default=PS3_PACKAGE)
    parser.add_argument("--ps1-package", type=Path, default=PS1_PACKAGE)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output = execute_nonheldout_adapter_rehearsal(
        repo_root=args.repo_root,
        output_dir=args.output_dir,
        ps3_package_dir=args.ps3_package,
        ps1_package_dir=args.ps1_package,
    )
    print(output)


if __name__ == "__main__":
    main()

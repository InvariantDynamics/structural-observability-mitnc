#!/usr/bin/env python3
"""Validate the locked MOF-family typed source-edge proposal package."""

from __future__ import annotations

import json
from pathlib import Path

from ps_suite.critical_band_mof123_typed_edge_proposals import (
    PACKAGE_RELATIVE,
    validate_critical_band_mof123_typed_edge_proposals,
)


ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    result = validate_critical_band_mof123_typed_edge_proposals(ROOT / PACKAGE_RELATIVE, ROOT)
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

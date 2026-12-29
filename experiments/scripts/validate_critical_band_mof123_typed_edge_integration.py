#!/usr/bin/env python3
"""Validate the locked MOF-family typed source-edge integration overlay."""

from __future__ import annotations

import json
from pathlib import Path

from ps_suite.critical_band_mof123_typed_edge_integration import (
    PACKAGE_RELATIVE,
    validate_critical_band_mof123_typed_edge_integration,
)


ROOT = Path(__file__).resolve().parents[2]


if __name__ == "__main__":
    result = validate_critical_band_mof123_typed_edge_integration(ROOT / PACKAGE_RELATIVE, ROOT)
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["valid"] else 1)

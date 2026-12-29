#!/usr/bin/env python3
"""Validate the locked pending MOF-family edge-warrant review."""

from __future__ import annotations

import json
from pathlib import Path

from ps_suite.critical_band_mof123_edge_warrant_review import (
    PACKAGE_RELATIVE,
    validate_critical_band_mof123_edge_warrant_review,
)


ROOT = Path(__file__).resolve().parents[2]


if __name__ == "__main__":
    result = validate_critical_band_mof123_edge_warrant_review(ROOT / PACKAGE_RELATIVE, ROOT)
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["valid"] else 1)

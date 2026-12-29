#!/usr/bin/env python3
"""Validate the accepted COMPOBS-1 relation-warrant integration artifact."""

from __future__ import annotations

import json
from pathlib import Path

from ps_suite.computational_observability_edge_warrant_integration import (
    PACKAGE_RELATIVE,
    validate_computational_observability_edge_warrant_integration,
)


ROOT = Path(__file__).resolve().parents[2]


if __name__ == "__main__":
    result = validate_computational_observability_edge_warrant_integration(
        ROOT / PACKAGE_RELATIVE,
        ROOT,
    )
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["valid"] else 1)

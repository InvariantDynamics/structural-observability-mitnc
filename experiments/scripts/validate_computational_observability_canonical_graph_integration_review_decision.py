#!/usr/bin/env python3
"""Validate the accepted COMPOBS-1 canonical graph-integration decision."""

from __future__ import annotations

import json
from pathlib import Path

from ps_suite.computational_observability_canonical_graph_integration_review_decision import (
    PACKAGE_RELATIVE,
    validate_computational_observability_canonical_graph_integration_review_decision,
)


ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    result = validate_computational_observability_canonical_graph_integration_review_decision(
        ROOT / PACKAGE_RELATIVE,
        ROOT,
    )
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

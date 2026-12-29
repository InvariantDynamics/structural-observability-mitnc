#!/usr/bin/env python3
"""Validate the pending COMPOBS-1 canonical graph-integration review."""

from __future__ import annotations

import json
from pathlib import Path

from ps_suite.computational_observability_canonical_graph_integration_review import (
    PACKAGE_RELATIVE,
    validate_computational_observability_canonical_graph_integration_review,
)


ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    result = validate_computational_observability_canonical_graph_integration_review(
        ROOT / PACKAGE_RELATIVE,
        ROOT,
    )
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Validate the computational-observability node adjudication package."""

from __future__ import annotations

import json
from pathlib import Path
import sys

from ps_suite.computational_observability_node_adjudication import (
    PACKAGE_RELATIVE,
    validate_computational_observability_node_adjudication,
)


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    result = validate_computational_observability_node_adjudication(
        root / PACKAGE_RELATIVE, root
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())

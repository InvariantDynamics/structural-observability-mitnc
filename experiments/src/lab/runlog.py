from __future__ import annotations

import json
import os
import platform
import sys
import time
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from typing import Optional, Dict


def _fingerprint() -> dict[str, Any]:
    return {
        'time_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'python': platform.python_version(),
        'platform': platform.platform(),
        'hostname': platform.node(),
        'git_commit': _safe(['git', 'rev-parse', 'HEAD']),
        'git_status': _safe(['git', 'status', '--porcelain']),
        'pip_freeze': _safe(['python3', '-m', 'pip', 'freeze']),
    }


def _safe(cmd: list[str]) -> str:
    try:
        return subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True).strip()
    except Exception:
        return ''


def _ensure_matplotlib_defaults():
    try:
        import matplotlib
        import matplotlib.pyplot as plt
        plt.rcParams["figure.facecolor"] = "white"
        plt.rcParams["axes.facecolor"] = "white"
        plt.rcParams["savefig.facecolor"] = "white"
        plt.rcParams["savefig.transparent"] = False
    except Exception:
        return


@dataclass
class Run:
    root: Path
    name: str
    seed: int = 7
    params: Optional[Dict[str, Any]] = None

    run_id: str = ''
    run_dir: Path = Path('.')

    def start(self) -> "Run":
        _ensure_matplotlib_defaults()
        self.run_id = time.strftime("%Y%m%d_%H%M%S")
        safe_name = self.name.replace(" ", "_")
        self.run_dir = self.root / "artifacts" / f"{self.run_id}__{safe_name}"
        self.run_dir.mkdir(parents=True, exist_ok=True)
        self.save_json("run.json", {"run_id": self.run_id, **_fingerprint()})
        return self

    def path(self, relpath: str) -> Path:
        p = self.run_dir / relpath
        p.parent.mkdir(parents=True, exist_ok=True)
        return p

    def save_json(self, relpath: str, data: Any) -> Path:
        p = self.path(relpath)
        p.write_text(json.dumps(data, indent=2, sort_keys=True))
        return p

    def save_text(self, relpath: str, text: str) -> Path:
        p = self.path(relpath)
        p.write_text(text)
        return p

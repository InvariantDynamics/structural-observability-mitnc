"""Additive PS-3-to-PS-1 measurement adapter and non-held-out rehearsal.

This module repairs the interface mismatch observed after seed-505 access.  It
does not authorize another held-out execution and emits no PS-3 effect result.
"""

from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

from ._types import ExperimentConfig

ADAPTER_VERSION = "v4.4.6-ps3-constructed-guidance-adapter"
REHEARSAL_BASE_SEED = 303
PROHIBITED_REHEARSAL_SEEDS = frozenset({505, 606})
EXPECTED_CONFIG_COUNT = 8
EXPECTED_PAIRS_PER_CONFIG = 4
EXPECTED_ROW_COUNT = EXPECTED_CONFIG_COUNT * EXPECTED_PAIRS_PER_CONFIG
EXPECTED_PS1_PREREGISTRATION_SHA256 = (
    "f7d55d406dd485203d99e51305db83b915901a6982d6cce54caa6895d9516097"
)
EXPECTED_PS3_PREREGISTRATION_SHA256 = (
    "df646ac72cb378c8c82772049a065072c3b434943d0d2dc239df4fd9d4e2726d"
)
EXPECTED_MEASUREMENT_SOURCE_SHA256 = (
    "39b056417378aa8edc472ad7f11239d62c392bee76c8048742bff23273d7fc0a"
)
MEASUREMENT_GATE_VALUES = {
    "minimum_full_observation_distance": 0.05,
    "minimum_sham_observation_distance": 0.05,
    "maximum_restricted_absolute_difference": 1e-12,
}
EXPECTED_FRAMES = {
    "full": [0, 1, 2, 3, 4],
    "task_preserving_sham": [0, 1, 2],
    "task_relevant_restricted": [2, 3, 4],
}

CaseRunner = Callable[..., dict[str, Any]]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _write_json(path: Path, value: Any) -> None:
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def build_measurement_compatible_preregistration(
    ps3_preregistration: Mapping[str, Any],
    ps1_preregistration: Mapping[str, Any],
) -> dict[str, Any]:
    """Return a copy exposing the frozen PS-1 row-builder gate interface."""

    source_gates = ps1_preregistration.get("decision_gates", {})
    observed_values = {name: source_gates.get(name) for name in MEASUREMENT_GATE_VALUES}
    if observed_values != MEASUREMENT_GATE_VALUES:
        raise ValueError("frozen PS-1 measurement gate values do not match v4.4.6")

    ps3_gates = ps3_preregistration.get("decision_gates")
    if not isinstance(ps3_gates, Mapping):
        raise ValueError("PS-3 decision_gates must be a mapping")
    collisions = set(ps3_gates).intersection(MEASUREMENT_GATE_VALUES)
    if collisions:
        raise ValueError(
            "PS-3 causal gates collide with adapter-owned measurement gates: "
            + ",".join(sorted(collisions))
        )

    adapted = deepcopy(dict(ps3_preregistration))
    adapted["decision_gates"] = {
        **deepcopy(dict(ps3_gates)),
        **MEASUREMENT_GATE_VALUES,
    }
    adapted["measurement_adapter"] = {
        "version": ADAPTER_VERSION,
        "source_contract": (
            "projects/structural-observability-theory/research-monograph/"
            "ps1-constructed-collapse-calibration-v0.1/preregistration.json"
        ),
        "source_contract_sha256": EXPECTED_PS1_PREREGISTRATION_SHA256,
        "injected_gate_values": dict(MEASUREMENT_GATE_VALUES),
        "ps3_causal_gate_values_unchanged": True,
    }
    return adapted


def run_nonheldout_rehearsal_rows(
    ps3_preregistration: Mapping[str, Any],
    ps1_preregistration: Mapping[str, Any],
    *,
    rehearsal_base_seed: int = REHEARSAL_BASE_SEED,
    configs: Sequence[ExperimentConfig] | None = None,
    case_runner: CaseRunner | None = None,
) -> list[dict[str, Any]]:
    """Exercise the production row path only on the previously used seed 303."""

    if rehearsal_base_seed in PROHIBITED_REHEARSAL_SEEDS:
        raise PermissionError("held-out seeds are prohibited in adapter rehearsal")
    if rehearsal_base_seed != REHEARSAL_BASE_SEED:
        raise ValueError("v4.4.6 rehearsal is fixed to the previously used seed 303")

    from .ps1_constructed_collapse import _select_configs, run_calibration_case
    from .scenarios import structural_observability_pilot_configs

    selected_configs = (
        list(configs)
        if configs is not None
        else _select_configs(
            structural_observability_pilot_configs(), EXPECTED_CONFIG_COUNT
        )
    )
    if len(selected_configs) != EXPECTED_CONFIG_COUNT:
        raise ValueError("adapter rehearsal requires exactly eight configurations")

    adapted = build_measurement_compatible_preregistration(
        ps3_preregistration,
        ps1_preregistration,
    )
    runner = case_runner or run_calibration_case
    rows: list[dict[str, Any]] = []
    for config_id, config in enumerate(selected_configs):
        for pair_index in range(EXPECTED_PAIRS_PER_CONFIG):
            seed_graph = rehearsal_base_seed + (config_id * 10000) + (pair_index * 17)
            rows.append(
                runner(
                    config=config,
                    config_id=config_id,
                    pair_index=pair_index,
                    seed_graph=seed_graph,
                    seed_telemetry=seed_graph + 5,
                    preregistration=adapted,
                )
            )
    return rows


def summarize_rehearsal_rows(rows: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Validate row construction without computing a PS-3 scientific effect."""

    expected_grid = {
        (config_id, pair_index)
        for config_id in range(EXPECTED_CONFIG_COUNT)
        for pair_index in range(EXPECTED_PAIRS_PER_CONFIG)
    }
    observed_grid: set[tuple[int, int]] = set()
    row_contract_valid = True
    construction_valid_count = 0
    identical_mask_count = 0
    full_distinguished_count = 0
    sham_preserved_count = 0
    restricted_collapsed_count = 0

    for row in rows:
        try:
            config_id = int(row["config_id"])
            pair_index = int(row["pair_index"])
            seed_graph = REHEARSAL_BASE_SEED + (config_id * 10000) + (pair_index * 17)
            frames = row["frames"]
            observed_frames = {
                name: list(frames[name]["retained_metric_indices"])
                for name in EXPECTED_FRAMES
            }
            row_contract_valid = row_contract_valid and bool(
                int(row["seed_graph"]) == seed_graph
                and int(row["seed_telemetry"]) == seed_graph + 5
                and observed_frames == EXPECTED_FRAMES
            )
            observed_grid.add((config_id, pair_index))
            construction_valid_count += int(bool(row["construction_valid"]))
            identical_mask_count += int(bool(row["all_missing_masks_identical"]))
            task_distinction = row["task_distinction"]
            full_distinguished_count += int(
                bool(task_distinction["full_distinguished"])
            )
            sham_preserved_count += int(bool(task_distinction["sham_preserved"]))
            restricted_collapsed_count += int(
                bool(task_distinction["restricted_collapsed"])
            )
        except (KeyError, TypeError, ValueError):
            row_contract_valid = False

    row_count = len(rows)
    checks = {
        "row_count_exact": row_count == EXPECTED_ROW_COUNT,
        "configuration_pair_grid_exact": observed_grid == expected_grid,
        "seed_and_frame_contract_valid": row_contract_valid,
        "construction_valid_all_rows": construction_valid_count == row_count,
        "identical_missing_masks_all_rows": identical_mask_count == row_count,
    }
    return {
        "adapter_contract_passed": all(checks.values()),
        "checks": checks,
        "row_count": row_count,
        "construction_valid_count": construction_valid_count,
        "identical_missing_mask_count": identical_mask_count,
        "diagnostic_counts_not_scientific_endpoints": {
            "full_distinguished": full_distinguished_count,
            "sham_preserved": sham_preserved_count,
            "restricted_collapsed": restricted_collapsed_count,
        },
        "scientific_effect_computed": False,
    }


def execute_nonheldout_adapter_rehearsal(
    *,
    repo_root: Path,
    output_dir: Path,
    ps3_package_dir: Path,
    ps1_package_dir: Path,
) -> Path:
    """Run the seed-303 rehearsal once and write raw evidence outside Git."""

    repo_root = repo_root.resolve()
    output_dir = output_dir.resolve()
    if output_dir == repo_root or output_dir.is_relative_to(repo_root):
        raise ValueError("raw adapter rehearsal output must remain outside Git")
    if output_dir.exists():
        raise FileExistsError("adapter rehearsal output directory already exists")
    if not output_dir.parent.is_dir():
        raise FileNotFoundError("adapter rehearsal output parent does not exist")

    ps3_path = ps3_package_dir.resolve() / "preregistration.json"
    ps1_path = ps1_package_dir.resolve() / "preregistration.json"
    measurement_path = (
        repo_root / "experiments/src/ps_suite/ps1_constructed_collapse.py"
    )
    adapter_path = (
        repo_root / "experiments/src/ps_suite/ps3_constructed_guidance_adapter.py"
    )
    script_path = (
        repo_root / "experiments/scripts/run_ps3_guidance_adapter_rehearsal.py"
    )
    source_hashes = {
        "ps3_preregistration_sha256": sha256_file(ps3_path),
        "ps1_preregistration_sha256": sha256_file(ps1_path),
        "measurement_source_sha256": sha256_file(measurement_path),
    }
    expected_hashes = {
        "ps3_preregistration_sha256": EXPECTED_PS3_PREREGISTRATION_SHA256,
        "ps1_preregistration_sha256": EXPECTED_PS1_PREREGISTRATION_SHA256,
        "measurement_source_sha256": EXPECTED_MEASUREMENT_SOURCE_SHA256,
    }
    if source_hashes != expected_hashes:
        raise RuntimeError("adapter rehearsal source binding mismatch")

    ps3_preregistration = json.loads(ps3_path.read_text(encoding="utf-8"))
    ps1_preregistration = json.loads(ps1_path.read_text(encoding="utf-8"))
    if int(ps1_preregistration["dataset"]["base_seed"]) != REHEARSAL_BASE_SEED:
        raise RuntimeError("PS-1 source no longer identifies seed 303 as calibration")

    rows = run_nonheldout_rehearsal_rows(
        ps3_preregistration,
        ps1_preregistration,
    )
    summary = summarize_rehearsal_rows(rows)
    completed_at = _utc_now()
    output_dir.mkdir()
    rows_path = output_dir / "rehearsal-rows.json"
    _write_json(rows_path, rows)
    report = {
        "artifact": "ps3-constructed-guidance-adapter-rehearsal-v0.1",
        "adapter_version": ADAPTER_VERSION,
        "completed_at": completed_at,
        "status": (
            "PASSED_NON_HELDOUT_ADAPTER_REHEARSAL"
            if summary["adapter_contract_passed"]
            else "FAILED_NON_HELDOUT_ADAPTER_REHEARSAL"
        ),
        "rehearsal": {
            "base_seed": REHEARSAL_BASE_SEED,
            "seed_role": "previously used PS-1 calibration seed",
            **summary,
        },
        "source_bindings": source_hashes,
        "implementation_bindings": {
            "adapter_source_sha256": sha256_file(adapter_path),
            "rehearsal_script_sha256": sha256_file(script_path),
        },
        "adapter_gate_mapping": dict(MEASUREMENT_GATE_VALUES),
        "raw_rows_sha256": sha256_file(rows_path),
        "heldout_access_in_this_rehearsal": {
            "seed_505": False,
            "seed_606": False,
            "new_heldout_seed_selected": False,
            "new_heldout_contract_locked": False,
        },
        "scientific_result_emitted": False,
        "fault_disposition": {
            "PS3-FINDING-MEASUREMENT-05": ("CONFIRMED_WITHIN_SAME_SYNTHETIC_GENERATOR"),
            "PS3-FINDING-DESIGN-03": "OPEN_BLOCKING",
            "PS3-FINDING-ADAPTER-06": "REPAIRED_NON_HELDOUT_REHEARSAL_ONLY",
        },
        "claim_boundary": (
            "This proves only that the additive v4.4.6 gate adapter can drive "
            "the real frozen PS-1 row-construction path on the previously used "
            "seed 303. It computes no PS-3 effect, does not repair the consumed "
            "seed-505 attempt, and grants no constructed candidate, natural-frame, "
            "telemetry-superiority, external, operational, or intervention warrant."
        ),
    }
    report_path = output_dir / "rehearsal-report.json"
    _write_json(report_path, report)
    if not summary["adapter_contract_passed"]:
        raise RuntimeError("non-held-out adapter rehearsal failed")
    return output_dir

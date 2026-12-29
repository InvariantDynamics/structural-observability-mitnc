#!/usr/bin/env python3
"""Run and report the structural-observability v4.4.1 suite."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "experiments" / "src"
sys.path.insert(0, str(SRC))

from ps_suite.runner import (  # noqa: E402
    RUNNER_VERSION,
    enrich_results,
    run_grid,
    summarize,
)
from ps_suite.scenarios import (  # noqa: E402
    quick_structural_observability_configs,
    structural_observability_pilot_configs,
)


DEFAULT_JSON = ROOT / "experiments" / "artifacts" / "structural_observability_suite.json"
DEFAULT_MD = ROOT / "experiments" / "artifacts" / "structural_observability_suite.md"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run a structural-observability validation suite."
    )
    parser.add_argument("--json-report", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--md-report", type=Path, default=DEFAULT_MD)
    parser.add_argument("--n-trials", type=int, default=2)
    parser.add_argument("--base-seed", type=int, default=0)
    parser.add_argument("--max-configs", type=int, default=8)
    parser.add_argument(
        "--full",
        action="store_true",
        help="Use the broader pilot grid instead of the quick grid.",
    )
    return parser.parse_args()


def _resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def _display_path(path: Path) -> str:
    """Render in-repo paths relatively and external paths absolutely."""

    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def _records(dataframe) -> list[dict[str, Any]]:
    return json.loads(dataframe.to_json(orient="records"))


def _select_configs(configs: list[Any], max_configs: int) -> list[Any]:
    """Select a deterministic spread across the grid instead of truncating."""

    limit = int(max_configs)
    if limit <= 0 or limit >= len(configs):
        return configs
    if limit == 1:
        return [configs[0]]
    last = len(configs) - 1
    indices = sorted(
        {round(index * last / (limit - 1)) for index in range(limit)}
    )
    return [configs[index] for index in indices]


def _overall(enriched) -> dict[str, Any]:
    output: dict[str, Any] = {
        "n_trials": int(len(enriched)),
        "mean_rank": float(enriched["true_rank"].mean()),
        "top5": float(enriched["hit_top5"].mean()),
        "basin_recall": float(enriched["true_in_basin"].mean()),
        "mean_mrr": float(enriched["mrr_bd_true_rank"].mean()),
        "mean_telemetry_mrr": float(
            enriched["mrr_tele_only_true_rank"].mean()
        ),
        "mean_lift_vs_random": float(
            enriched["mrr_lift_vs_random"].mean()
        ),
        "mean_lift_vs_degree": float(
            enriched["mrr_lift_vs_degree"].mean()
        ),
    }
    for column in (
        "mrr_lift_vs_shuffled_anomaly",
        "mrr_lift_vs_shuffled_telemetry",
        "mrr_lift_vs_time_shuffled",
        "mrr_lift_vs_best_single_channel",
        "mrr_structural_to_telemetry_ratio",
        "mrr_recovery_denominator",
        "mrr_recovery_denominator_valid",
        "mrr_delta_abs",
        "mrr_null_adjusted_observability_recovery",
        "mrr_inverse_observability_gap",
        "passes_control_lift_gate",
        "passes_structural_observability_gate",
        "observable_fraction_incident",
    ):
        if column in enriched.columns:
            output[column] = float(enriched[column].mean())
    return output


def _stratified_overall(enriched) -> list[dict[str, Any]]:
    group_columns = [
        column
        for column in ("incident_mode", "missing_rate")
        if column in enriched.columns
    ]
    if not group_columns:
        return []
    rows: list[dict[str, Any]] = []
    for keys, group in enriched.groupby(group_columns, dropna=False):
        if not isinstance(keys, tuple):
            keys = (keys,)
        row = {
            column: value
            for column, value in zip(group_columns, keys)
        }
        row.update(_overall(group))
        rows.append(row)
    return rows


def _best_rows(summary, n: int = 8):
    sort_columns = [
        column
        for column in (
            "structural_observability_gate_rate",
            "mean_lift_rand",
            "basin_recall",
            "top5",
        )
        if column in summary.columns
    ]
    ordered = (
        summary.sort_values(sort_columns, ascending=False)
        if sort_columns
        else summary
    )
    return ordered.head(n)


def write_markdown(path: Path, report: dict[str, Any]) -> None:
    lines: list[str] = [
        f"# Structural Observability Suite ({report['suite_version']})",
        "",
        "## Scientific Contract",
        "",
    ]
    for item in report["scientific_contract"]:
        lines.append(f"- {item}")
    lines.extend(["", "## Overall Outcomes", ""])
    for key, value in report["overall"].items():
        lines.append(f"- `{key}`: `{value}`")
    lines.append("")
    if report.get("stratified_overall"):
        lines.extend(["## Stratified Outcomes", ""])
        for row in report["stratified_overall"]:
            label = " / ".join(
                f"{key}={row[key]}"
                for key in ("incident_mode", "missing_rate")
                if key in row
            )
            lines.append(f"- {label}")
            for key in (
                "n_trials",
                "mean_rank",
                "top5",
                "basin_recall",
                "mean_mrr",
                "mean_telemetry_mrr",
                "mrr_structural_to_telemetry_ratio",
                "mrr_recovery_denominator",
                "mrr_recovery_denominator_valid",
                "mrr_delta_abs",
                "mrr_null_adjusted_observability_recovery",
                "mrr_inverse_observability_gap",
                "passes_structural_observability_gate",
            ):
                if key in row:
                    lines.append(f"  - `{key}`: `{row[key]}`")
        lines.append("")
    lines.extend(["## Best Configuration Slices", ""])
    for row in report["best_summary_rows"]:
        label = (
            f"{row.get('incident_mode')} / {row.get('embedding')} / "
            f"alpha={row.get('alpha')} / "
            f"topo_mode={row.get('topology_mode')} / "
            f"missing={row.get('missing_rate')}"
        )
        lines.append(f"- {label}")
        for key in (
            "n",
            "basin_recall",
            "top5",
            "mean_rank",
            "topology_mode",
            "symmetrize",
            "mean_mrr_bd",
            "mean_mrr_tele",
            "mean_mrr_topo",
            "mean_lift_rand",
            "mean_lift_deg",
            "mean_lift_shuf_anom",
            "mean_lift_shuf_tele",
            "mean_lift_time_shuf",
            "mean_lift_best_single",
            "mean_structural_to_telemetry_ratio",
            "mean_delta_abs",
            "recovery_denominator_valid_rate",
            "mean_null_adjusted_observability_recovery",
            "mean_inverse_observability_gap",
            "structural_observability_gate_rate",
        ):
            if key in row:
                lines.append(f"  - `{key}`: `{row[key]}`")
    lines.extend(["", "## Interpretation Boundary", ""])
    for item in report["interpretation_boundary"]:
        lines.append(f"- {item}")
    lines.append("")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    args = parse_args()
    json_report = _resolve(args.json_report)
    markdown_report = _resolve(args.md_report)
    json_report.parent.mkdir(parents=True, exist_ok=True)
    markdown_report.parent.mkdir(parents=True, exist_ok=True)

    configs = (
        structural_observability_pilot_configs()
        if args.full
        else quick_structural_observability_configs()
    )
    configs = _select_configs(configs, int(args.max_configs))
    raw = run_grid(
        configs,
        n_trials=int(args.n_trials),
        base_seed=int(args.base_seed),
    )
    enriched = enrich_results(raw)
    summary = summarize(raw)
    best = _best_rows(summary)

    report = {
        "suite": "structural_observability_pilot",
        "suite_version": RUNNER_VERSION,
        "config_count": int(len(configs)),
        "n_trials_per_config": int(args.n_trials),
        "base_seed": int(args.base_seed),
        "scientific_contract": [
            "Hypothesis: a projected structural shadow is detectable under partial observability as non-null navigational root-localization signal in synthetic microservice regimes.",
            "Dataset: synthetic directed service graphs with simulated incident telemetry, lag, attenuation, missingness, and confounders.",
            "Representation: graph topology affinity, telemetry affinity, and an alpha-weighted observability graph S(alpha).",
            "Topology encoding: compare undirected graph proximity against reverse-causal proximity, where descendant anomaly can flow back toward candidate roots.",
            "Baselines: random rank, weighted out-degree rank, topology-only operator, and telemetry-only reference operator.",
            "Negative controls: shuffled anomaly scores, shuffled telemetry affinity, and time-permuted telemetry.",
            "Metrics: root rank, top-k hit rate, basin recall, MRR lift against controls, telemetry-calibrated observability recovery, inverse-observability gap, observable coverage, and structural-observability gate rate.",
            "Record contract: raw trial rows are preserved, and each trial row also exports FrameRecord, MOFRecord, RankingRecord, CalibrationRecord, and ShadowRecord objects.",
            "Chart contract: PCA comparison uses local log-distance strain invariant to translation and orthogonal basis choice; rank-deficient or boundary-degenerate comparisons abstain.",
            "Spectral chart contract: Laplacian and diffusion chart ranks are undefined because the current runner supplies one shared incident affinity rather than distinct baseline and incident operators.",
            "Claim rung: geometry functional only within this synthetic suite if it beats controls; not geometry replicated or real-incident validated.",
        ],
        "overall": _overall(enriched),
        "stratified_overall": _stratified_overall(enriched),
        "best_summary_rows": _records(best),
        "summary": _records(summary),
        "rows": _records(enriched),
        "interpretation_boundary": [
            "Positive lift against null and shuffled controls supports projected-shadow detectability, not exact diagnosis.",
            "Telemetry-only is treated as a surface-observability reference. Failure to beat it is not falsification of structural observability; it measures the remaining gap to complete surface methods.",
            "The null-adjusted observability recovery score sets random rank to 0.000 and telemetry-only to 1.000 when telemetry beats random.",
            "When telemetry-only does not beat random, normalized recovery is left undefined and absolute lift Delta_abs is reported instead.",
            "Recovery above 1.000 or negative inverse-observability gap means the structural operator exceeded the telemetry reference for that slice; it is still claim-bearing only when control gates are visible and passed.",
            "Synthetic microservice telemetry is not external validation on real incidents.",
            "The structural-observability gate is a claim filter: failed conditions must remain visible rather than being averaged away.",
            "Raw chart coordinates are diagnostic and non-claim-bearing; only invariant chart comparison fields may be used when chart_evaluation_status is evaluated.",
            "Undefined spectral chart ranks are an explicit abstention, not a zero-signal result or a failed root-localization result.",
        ],
    }

    json_report.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    write_markdown(markdown_report, report)
    print(_display_path(json_report))
    print(_display_path(markdown_report))


if __name__ == "__main__":
    main()

"""Empirical-gate audit for the PS-3 Perceptual Shadow candidate claim.

The gate separates three questions that must not be collapsed:

1. Did the archived v4.4 primary metrics reproduce?
2. Do the proposed negative-control contracts behave as intended on bounded
   deterministic fixtures?
3. Did the v4.4 experiment itself apply those controls to a matched
   full/restricted/sham frame comparison?

Passing the first two questions does not manufacture a positive answer to the
third.  The module therefore fails closed on scientific warrant.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from enum import Enum
import hashlib
import json
import math
from pathlib import Path
import random
from statistics import fmean
from typing import Any, Iterable, Mapping, Sequence

from ps_suite.projection_shadow import linearized_output_change


PRIMARY_TOP_LEVEL_FIELDS = (
    "suite",
    "base_seed",
    "config_count",
    "n_trials_per_config",
    "scientific_contract",
    "overall",
    "stratified_overall",
    "best_summary_rows",
    "summary",
    "interpretation_boundary",
)

# The chart operator is retained as an auxiliary diagnostic in v4.4.  Its
# coordinates and ranks do not enter the reported overall outcomes or the
# structural-observability gate.  Every other exported row field is treated as
# primary for the reproduction comparison.
AUXILIARY_ROW_PATHS = (
    ("chart_true_rank",),
    ("mrr_chart_true_rank",),
    ("mof_record", "chart_coordinates"),
    ("mof_record", "diagnostic_fields", "chart_divergence"),
)


class ReproductionStatus(str, Enum):
    """Typed outcomes for comparing an archived and fresh suite report."""

    EXACT = "exact"
    PRIMARY_MATCH_AUXILIARY_DIVERGENCE = (
        "primary_match_auxiliary_divergence"
    )
    PRIMARY_MISMATCH = "primary_mismatch"


class PS3GateStatus(str, Enum):
    """Scientific disposition, distinct from implementation-test status."""

    NOT_ESTABLISHED = "ps3_empirical_warrant_not_established"
    CANDIDATE_ONLY = "ps3_candidate_only"


@dataclass(frozen=True)
class AccessManifest:
    """Evidence-access contract for a matched comparison arm."""

    task_id: str
    evidence_ids: tuple[str, ...]
    preprocessing_steps: tuple[str, ...]
    seeds: tuple[int, ...]

    @property
    def fingerprint(self) -> str:
        payload = json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class EqualAccessAssessment:
    left_fingerprint: str
    right_fingerprint: str
    passes: bool
    reason: str


@dataclass(frozen=True)
class MatchedAttributionAssessment:
    n_pairs: int
    minimum_effect: float
    mean_restricted_minus_sham: float
    bootstrap_ci_low: float
    bootstrap_ci_high: float
    confidence: float
    supported: bool
    reason: str


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def assess_equal_access(
    left: AccessManifest,
    right: AccessManifest,
) -> EqualAccessAssessment:
    """Require identical task, evidence, preprocessing, and seed access."""

    passes = left.fingerprint == right.fingerprint
    return EqualAccessAssessment(
        left_fingerprint=left.fingerprint,
        right_fingerprint=right.fingerprint,
        passes=passes,
        reason=(
            "Access manifests match exactly."
            if passes
            else "Access manifests differ; method attribution is confounded."
        ),
    )


def assess_matched_attribution(
    *,
    baseline_losses: Sequence[float],
    sham_losses: Sequence[float],
    restricted_losses: Sequence[float],
    minimum_effect: float,
    confidence: float = 0.95,
    bootstrap_samples: int = 5000,
    bootstrap_seed: int = 0,
) -> MatchedAttributionAssessment:
    """Estimate a paired restricted-versus-sham effect with uncertainty.

    All arms must use the same ordered cases.  Baseline losses are accepted to
    make the pairing explicit; the difference-in-differences algebra reduces
    to ``restricted - sham`` for each case.  Support is granted only when the
    lower bootstrap confidence bound exceeds the preregistered minimum effect.
    """

    baseline = _finite_vector("baseline_losses", baseline_losses)
    sham = _finite_vector("sham_losses", sham_losses)
    restricted = _finite_vector("restricted_losses", restricted_losses)
    if not (len(baseline) == len(sham) == len(restricted)):
        raise ValueError("matched attribution arms must have equal lengths")
    if len(baseline) < 4:
        raise ValueError("matched attribution requires at least four pairs")
    if not math.isfinite(minimum_effect) or minimum_effect < 0:
        raise ValueError("minimum_effect must be finite and nonnegative")
    if not (0.5 < confidence < 1.0):
        raise ValueError("confidence must be between 0.5 and 1.0")
    if bootstrap_samples < 100:
        raise ValueError("bootstrap_samples must be at least 100")

    paired_effects = tuple(
        (restricted_value - baseline_value)
        - (sham_value - baseline_value)
        for baseline_value, sham_value, restricted_value in zip(
            baseline,
            sham,
            restricted,
        )
    )
    rng = random.Random(int(bootstrap_seed))
    n_pairs = len(paired_effects)
    bootstrap_means = sorted(
        fmean(paired_effects[rng.randrange(n_pairs)] for _ in range(n_pairs))
        for _ in range(int(bootstrap_samples))
    )
    alpha = 1.0 - confidence
    low_index = max(0, int(math.floor((alpha / 2.0) * (bootstrap_samples - 1))))
    high_index = min(
        bootstrap_samples - 1,
        int(math.ceil((1.0 - alpha / 2.0) * (bootstrap_samples - 1))),
    )
    low = float(bootstrap_means[low_index])
    high = float(bootstrap_means[high_index])
    mean_effect = float(fmean(paired_effects))
    supported = bool(low > minimum_effect)
    return MatchedAttributionAssessment(
        n_pairs=n_pairs,
        minimum_effect=float(minimum_effect),
        mean_restricted_minus_sham=mean_effect,
        bootstrap_ci_low=low,
        bootstrap_ci_high=high,
        confidence=float(confidence),
        supported=supported,
        reason=(
            "The lower paired bootstrap bound exceeds the preregistered "
            "minimum effect."
            if supported
            else "Matched attribution is contested by the effect threshold or uncertainty."
        ),
    )


def run_control_fixtures() -> dict[str, Any]:
    """Execute four deterministic contract fixtures.

    These fixtures validate the gate logic only.  They are not observations
    from the v4.4 microservice suite and cannot supply PS-3 empirical warrant.
    """

    full_states = ((2.0, 9.0), (2.0, -9.0))
    projected_states = tuple((state[0],) for state in full_states)
    task_outputs = tuple(state[0] >= 0.0 for state in full_states)
    task_preserving = {
        "passes": bool(
            full_states[0] != full_states[1]
            and projected_states[0] == projected_states[1]
            and task_outputs[0] == task_outputs[1]
        ),
        "representation_distinction_removed": True,
        "task_output_preserved": task_outputs[0] == task_outputs[1],
        "reason": (
            "A nuisance distinction is removed while declared task output is preserved; "
            "information loss alone is not a shadow."
        ),
    }

    manifest = AccessManifest(
        task_id="ps3-control-fixture",
        evidence_ids=("case-01", "case-02", "case-03", "case-04"),
        preprocessing_steps=("finite-check", "declared-projection"),
        seeds=(202, 219, 236, 253),
    )
    equal_access = asdict(assess_equal_access(manifest, manifest))

    perturbation = (0.0, 3.0)
    output_change = linearized_output_change(((1.0, 0.0),), perturbation)
    null_direction = {
        "passes": bool(
            math.sqrt(sum(value * value for value in perturbation)) > 0.0
            and all(abs(value) <= 1e-12 for value in output_change)
        ),
        "perturbation": list(perturbation),
        "linearized_output_change": list(output_change),
        "reason": (
            "A nonzero representation perturbation lies in the declared output null space."
        ),
    }

    matched = assess_matched_attribution(
        baseline_losses=(0.10, 0.12, 0.09, 0.11, 0.10, 0.13, 0.08, 0.12),
        sham_losses=(0.11, 0.13, 0.10, 0.10, 0.12, 0.14, 0.09, 0.13),
        restricted_losses=(0.43, 0.46, 0.39, 0.44, 0.42, 0.47, 0.38, 0.45),
        minimum_effect=0.20,
        bootstrap_seed=202,
    )
    matched_attribution = asdict(matched)
    matched_attribution["passes"] = matched_attribution.pop("supported")

    fixtures = {
        "task_preserving_abstraction": task_preserving,
        "equal_access": equal_access,
        "null_direction": null_direction,
        "matched_attribution": matched_attribution,
    }
    return {
        "scope": "deterministic_control_contract_fixtures_only",
        "all_pass": all(bool(item["passes"]) for item in fixtures.values()),
        "fixtures": fixtures,
        "claim_boundary": (
            "Passing fixtures verifies control implementation behavior only; it does not "
            "show that the archived v4.4 suite applied these controls."
        ),
    }


def compare_suite_reports(saved_path: Path, reproduced_path: Path) -> dict[str, Any]:
    """Compare archived and fresh v4.4 reports without hiding diagnostics."""

    saved = json.loads(saved_path.read_text(encoding="utf-8"))
    reproduced = json.loads(reproduced_path.read_text(encoding="utf-8"))
    saved_rows = saved.get("rows", [])
    reproduced_rows = reproduced.get("rows", [])

    differences = list(_leaf_differences(saved, reproduced))
    primary_mismatches = [
        _format_path(path)
        for path in differences
        if not _is_auxiliary_difference(path)
    ]
    auxiliary_groups: dict[str, int] = {}
    for path in differences:
        group = _auxiliary_group(path)
        auxiliary_groups[group] = auxiliary_groups.get(group, 0) + 1

    byte_equal = saved_path.read_bytes() == reproduced_path.read_bytes()
    if byte_equal:
        status = ReproductionStatus.EXACT
    elif not primary_mismatches:
        status = ReproductionStatus.PRIMARY_MATCH_AUXILIARY_DIVERGENCE
    else:
        status = ReproductionStatus.PRIMARY_MISMATCH

    return {
        "status": status.value,
        "saved_sha256": sha256_file(saved_path),
        "reproduced_sha256": sha256_file(reproduced_path),
        "byte_equal": byte_equal,
        "json_equal": saved == reproduced,
        "saved_row_count": len(saved_rows),
        "reproduced_row_count": len(reproduced_rows),
        "primary_fields_match": not primary_mismatches,
        "primary_mismatches": primary_mismatches,
        "total_leaf_differences": len(differences),
        "difference_groups": dict(sorted(auxiliary_groups.items())),
        "primary_outcomes": reproduced.get("overall", {}),
        "interpretation": (
            "All primary exported row fields, aggregate outcomes, stratified outcomes, "
            "summary rows, control lifts, and structural-observability gates match. "
            "Differences are confined to auxiliary chart diagnostics."
            if status is ReproductionStatus.PRIMARY_MATCH_AUXILIARY_DIVERGENCE
            else (
                "The reports are byte-identical."
                if status is ReproductionStatus.EXACT
                else "At least one primary outcome differs; replication is not established."
            )
        ),
    }


def audit_legacy_ps3_controls(report: Mapping[str, Any]) -> dict[str, Any]:
    """Check whether v4.4 rows contain evidence required for a PS-3 gate."""

    rows = report.get("rows", [])
    projection_methods = sorted(
        {
            str(
                row.get("frame_record", {})
                .get("projection_spec", {})
                .get("method", "missing")
            )
            for row in rows
        }
    )
    shadow_records = [row.get("shadow_record", {}) for row in rows]
    blind_statuses = sorted(
        {
            str(record.get("blind_set_summary", {}).get("status", "missing"))
            for record in shadow_records
        }
    )
    guidance_values = [record.get("guidance_inconsistency") for record in shadow_records]
    affinity_values = [record.get("affinity_distortion") for record in shadow_records]
    calibration_records = [row.get("calibration_record", {}) for row in rows]

    checks = {
        "explicit_restricted_frame_projection": any(
            method not in {"identity", "missing"} for method in projection_methods
        ),
        "task_relevant_collapse_measured": any(
            status not in {"not_evaluated_in_root_localization_suite", "missing"}
            for status in blind_statuses
        ),
        "post_correspondence_affinity_distortion_measured": bool(affinity_values)
        and all(value is not None for value in affinity_values),
        "guidance_divergence_measured": bool(guidance_values)
        and all(value is not None for value in guidance_values),
        "equal_access_manifest_recorded": all(
            isinstance(row.get("frame_record", {}).get("access_manifest"), Mapping)
            for row in rows
        )
        if rows
        else False,
        "equal_access_control_passed": _all_controls_passed(
            calibration_records,
            "equal_access",
        ),
        "task_preserving_abstraction_control_passed": _all_controls_passed(
            calibration_records,
            "task_preserving_abstraction",
        ),
        "null_direction_control_passed": _all_controls_passed(
            calibration_records,
            "null_direction",
        ),
        "matched_attribution_control_passed": _all_matched_controls_passed(
            calibration_records,
        ),
    }
    return {
        "row_count": len(rows),
        "projection_methods": projection_methods,
        "blind_set_statuses": blind_statuses,
        "checks": checks,
        "all_ps3_requirements_present": all(checks.values()),
        "interpretation": (
            "The legacy suite measures bounded root-localization signal and control lift, "
            "but does not execute a matched full/restricted/sham frame experiment."
        ),
    }


def build_gate_report(saved_path: Path, reproduced_path: Path) -> dict[str, Any]:
    reproduced = json.loads(reproduced_path.read_text(encoding="utf-8"))
    reproduction = compare_suite_reports(saved_path, reproduced_path)
    fixtures = run_control_fixtures()
    legacy_audit = audit_legacy_ps3_controls(reproduced)

    ps3_ready = bool(
        reproduction["primary_fields_match"]
        and fixtures["all_pass"]
        and legacy_audit["all_ps3_requirements_present"]
    )
    gate_status = (
        PS3GateStatus.CANDIDATE_ONLY
        if ps3_ready
        else PS3GateStatus.NOT_ESTABLISHED
    )
    return {
        "artifact": "ps3-empirical-gate-v0.1",
        "gate_status": gate_status.value,
        "reproduction": reproduction,
        "control_contract_fixtures": fixtures,
        "legacy_ps3_control_audit": legacy_audit,
        "bounded_warrant": (
            "INTERNAL_V4_4_PRIMARY_METRICS_REEXECUTED"
            if reproduction["primary_fields_match"]
            else "NO_REPRODUCTION_WARRANT"
        ),
        "withheld_warrants": [
            "NO_PS3_CAUSAL_ATTRIBUTION_WARRANT",
            "NO_EXTERNAL_REPLICATION_WARRANT",
            "NO_DOMAIN_GENERALIZATION_WARRANT",
        ],
        "claim_boundary": (
            "Exact recovery of primary v4.4 metrics supports a bounded internal "
            "root-localization result. Synthetic control fixtures validate the new gate "
            "logic. Neither establishes that representation collapse caused downstream "
            "guidance divergence in the v4.4 data."
        ),
    }


def write_markdown(path: Path, report: Mapping[str, Any]) -> None:
    reproduction = report["reproduction"]
    outcomes = reproduction.get("primary_outcomes", {})
    controls = report["control_contract_fixtures"]
    audit = report["legacy_ps3_control_audit"]
    lines = [
        "# PS-3 Empirical Gate v0.1",
        "",
        "## Outcome",
        "",
        f"- Gate status: `{report['gate_status']}`",
        f"- Bounded warrant: `{report['bounded_warrant']}`",
        "- The archived v4.4 primary result was re-executed, but PS-3 causal attribution remains unestablished.",
        "",
        "## Reproduction",
        "",
        f"- Status: `{reproduction['status']}`",
        f"- Primary fields match: `{reproduction['primary_fields_match']}`",
        f"- Byte-identical: `{reproduction['byte_equal']}`",
        f"- Rows: `{reproduction['saved_row_count']}` archived / `{reproduction['reproduced_row_count']}` fresh",
        f"- Total leaf differences: `{reproduction['total_leaf_differences']}`",
        f"- Difference groups: `{json.dumps(reproduction['difference_groups'], sort_keys=True)}`",
        f"- Archived SHA-256: `{reproduction['saved_sha256']}`",
        f"- Fresh SHA-256: `{reproduction['reproduced_sha256']}`",
        "",
        "Primary aggregate outcomes reproduced:",
        "",
    ]
    for key in (
        "n_trials",
        "mean_rank",
        "top5",
        "basin_recall",
        "mean_mrr",
        "mean_telemetry_mrr",
        "mean_lift_vs_random",
        "passes_structural_observability_gate",
    ):
        if key in outcomes:
            lines.append(f"- `{key}`: `{outcomes[key]}`")

    lines.extend(
        [
            "",
            "The non-identical fields are auxiliary PCA/chart diagnostics. They do not enter the reported overall outcomes or structural-observability gate, but their instability remains a reproducibility fault and is not discarded.",
            "",
            "## Added Control Contracts",
            "",
            f"- All deterministic fixtures pass: `{controls['all_pass']}`",
        ]
    )
    for name, item in controls["fixtures"].items():
        lines.append(f"- `{name}`: pass=`{item['passes']}` — {item['reason']}")

    lines.extend(
        [
            "",
            "These are implementation fixtures, not v4.4 observations.",
            "",
            "## Legacy PS-3 Control Audit",
            "",
            f"- All PS-3 requirements present: `{audit['all_ps3_requirements_present']}`",
            f"- Projection methods: `{', '.join(audit['projection_methods'])}`",
            f"- Blind-set statuses: `{', '.join(audit['blind_set_statuses'])}`",
        ]
    )
    for name, value in audit["checks"].items():
        lines.append(f"- `{name}`: `{value}`")

    lines.extend(
        [
            "",
            "## Disposition",
            "",
            "The prior `INTERNAL_RESULT_NOT_REEXECUTED` label can be narrowed: the v4.4 primary metrics are now freshly re-executed from the archived source with the recorded scientific-package versions. The source implementation was found only in a dirty historical worktree, not in the current branch, and the CLI raised after writing reports when asked to print an output path outside that worktree. Those provenance defects remain open.",
            "",
            "PS-3 remains below its empirical promotion gate because the legacy experiment uses an identity projection and leaves task-collapse, post-correspondence distortion, guidance inconsistency, equal-access evidence, null-direction application, and matched attribution unevaluated. The next experiment must pair full, restricted, and sham frames on the same cases and seeds, preregister the minimum effect, and propagate uncertainty.",
            "",
            "## Claim Boundary",
            "",
            str(report["claim_boundary"]),
            "",
        ]
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def _finite_vector(name: str, values: Sequence[float]) -> tuple[float, ...]:
    vector = tuple(float(value) for value in values)
    if not vector or any(not math.isfinite(value) for value in vector):
        raise ValueError(f"{name} must be a non-empty finite vector")
    return vector


def _all_controls_passed(
    calibration_records: Sequence[Mapping[str, Any]],
    key: str,
) -> bool:
    if not calibration_records:
        return False
    for record in calibration_records:
        control = record.get(key)
        if not isinstance(control, Mapping) or control.get("passes") is not True:
            return False
    return True


def _all_matched_controls_passed(
    calibration_records: Sequence[Mapping[str, Any]],
) -> bool:
    if not calibration_records:
        return False
    for record in calibration_records:
        control = record.get("matched_attribution")
        if not isinstance(control, Mapping):
            return False
        passes = control.get("passes") is True or control.get("supported") is True
        try:
            n_pairs = int(control["n_pairs"])
            lower = float(control["bootstrap_ci_low"])
            minimum = float(control["minimum_effect"])
        except (KeyError, TypeError, ValueError):
            return False
        if not (passes and n_pairs >= 4 and lower > minimum):
            return False
    return True


def _leaf_differences(
    left: Any,
    right: Any,
    path: tuple[str | int, ...] = (),
) -> Iterable[tuple[str | int, ...]]:
    if type(left) is not type(right):
        yield path
        return
    if isinstance(left, dict):
        for key in sorted(set(left) | set(right)):
            child_path = path + (key,)
            if key not in left or key not in right:
                yield child_path
            else:
                yield from _leaf_differences(left[key], right[key], child_path)
        return
    if isinstance(left, list):
        if len(left) != len(right):
            yield path + ("length",)
        for index, (left_item, right_item) in enumerate(zip(left, right)):
            yield from _leaf_differences(
                left_item,
                right_item,
                path + (index,),
            )
        return
    if isinstance(left, float) and math.isnan(left) and math.isnan(right):
        return
    if left != right:
        yield path


def _auxiliary_group(path: tuple[str | int, ...]) -> str:
    if len(path) >= 3 and path[0] == "rows" and isinstance(path[1], int):
        if path[2] == "mof_record" and len(path) >= 4:
            if path[3] == "diagnostic_fields" and len(path) >= 5:
                return ".".join(str(item) for item in path[2:5])
            return ".".join(str(item) for item in path[2:4])
        return str(path[2])
    return str(path[0]) if path else "root"


def _is_auxiliary_difference(path: tuple[str | int, ...]) -> bool:
    if len(path) < 3 or path[0] != "rows" or not isinstance(path[1], int):
        return False
    row_path = tuple(str(item) for item in path[2:])
    return any(
        row_path[: len(prefix)] == prefix for prefix in AUXILIARY_ROW_PATHS
    )


def _format_path(path: tuple[str | int, ...]) -> str:
    out = ""
    for item in path:
        if isinstance(item, int):
            out += f"[{item}]"
        elif out:
            out += f".{item}"
        else:
            out = str(item)
    return out


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Audit the PS-3 empirical gate.")
    parser.add_argument("--saved-report", type=Path, required=True)
    parser.add_argument("--reproduced-report", type=Path, required=True)
    parser.add_argument("--json-report", type=Path, required=True)
    parser.add_argument("--md-report", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    report = build_gate_report(args.saved_report, args.reproduced_report)
    args.json_report.parent.mkdir(parents=True, exist_ok=True)
    args.json_report.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    write_markdown(args.md_report, report)
    print(args.json_report)
    print(args.md_report)


if __name__ == "__main__":
    main()

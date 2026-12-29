"""One-time execution boundary for the locked PS-1 seed-404 confirmation."""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
from typing import Any, Callable, Mapping

from .ps1_heldout_confirmation import (
    CONTRACT_STATUS,
    sha256_file,
    validate_confirmation_package,
)

AUTHORIZATION_PHRASE = "I_AUTHORIZE_PS1_SEED_404_CONFIRMATION_ONCE"
EXPECTED_PREREGISTRATION_SHA256 = (
    "93312f8b7c28ae8efd18da686b6341034415e91b2d91c146d456d9ec8caa3e67"
)
EXPECTED_LOCK_SHA256 = (
    "e3ba00054c598f498c8286684c1454473acbf600d626716ae764f0027296049f"
)
EXPECTED_SOURCE_SHA256 = (
    "39b056417378aa8edc472ad7f11239d62c392bee76c8048742bff23273d7fc0a"
)
EXPECTED_BASE_SEED = 404
EXPECTED_PAIR_COUNT = 32
EXPECTED_FUTURE_UNREAD_SEED = 505

SuiteRunner = Callable[[Mapping[str, Any], str], dict[str, Any]]
SuiteLoader = Callable[[], SuiteRunner]


def _write_json(path: Path, value: Mapping[str, Any]) -> None:
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _load_frozen_suite() -> SuiteRunner:
    """Import the experiment only after authorization and pre-access checks."""

    from .ps1_constructed_collapse import run_calibration_suite

    return run_calibration_suite


def _validate_output_boundary(output_dir: Path, repo_root: Path) -> None:
    output_dir = output_dir.resolve()
    repo_root = repo_root.resolve()
    if output_dir == repo_root or output_dir.is_relative_to(repo_root):
        raise ValueError("raw held-out output must remain outside the Git repository")
    if output_dir.exists():
        raise FileExistsError("one-time held-out output directory already exists")
    if not output_dir.parent.is_dir():
        raise FileNotFoundError("held-out output parent directory does not exist")


def _validate_core_report(report: Mapping[str, Any]) -> list[str]:
    errors: list[str] = []
    if report.get("base_seed") != EXPECTED_BASE_SEED:
        errors.append("core_report_base_seed_mismatch")
    if report.get("pair_count") != EXPECTED_PAIR_COUNT:
        errors.append("core_report_pair_count_mismatch")
    future = report.get("future_heldout_seed", {})
    if (
        future.get("base_seed") != EXPECTED_FUTURE_UNREAD_SEED
        or future.get("accessed") is not False
    ):
        errors.append("core_report_future_unread_seed_mismatch")
    analysis = report.get("analysis", {})
    if not isinstance(analysis, Mapping):
        errors.append("core_report_analysis_missing")
    elif analysis.get("gate_status") not in {
        "ps1_measurement_contract_supported",
        "ps1_measurement_contract_failed",
        "abstain_design_contract_failed",
    }:
        errors.append("core_report_gate_status_invalid")
    rows = report.get("rows", [])
    if not isinstance(rows, list) or len(rows) != EXPECTED_PAIR_COUNT:
        errors.append("core_report_row_count_mismatch")
    return errors


def _confirmation_status(gate_status: str) -> tuple[str, str]:
    if gate_status == "ps1_measurement_contract_supported":
        return (
            "ps1_same_generator_confirmation_supported",
            "CONSTRUCTED_PS1_SAME_GENERATOR_CONFIRMATION_ONLY",
        )
    if gate_status == "ps1_measurement_contract_failed":
        return (
            "ps1_same_generator_confirmation_failed",
            "NO_HELDOUT_PS1_CONFIRMATION_WARRANT",
        )
    return (
        "abstain_design_contract_failed",
        "NO_HELDOUT_PS1_CONFIRMATION_WARRANT",
    )


def _render_markdown(report: Mapping[str, Any]) -> str:
    outcomes = report["descriptive_outcomes"]
    return "\n".join(
        [
            "# PS-1 Seed-404 Held-Out Confirmation",
            "",
            "## Outcome",
            "",
            f"- Status: `{report['confirmation_status']}`",
            f"- Bounded warrant: `{report['bounded_warrant']}`",
            f"- Held-out seed 404 accessed: `{report['access_audit']['heldout_seed_accessed']}`",
            f"- Execution count: `{report['access_audit']['execution_count']}`",
            f"- Pairs: `{outcomes['pair_count']}`",
            f"- Minimum full-frame distance: `{outcomes['minimum_full_observation_distance']}`",
            f"- Minimum sham-frame distance: `{outcomes['minimum_sham_observation_distance']}`",
            f"- Maximum restricted-frame difference: `{outcomes['maximum_restricted_absolute_difference']}`",
            f"- Full-frame decoder accuracy: `{outcomes['full_decoder_accuracy']}`",
            f"- Sham-frame decoder accuracy: `{outcomes['sham_decoder_accuracy']}`",
            f"- Restricted pair-collapse rate: `{outcomes['restricted_pair_collapse_rate']}`",
            f"- Identical missing-mask rate: `{outcomes['identical_missing_mask_rate']}`",
            "",
            "## Claim boundary",
            "",
            str(report["claim_boundary"]),
            "",
        ]
    )


def execute_confirmation_once(
    *,
    package_dir: Path,
    repo_root: Path,
    output_dir: Path,
    authorization: str,
    authorizing_instruction: str,
    suite_loader: SuiteLoader | None = None,
) -> Path:
    """Consume seed 404 once after authorization and a clean pre-access check."""

    if authorization != AUTHORIZATION_PHRASE:
        raise PermissionError("exact one-time seed-404 authorization phrase required")
    if not authorizing_instruction.strip():
        raise PermissionError("the user instruction opening this gate must be recorded")

    package_dir = package_dir.resolve()
    repo_root = repo_root.resolve()
    output_dir = output_dir.resolve()
    _validate_output_boundary(output_dir, repo_root)

    validation = validate_confirmation_package(package_dir, repo_root)
    if not validation["valid"] or validation["status"] != CONTRACT_STATUS:
        raise RuntimeError(
            "pre-access confirmation validation failed: "
            + ",".join(validation["errors"])
        )

    preregistration_path = package_dir / "preregistration.json"
    lock_path = package_dir / "preregistration.lock.json"
    preregistration_sha256 = sha256_file(preregistration_path)
    lock_sha256 = sha256_file(lock_path)
    if preregistration_sha256 != EXPECTED_PREREGISTRATION_SHA256:
        raise RuntimeError("unexpected held-out preregistration hash")
    if lock_sha256 != EXPECTED_LOCK_SHA256:
        raise RuntimeError("unexpected held-out lock hash")
    source_path = repo_root / "experiments/src/ps_suite/ps1_constructed_collapse.py"
    if sha256_file(source_path) != EXPECTED_SOURCE_SHA256:
        raise RuntimeError("frozen PS-1 execution source changed before access")

    preregistration = json.loads(preregistration_path.read_text(encoding="utf-8"))
    if preregistration["dataset"]["base_seed"] != EXPECTED_BASE_SEED:
        raise RuntimeError("held-out preregistration no longer selects seed 404")

    output_dir.mkdir()
    started_at = _utc_now()
    preaccess_record = {
        "artifact": "ps1-heldout-confirmation-preaccess-validation-v0.1",
        "recorded_at": started_at,
        "authorizing_instruction": authorizing_instruction,
        "authorization_phrase_verified": True,
        "contract_validation": validation,
        "preregistration_sha256": preregistration_sha256,
        "preregistration_lock_sha256": lock_sha256,
        "frozen_execution_source_sha256": EXPECTED_SOURCE_SHA256,
        "execution_count_before_access": 0,
        "heldout_seed_accessed_before_execution": False,
    }
    _write_json(output_dir / "preaccess-validation.json", preaccess_record)
    state_path = output_dir / "execution-state.json"
    state = {
        "artifact": "ps1-heldout-confirmation-execution-state-v0.1",
        "status": "AUTHORIZED_NOT_ACCESSED",
        "started_at": started_at,
        "completed_at": None,
        "base_seed": EXPECTED_BASE_SEED,
        "execution_count": 0,
        "execution_started": False,
        "heldout_seed_accessed": False,
        "result_complete": False,
        "rerun_authorized": False,
    }
    _write_json(state_path, state)

    loader = suite_loader or _load_frozen_suite
    runner = loader()
    state.update(
        {
            "status": "RUNNING_AFTER_ACCESS",
            "execution_count": 1,
            "execution_started": True,
            "heldout_seed_accessed": True,
        }
    )
    _write_json(state_path, state)
    try:
        core_report = runner(preregistration, preregistration_sha256)
    except Exception:
        state.update(
            {
                "status": "FAILED_AFTER_ACCESS_NO_RERUN",
                "completed_at": _utc_now(),
                "result_complete": False,
            }
        )
        _write_json(state_path, state)
        raise

    core_errors = _validate_core_report(core_report)
    core_path = output_dir / "frozen-suite-report.json"
    _write_json(core_path, core_report)
    if core_errors:
        state.update(
            {
                "status": "INVALID_RESULT_AFTER_ACCESS_NO_RERUN",
                "completed_at": _utc_now(),
                "result_complete": False,
                "validation_errors": core_errors,
            }
        )
        _write_json(state_path, state)
        raise RuntimeError("held-out core report invalid: " + ",".join(core_errors))

    analysis = core_report["analysis"]
    confirmation_status, bounded_warrant = _confirmation_status(
        str(analysis["gate_status"])
    )
    execution_module_path = (
        repo_root / "experiments/src/ps_suite/ps1_heldout_execution.py"
    )
    execution_script_path = (
        repo_root / "experiments/scripts/execute_ps1_heldout_once.py"
    )
    report = {
        "artifact": "ps1-heldout-confirmation-execution-v0.1",
        "completed_at": _utc_now(),
        "confirmation_status": confirmation_status,
        "bounded_warrant": bounded_warrant,
        "frozen_suite_gate_status": analysis["gate_status"],
        "descriptive_outcomes": analysis["descriptive_outcomes"],
        "design_gates": analysis["design_gates"],
        "outcome_gates": analysis["outcome_gates"],
        "access_audit": {
            "base_seed": EXPECTED_BASE_SEED,
            "heldout_seed_accessed": True,
            "execution_count": 1,
            "rerun_authorized": False,
            "next_unread_seed": EXPECTED_FUTURE_UNREAD_SEED,
            "next_unread_seed_accessed": False,
        },
        "bindings": {
            "preregistration_sha256": preregistration_sha256,
            "preregistration_lock_sha256": lock_sha256,
            "frozen_execution_source_sha256": EXPECTED_SOURCE_SHA256,
            "execution_module_sha256": sha256_file(execution_module_path),
            "execution_script_sha256": sha256_file(execution_script_path),
            "frozen_suite_report_sha256": sha256_file(core_path),
        },
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "numpy": importlib.metadata.version("numpy"),
            "networkx": importlib.metadata.version("networkx"),
            "dependency_lock": "experiments/requirements-v4.4-lock.txt",
        },
        "withheld_warrants": [
            "NO_PS2_REPRESENTATION_DISTORTION_WARRANT",
            "NO_PS3_ATTRIBUTION_WARRANT",
            "NO_STRUCTURAL_OBSERVABILITY_SUPERIORITY_WARRANT",
            "NO_EXTERNAL_REPLICATION_WARRANT",
            "NO_REAL_INCIDENT_VALIDATION_WARRANT",
            "NO_DOMAIN_GENERALIZATION_WARRANT",
            "NO_INTERVENTION_AUTHORITY",
        ],
        "fault_disposition": {
            "PS3-FINDING-MEASUREMENT-05": (
                "CONFIRMED_WITHIN_SAME_SYNTHETIC_GENERATOR"
                if confirmation_status == "ps1_same_generator_confirmation_supported"
                else "HELDOUT_CONFIRMATION_FAILED_OR_ABSTAINED"
            ),
            "PS3-FINDING-DESIGN-03": "OPEN_BLOCKING",
        },
        "claim_boundary": (
            "This one-time result can confirm only that the frozen constructed "
            "PS-1 measurement behaves consistently on another seed from the "
            "same synthetic generator. Complete telemetry remains a calibration "
            "reference. The result cannot establish PS-2 distortion, PS-3 "
            "attribution, Structural Observability superiority, natural-frame "
            "behavior, external or real-incident validity, domain generality, "
            "or intervention authority."
        ),
    }
    report_path = output_dir / "heldout-confirmation-report.json"
    markdown_path = output_dir / "heldout-confirmation-report.md"
    _write_json(report_path, report)
    markdown_path.write_text(_render_markdown(report), encoding="utf-8")
    state.update(
        {
            "status": "COMPLETED_CONSUMED_NO_RERUN",
            "completed_at": report["completed_at"],
            "result_complete": True,
            "confirmation_status": confirmation_status,
            "frozen_suite_report_sha256": sha256_file(core_path),
            "heldout_confirmation_report_sha256": sha256_file(report_path),
        }
    )
    _write_json(state_path, state)
    return output_dir

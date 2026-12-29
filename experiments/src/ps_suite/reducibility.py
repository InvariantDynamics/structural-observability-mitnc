"""Observer-relative computational reducibility contracts.

These records operationalize shortcut claims without treating a failed search
as evidence of absolute computational irreducibility.  The contract is
deliberately query-, frame-, horizon-, tolerance-, distribution-, and
cost-model-relative.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum
import math
from typing import Any, Mapping


class TrialStatus(str, Enum):
    """Claim status produced by a shortcut trial assessment."""

    INVALID_COMPARISON = "invalid_comparison"
    BASELINE_FAILURE = "baseline_failure"
    FIDELITY_FAILURE = "fidelity_failure"
    NO_OBSERVED_SHORTCUT = "no_observed_shortcut"
    CONTROL_FAILURE = "control_failure"
    CANDIDATE_REDUCIBILITY = "candidate_reducibility"
    SUPPORTED_REDUCIBILITY = "supported_reducibility"


@dataclass(frozen=True)
class ReducibilityQuery:
    """A fixed question against which baseline and shortcut are compared."""

    query_id: str
    observable: Mapping[str, Any]
    horizon: int
    tolerance: float
    error_metric: str
    evaluation_distribution_id: str

    def __post_init__(self) -> None:
        _require_text("query_id", self.query_id)
        _require_text("error_metric", self.error_metric)
        _require_text(
            "evaluation_distribution_id", self.evaluation_distribution_id
        )
        if not self.observable:
            raise ValueError("observable must be a non-empty mapping")
        if self.horizon < 1:
            raise ValueError("horizon must be at least 1")
        _require_nonnegative("tolerance", self.tolerance)

    def to_record(self) -> dict[str, Any]:
        return {
            "query_id": self.query_id,
            "observable": dict(self.observable),
            "horizon": self.horizon,
            "tolerance": self.tolerance,
            "error_metric": self.error_metric,
            "evaluation_distribution_id": self.evaluation_distribution_id,
        }


@dataclass(frozen=True)
class CostModel:
    """Comparable cost accounting for a baseline and proposed shortcut.

    Baseline execution/verification and shortcut inference/verification are
    totals over ``evaluation_queries``.  Frame construction and training are
    one-time costs amortized over ``amortization_queries``.
    """

    cost_model_id: str
    unit: str
    measurement_method: str
    evaluation_queries: int
    amortization_queries: int
    baseline_execution: float
    baseline_verification: float
    frame_construction: float
    training: float
    shortcut_inference: float
    shortcut_verification: float
    custom_unit_description: str | None = None

    _UNITS = {
        "wall_time_seconds",
        "cpu_seconds",
        "flop_estimate",
        "joules",
        "custom",
    }
    _METHODS = {"measured", "estimated", "hybrid"}

    def __post_init__(self) -> None:
        _require_text("cost_model_id", self.cost_model_id)
        if self.unit not in self._UNITS:
            raise ValueError(f"unit must be one of {sorted(self._UNITS)}")
        if self.measurement_method not in self._METHODS:
            raise ValueError(
                f"measurement_method must be one of {sorted(self._METHODS)}"
            )
        if self.unit == "custom":
            _require_text("custom_unit_description", self.custom_unit_description)
        if self.evaluation_queries < 1:
            raise ValueError("evaluation_queries must be at least 1")
        if self.amortization_queries < 1:
            raise ValueError("amortization_queries must be at least 1")
        for name in (
            "baseline_execution",
            "baseline_verification",
            "frame_construction",
            "training",
            "shortcut_inference",
            "shortcut_verification",
        ):
            _require_nonnegative(name, getattr(self, name))
        if self.baseline_total <= 0:
            raise ValueError("baseline total cost must be positive")
        if self.shortcut_per_query <= 0:
            raise ValueError("shortcut per-query cost must be positive")

    @property
    def baseline_total(self) -> float:
        return self.baseline_execution + self.baseline_verification

    @property
    def baseline_per_query(self) -> float:
        return self.baseline_total / self.evaluation_queries

    @property
    def shortcut_one_time_total(self) -> float:
        return self.frame_construction + self.training

    @property
    def shortcut_evaluation_total(self) -> float:
        return self.shortcut_inference + self.shortcut_verification

    @property
    def shortcut_per_query(self) -> float:
        amortized_one_time = (
            self.shortcut_one_time_total / self.amortization_queries
        )
        evaluation = self.shortcut_evaluation_total / self.evaluation_queries
        return amortized_one_time + evaluation

    @property
    def shortcut_gain_log(self) -> float:
        """Natural log of baseline cost divided by shortcut cost."""

        return math.log(self.baseline_per_query / self.shortcut_per_query)

    @classmethod
    def from_record(cls, record: Mapping[str, Any]) -> "CostModel":
        baseline = record["baseline"]
        shortcut = record["shortcut"]
        return cls(
            cost_model_id=record["cost_model_id"],
            unit=record["unit"],
            measurement_method=record["measurement_method"],
            evaluation_queries=record["evaluation_queries"],
            amortization_queries=record["amortization_queries"],
            baseline_execution=baseline["execution"],
            baseline_verification=baseline["verification"],
            frame_construction=shortcut["frame_construction"],
            training=shortcut["training"],
            shortcut_inference=shortcut["inference"],
            shortcut_verification=shortcut["verification"],
            custom_unit_description=record.get("custom_unit_description"),
        )

    def to_record(self) -> dict[str, Any]:
        record: dict[str, Any] = {
            "cost_model_id": self.cost_model_id,
            "unit": self.unit,
            "measurement_method": self.measurement_method,
            "evaluation_queries": self.evaluation_queries,
            "amortization_queries": self.amortization_queries,
            "baseline": {
                "execution": self.baseline_execution,
                "verification": self.baseline_verification,
            },
            "shortcut": {
                "frame_construction": self.frame_construction,
                "training": self.training,
                "inference": self.shortcut_inference,
                "verification": self.shortcut_verification,
            },
        }
        if self.custom_unit_description is not None:
            record["custom_unit_description"] = self.custom_unit_description
        return record


@dataclass(frozen=True)
class ControlResult:
    name: str
    passed: bool
    details: str = ""

    def __post_init__(self) -> None:
        _require_text("control name", self.name)


@dataclass(frozen=True)
class ShortcutTrial:
    """One observer-relative reducibility trial."""

    trial_id: str
    system_id: str
    frame_id: str
    algorithm_class: str
    query: ReducibilityQuery
    cost_model: CostModel
    baseline_error: float
    shortcut_error: float
    baseline_coverage: float
    shortcut_coverage: float
    minimum_coverage: float
    same_query: bool
    same_evaluation_set: bool
    same_error_metric: bool
    same_tolerance: bool
    held_out_evaluation: bool
    required_controls: tuple[str, ...]
    controls: tuple[ControlResult, ...]
    minimum_log_gain: float = 0.0

    def __post_init__(self) -> None:
        for name in ("trial_id", "system_id", "frame_id", "algorithm_class"):
            _require_text(name, getattr(self, name))
        for name in ("baseline_error", "shortcut_error"):
            _require_nonnegative(name, getattr(self, name))
        for name in (
            "baseline_coverage",
            "shortcut_coverage",
            "minimum_coverage",
        ):
            _require_probability(name, getattr(self, name))
        if not math.isfinite(self.minimum_log_gain):
            raise ValueError("minimum_log_gain must be finite")
        if not self.required_controls:
            raise ValueError("at least one required negative control is required")
        if len(set(self.required_controls)) != len(self.required_controls):
            raise ValueError("required_controls must not contain duplicates")
        control_names = [control.name for control in self.controls]
        if len(set(control_names)) != len(control_names):
            raise ValueError("controls must not contain duplicate names")

    @property
    def shortcut_gain_log(self) -> float:
        return self.cost_model.shortcut_gain_log

    def assess(self) -> TrialStatus:
        """Classify the trial without making a global irreducibility claim."""

        if not all(
            (
                self.same_query,
                self.same_evaluation_set,
                self.same_error_metric,
                self.same_tolerance,
            )
        ):
            return TrialStatus.INVALID_COMPARISON

        if (
            self.baseline_error > self.query.tolerance
            or self.baseline_coverage < self.minimum_coverage
        ):
            return TrialStatus.BASELINE_FAILURE

        if (
            self.shortcut_error > self.query.tolerance
            or self.shortcut_coverage < self.minimum_coverage
        ):
            return TrialStatus.FIDELITY_FAILURE

        if self.shortcut_gain_log <= self.minimum_log_gain:
            return TrialStatus.NO_OBSERVED_SHORTCUT

        controls_by_name = {control.name: control for control in self.controls}
        present_required = [
            controls_by_name[name]
            for name in self.required_controls
            if name in controls_by_name
        ]
        if any(not control.passed for control in present_required):
            return TrialStatus.CONTROL_FAILURE

        controls_complete = all(
            name in controls_by_name for name in self.required_controls
        )
        costs_measured = self.cost_model.measurement_method == "measured"
        if not (self.held_out_evaluation and controls_complete and costs_measured):
            return TrialStatus.CANDIDATE_REDUCIBILITY

        return TrialStatus.SUPPORTED_REDUCIBILITY

    @classmethod
    def from_record(cls, record: Mapping[str, Any]) -> "ShortcutTrial":
        query_record = record["query"]
        comparability = record["comparability"]
        query = ReducibilityQuery(
            query_id=query_record["query_id"],
            observable=query_record["observable"],
            horizon=query_record["horizon"],
            tolerance=query_record["tolerance"],
            error_metric=query_record["error_metric"],
            evaluation_distribution_id=query_record[
                "evaluation_distribution_id"
            ],
        )
        controls = tuple(
            ControlResult(
                name=control["name"],
                passed=control["passed"],
                details=control.get("details", ""),
            )
            for control in record["controls"]
        )
        return cls(
            trial_id=record["trial_id"],
            system_id=record["system_id"],
            frame_id=record["frame_id"],
            algorithm_class=record["algorithm_class"],
            query=query,
            cost_model=CostModel.from_record(record["cost_model"]),
            baseline_error=record["baseline_error"],
            shortcut_error=record["shortcut_error"],
            baseline_coverage=record["baseline_coverage"],
            shortcut_coverage=record["shortcut_coverage"],
            minimum_coverage=record["minimum_coverage"],
            same_query=comparability["same_query"],
            same_evaluation_set=comparability["same_evaluation_set"],
            same_error_metric=comparability["same_error_metric"],
            same_tolerance=comparability["same_tolerance"],
            held_out_evaluation=record["held_out_evaluation"],
            required_controls=tuple(record["required_controls"]),
            controls=controls,
            minimum_log_gain=record.get("minimum_log_gain", 0.0),
        )

    def to_record(self) -> dict[str, Any]:
        return {
            "trial_id": self.trial_id,
            "system_id": self.system_id,
            "frame_id": self.frame_id,
            "algorithm_class": self.algorithm_class,
            "query": self.query.to_record(),
            "cost_model": self.cost_model.to_record(),
            "baseline_error": self.baseline_error,
            "shortcut_error": self.shortcut_error,
            "baseline_coverage": self.baseline_coverage,
            "shortcut_coverage": self.shortcut_coverage,
            "minimum_coverage": self.minimum_coverage,
            "comparability": {
                "same_query": self.same_query,
                "same_evaluation_set": self.same_evaluation_set,
                "same_error_metric": self.same_error_metric,
                "same_tolerance": self.same_tolerance,
            },
            "held_out_evaluation": self.held_out_evaluation,
            "required_controls": list(self.required_controls),
            "controls": [
                {
                    "name": control.name,
                    "passed": control.passed,
                    "details": control.details,
                }
                for control in self.controls
            ],
            "minimum_log_gain": self.minimum_log_gain,
        }


@dataclass(frozen=True)
class ReducibilityAtlasEntry:
    """A bounded atlas entry derived from a positive shortcut trial."""

    entry_id: str
    trial_id: str
    system_id: str
    frame_id: str
    query_id: str
    region_spec: Mapping[str, Any]
    horizon: int
    tolerance: float
    error_metric: str
    cost_unit: str
    shortcut_gain_log: float
    coverage: float
    claim_status: TrialStatus
    validity_scope: str
    evidence_artifact: str

    def __post_init__(self) -> None:
        for name in (
            "entry_id",
            "trial_id",
            "system_id",
            "frame_id",
            "query_id",
            "error_metric",
            "cost_unit",
            "validity_scope",
            "evidence_artifact",
        ):
            _require_text(name, getattr(self, name))
        if not self.region_spec:
            raise ValueError("region_spec must be a non-empty mapping")
        if self.horizon < 1:
            raise ValueError("horizon must be at least 1")
        _require_nonnegative("tolerance", self.tolerance)
        _require_probability("coverage", self.coverage)
        if not math.isfinite(self.shortcut_gain_log):
            raise ValueError("shortcut_gain_log must be finite")
        if self.claim_status not in {
            TrialStatus.CANDIDATE_REDUCIBILITY,
            TrialStatus.SUPPORTED_REDUCIBILITY,
        }:
            raise ValueError("atlas entries require a positive shortcut status")

    @classmethod
    def from_trial(
        cls,
        *,
        entry_id: str,
        trial: ShortcutTrial,
        region_spec: Mapping[str, Any],
        validity_scope: str,
        evidence_artifact: str,
    ) -> "ReducibilityAtlasEntry":
        status = trial.assess()
        if status not in {
            TrialStatus.CANDIDATE_REDUCIBILITY,
            TrialStatus.SUPPORTED_REDUCIBILITY,
        }:
            raise ValueError(
                f"trial status {status.value!r} cannot produce an atlas entry"
            )
        return cls(
            entry_id=entry_id,
            trial_id=trial.trial_id,
            system_id=trial.system_id,
            frame_id=trial.frame_id,
            query_id=trial.query.query_id,
            region_spec=region_spec,
            horizon=trial.query.horizon,
            tolerance=trial.query.tolerance,
            error_metric=trial.query.error_metric,
            cost_unit=trial.cost_model.unit,
            shortcut_gain_log=trial.shortcut_gain_log,
            coverage=trial.shortcut_coverage,
            claim_status=status,
            validity_scope=validity_scope,
            evidence_artifact=evidence_artifact,
        )

    def to_record(self) -> dict[str, Any]:
        record = asdict(self)
        record["claim_status"] = self.claim_status.value
        return record


def _require_text(name: str, value: str | None) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


def _require_nonnegative(name: str, value: float) -> None:
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{name} must be finite and nonnegative")


def _require_probability(name: str, value: float) -> None:
    if not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError(f"{name} must be between 0 and 1")

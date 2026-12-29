"""Fail-closed diagnostic taxonomy for QFG-2.

The classifications in this module are thresholded experimental conditions,
not universal natural kinds or causal mechanism findings.  Uncertainty that
crosses a declared threshold produces an ambiguous result.  A representation
gain remains only a candidate after matched controls; replication is external
to this local formal validation.
"""

from __future__ import annotations

from dataclasses import dataclass, fields
from enum import Enum
import math


class FogConditionLabel(str, Enum):
    AMBIGUOUS_THRESHOLD = "ambiguous_threshold"
    SCARCITY_CANDIDATE = "scarcity_candidate"
    VOLUME_RELEVANCE_IMBALANCE = "volume_relevance_imbalance"
    ORACLE_CONTROL_REQUIRED = "oracle_control_required"
    BOUNDED_RECOVERY_GAP = "bounded_recovery_gap"
    UNCLASSIFIED = "unclassified"


class RepresentationComparisonLabel(str, Enum):
    INVALID_MATCH = "invalid_match"
    NO_CLEAR_RECOVERY_GAIN = "no_clear_recovery_gain"
    MECHANISM_UNDERDETERMINED = "mechanism_underdetermined"
    REPRESENTATION_GAIN_CANDIDATE = "representation_gain_candidate"


@dataclass(frozen=True)
class Estimate:
    """Point estimate with a symmetric reported uncertainty half-width."""

    value: float
    half_width: float = 0.0

    def __post_init__(self) -> None:
        if not math.isfinite(self.value):
            raise ValueError("estimate value must be finite")
        if not math.isfinite(self.half_width) or self.half_width < 0:
            raise ValueError("estimate half_width must be finite and nonnegative")

    @property
    def lower(self) -> float:
        return self.value - self.half_width

    @property
    def upper(self) -> float:
        return self.value + self.half_width

    def threshold_side(self, threshold: float) -> str:
        if not math.isfinite(threshold):
            raise ValueError("threshold must be finite")
        if self.upper < threshold:
            return "low"
        if self.lower > threshold:
            return "high"
        return "ambiguous"


@dataclass(frozen=True)
class FogThresholds:
    signal_volume_high: float
    task_information_high: float
    recoverability_adequate: float

    def __post_init__(self) -> None:
        for field in fields(self):
            value = getattr(self, field.name)
            if not math.isfinite(value):
                raise ValueError(f"{field.name} must be finite")


@dataclass(frozen=True)
class FogCondition:
    condition_id: str
    signal_volume: Estimate
    task_information: Estimate
    bounded_recoverability: Estimate
    oracle_recoverability: Estimate | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.condition_id, str) or not self.condition_id.strip():
            raise ValueError("condition_id must be non-empty text")


@dataclass(frozen=True)
class ComparisonControls:
    task_matched: bool
    accessible_data_matched: bool
    model_capacity_matched: bool
    compute_matched: bool
    training_effort_matched: bool
    access_matched: bool
    estimator_family_matched: bool

    @property
    def all_matched(self) -> bool:
        return all(getattr(self, field.name) for field in fields(self))


def classify_condition(
    condition: FogCondition,
    thresholds: FogThresholds,
) -> FogConditionLabel:
    """Classify a condition only when uncertainty clears every needed gate."""

    volume = condition.signal_volume.threshold_side(thresholds.signal_volume_high)
    information = condition.task_information.threshold_side(
        thresholds.task_information_high
    )
    recovery = condition.bounded_recoverability.threshold_side(
        thresholds.recoverability_adequate
    )
    if "ambiguous" in (volume, information, recovery):
        return FogConditionLabel.AMBIGUOUS_THRESHOLD
    if volume == information == recovery == "low":
        return FogConditionLabel.SCARCITY_CANDIDATE
    if volume == "high" and information == "low":
        return FogConditionLabel.VOLUME_RELEVANCE_IMBALANCE
    if information == "high" and recovery == "low":
        if condition.oracle_recoverability is None:
            return FogConditionLabel.ORACLE_CONTROL_REQUIRED
        oracle = condition.oracle_recoverability.threshold_side(
            thresholds.recoverability_adequate
        )
        if oracle == "ambiguous":
            return FogConditionLabel.AMBIGUOUS_THRESHOLD
        if oracle == "high":
            return FogConditionLabel.BOUNDED_RECOVERY_GAP
    return FogConditionLabel.UNCLASSIFIED


def assess_representation_comparison(
    baseline: FogCondition,
    candidate: FogCondition,
    *,
    controls: ComparisonControls,
    volume_match_tolerance: float,
    information_match_tolerance: float,
    minimum_recovery_gain: float = 0.0,
) -> RepresentationComparisonLabel:
    """Assess a putative representation gain under conservative interval gates."""

    for name, value in (
        ("volume_match_tolerance", volume_match_tolerance),
        ("information_match_tolerance", information_match_tolerance),
        ("minimum_recovery_gain", minimum_recovery_gain),
    ):
        if not math.isfinite(value) or value < 0:
            raise ValueError(f"{name} must be finite and nonnegative")
    if not _matched(
        baseline.signal_volume,
        candidate.signal_volume,
        volume_match_tolerance,
    ) or not _matched(
        baseline.task_information,
        candidate.task_information,
        information_match_tolerance,
    ):
        return RepresentationComparisonLabel.INVALID_MATCH
    conservative_gain = (
        candidate.bounded_recoverability.lower
        - baseline.bounded_recoverability.upper
    )
    if conservative_gain <= minimum_recovery_gain:
        return RepresentationComparisonLabel.NO_CLEAR_RECOVERY_GAIN
    if not controls.all_matched:
        return RepresentationComparisonLabel.MECHANISM_UNDERDETERMINED
    return RepresentationComparisonLabel.REPRESENTATION_GAIN_CANDIDATE


def _matched(left: Estimate, right: Estimate, tolerance: float) -> bool:
    return abs(left.value - right.value) + left.half_width + right.half_width <= tolerance

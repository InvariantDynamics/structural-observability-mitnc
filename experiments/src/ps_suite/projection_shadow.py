"""Correspondence-gated projection and Perceptual Shadow semantics.

The module repairs two legacy graph claims without turning a deterministic
formal check into empirical warrant.  Projection discrepancy is measurable
only after a CMP-1 correspondence passes its gates.  A Perceptual Shadow is a
candidate only when task-relevant collapse, downstream divergence, and a
matched attribution control are all present.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import math
from typing import Sequence

from ps_suite.correspondence import (
    ComparisonResult,
    ComparisonStatus,
    CorrespondenceContract,
)


class AttributionStatus(str, Enum):
    """Evidence states for attributing downstream divergence to collapse."""

    NOT_TESTED = "not_tested"
    SUPPORTED_BY_MATCHED_CONTROL = "supported_by_matched_control"
    CONTESTED = "contested"


class ShadowStatus(str, Enum):
    """Fail-closed outcomes for the PS-1 -> PS-2 -> PS-3 hierarchy."""

    NO_COLLAPSE = "no_collapse"
    BLINDNESS_ONLY = "blindness_only"
    INCOMPARABLE = "incomparable"
    INSUFFICIENT_APERTURE = "insufficient_aperture"
    DOWNSTREAM_ATTRIBUTION_UNDERDETERMINED = (
        "downstream_attribution_underdetermined"
    )
    PERCEPTUAL_SHADOW_CANDIDATE = "perceptual_shadow_candidate"


@dataclass(frozen=True)
class ProjectionDiscrepancy:
    """A legal post-correspondence discrepancy, never a causal diagnosis."""

    comparison: ComparisonResult
    cause_attributed: bool = False
    boundary: str = (
        "A discrepancy alone does not identify frame misalignment as its cause."
    )


@dataclass(frozen=True)
class ShadowAssessment:
    """One bounded classification of the Perceptual Shadow hierarchy."""

    status: ShadowStatus
    collapse_observed: bool
    representation_comparison: ComparisonResult | None
    guidance_comparison: ComparisonResult | None
    attribution_status: AttributionStatus
    reason: str

    @property
    def representation_distortion_observed(self) -> bool:
        return bool(
            self.representation_comparison
            and self.representation_comparison.status
            is ComparisonStatus.OUTSIDE_TOLERANCE
        )

    @property
    def guidance_divergence_observed(self) -> bool:
        return bool(
            self.guidance_comparison
            and self.guidance_comparison.status
            is ComparisonStatus.OUTSIDE_TOLERANCE
        )


def measure_projection_discrepancy(
    reference_observation: Sequence[float],
    frame_observation: Sequence[float],
    correspondence: CorrespondenceContract,
) -> ProjectionDiscrepancy:
    """Measure representation discrepancy after an admissible translation.

    The contract direction is reference/source to candidate-frame/target.  If
    the contract fails, the result preserves INCOMPARABLE or
    INSUFFICIENT_APERTURE and contains no manufactured distance.
    """

    return ProjectionDiscrepancy(
        comparison=correspondence.compare(
            reference_observation,
            frame_observation,
        )
    )


def local_projection_error_upper_bound(
    lipschitz_constant: float,
    perturbation_norm: float,
    residual_bound: float = 0.0,
) -> float:
    """Return a declared local upper bound, not a monotonicity law."""

    values = {
        "lipschitz_constant": lipschitz_constant,
        "perturbation_norm": perturbation_norm,
        "residual_bound": residual_bound,
    }
    for name, value in values.items():
        if not math.isfinite(value) or value < 0:
            raise ValueError(f"{name} must be finite and nonnegative")
    return lipschitz_constant * perturbation_norm + residual_bound


def linearized_output_change(
    jacobian: Sequence[Sequence[float]],
    perturbation: Sequence[float],
) -> tuple[float, ...]:
    """Apply a declared local Jacobian to expose null-direction controls."""

    delta = _finite_vector("perturbation", perturbation)
    rows = tuple(_finite_vector("jacobian row", row) for row in jacobian)
    if not rows:
        raise ValueError("jacobian must have at least one row")
    if any(len(row) != len(delta) for row in rows):
        raise ValueError("jacobian rows must match perturbation dimension")
    return tuple(sum(value * delta[index] for index, value in enumerate(row)) for row in rows)


def assess_perceptual_shadow(
    *,
    task_distinction_collapsed: bool,
    reference_representation: Sequence[float],
    frame_representation: Sequence[float],
    representation_correspondence: CorrespondenceContract,
    attribution_status: AttributionStatus,
    reference_guidance: Sequence[float] | None = None,
    frame_guidance: Sequence[float] | None = None,
    guidance_correspondence: CorrespondenceContract | None = None,
) -> ShadowAssessment:
    """Classify collapse, downstream divergence, and attribution separately.

    Guidance comparison is optional, but its two observations and contract
    must be supplied together.  No distance is computed for a non-collapsing
    case because any downstream discrepancy then has a rival mechanism rather
    than the PS-1 mechanism under review.
    """

    guidance_items = (
        reference_guidance,
        frame_guidance,
        guidance_correspondence,
    )
    if any(item is None for item in guidance_items) and any(
        item is not None for item in guidance_items
    ):
        raise ValueError(
            "reference guidance, frame guidance, and guidance correspondence "
            "must be supplied together"
        )

    if not task_distinction_collapsed:
        return ShadowAssessment(
            status=ShadowStatus.NO_COLLAPSE,
            collapse_observed=False,
            representation_comparison=None,
            guidance_comparison=None,
            attribution_status=attribution_status,
            reason="No task-relevant distinguishability collapse was observed.",
        )

    representation = representation_correspondence.compare(
        reference_representation,
        frame_representation,
    )
    blocked = _blocked_shadow_status(representation)
    if blocked is not None:
        return ShadowAssessment(
            status=blocked,
            collapse_observed=True,
            representation_comparison=representation,
            guidance_comparison=None,
            attribution_status=attribution_status,
            reason=representation.reason,
        )

    guidance = None
    if guidance_correspondence is not None:
        guidance = guidance_correspondence.compare(
            reference_guidance or (),
            frame_guidance or (),
        )
        blocked = _blocked_shadow_status(guidance)
        if blocked is not None:
            return ShadowAssessment(
                status=blocked,
                collapse_observed=True,
                representation_comparison=representation,
                guidance_comparison=guidance,
                attribution_status=attribution_status,
                reason=guidance.reason,
            )

    downstream_divergence = (
        representation.status is ComparisonStatus.OUTSIDE_TOLERANCE
        or bool(
            guidance
            and guidance.status is ComparisonStatus.OUTSIDE_TOLERANCE
        )
    )
    if not downstream_divergence:
        return ShadowAssessment(
            status=ShadowStatus.BLINDNESS_ONLY,
            collapse_observed=True,
            representation_comparison=representation,
            guidance_comparison=guidance,
            attribution_status=attribution_status,
            reason=(
                "A distinction collapsed, but no downstream representation or "
                "guidance divergence exceeded its declared tolerance."
            ),
        )

    if attribution_status is AttributionStatus.SUPPORTED_BY_MATCHED_CONTROL:
        return ShadowAssessment(
            status=ShadowStatus.PERCEPTUAL_SHADOW_CANDIDATE,
            collapse_observed=True,
            representation_comparison=representation,
            guidance_comparison=guidance,
            attribution_status=attribution_status,
            reason=(
                "Collapse and downstream divergence are present, and a matched "
                "control supports bounded attribution."
            ),
        )

    return ShadowAssessment(
        status=ShadowStatus.DOWNSTREAM_ATTRIBUTION_UNDERDETERMINED,
        collapse_observed=True,
        representation_comparison=representation,
        guidance_comparison=guidance,
        attribution_status=attribution_status,
        reason=(
            "Downstream divergence is present, but its attribution to the "
            "collapsed distinction is not established."
        ),
    )


def _blocked_shadow_status(result: ComparisonResult) -> ShadowStatus | None:
    if result.status is ComparisonStatus.INCOMPARABLE:
        return ShadowStatus.INCOMPARABLE
    if result.status is ComparisonStatus.INSUFFICIENT_APERTURE:
        return ShadowStatus.INSUFFICIENT_APERTURE
    return None


def _finite_vector(name: str, values: Sequence[float]) -> tuple[float, ...]:
    vector = tuple(float(value) for value in values)
    if not vector or any(not math.isfinite(value) for value in vector):
        raise ValueError(f"{name} must be a non-empty finite vector")
    return vector

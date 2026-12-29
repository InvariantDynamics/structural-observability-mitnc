"""Fail-closed frame-correspondence contracts for F03.

The module implements two bounded correspondence families: invertible affine
coordinate changes and stochastic coarse-graining kernels.  It refuses to
manufacture a distance when warrant, semantic alignment, or aperture is
missing.  The implementation is a provisional interpretation of CMP-1, not a
general solution for heterogeneous frame comparison.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import math
from typing import Any, Mapping, Sequence


class ComparisonStatus(str, Enum):
    """Ordered outcomes for one declared comparison."""

    INCOMPARABLE = "incomparable"
    INSUFFICIENT_APERTURE = "insufficient_aperture"
    COMPARABLE = "comparable"
    WITHIN_TOLERANCE = "within_tolerance"
    OUTSIDE_TOLERANCE = "outside_tolerance"


@dataclass(frozen=True)
class ComparisonResult:
    status: ComparisonStatus
    divergence: float | None
    reason: str


@dataclass(frozen=True)
class CorrespondenceContract:
    """A typed CMP-1 contract with executable admissibility gates."""

    contract_id: str
    purpose: str
    source_frame_id: str
    target_frame_id: str
    comparison_domain: Mapping[str, Any]
    kind: str
    directionality: str
    transform_spec: Mapping[str, Any]
    divergence_name: str
    divergence_units: str
    tolerance: float
    warrant_status: str
    warrant_basis: str
    units_alignment: str
    temporal_alignment: str
    source_aperture: str
    target_aperture: str
    uncertainty_method: str
    validity_scope: str
    non_claims: tuple[str, ...]

    _KINDS = {"affine_bijection", "stochastic_kernel"}
    _DIRECTIONALITY = {"bidirectional", "source_to_target"}
    _DIVERGENCES = {"euclidean_l2", "total_variation"}
    _WARRANT_STATES = {"warranted", "absent", "contested"}
    _UNIT_STATES = {"compatible", "converted", "incompatible"}
    _TEMPORAL_STATES = {"aligned", "bounded_lag", "unaligned"}
    _APERTURE_STATES = {"sufficient", "insufficient"}

    def __post_init__(self) -> None:
        for name in (
            "contract_id",
            "purpose",
            "source_frame_id",
            "target_frame_id",
            "divergence_units",
            "warrant_basis",
            "uncertainty_method",
            "validity_scope",
        ):
            _require_text(name, getattr(self, name))
        if self.kind not in self._KINDS:
            raise ValueError(f"kind must be one of {sorted(self._KINDS)}")
        if self.directionality not in self._DIRECTIONALITY:
            raise ValueError(
                f"directionality must be one of {sorted(self._DIRECTIONALITY)}"
            )
        if self.divergence_name not in self._DIVERGENCES:
            raise ValueError(
                f"divergence must be one of {sorted(self._DIVERGENCES)}"
            )
        if self.warrant_status not in self._WARRANT_STATES:
            raise ValueError(
                f"warrant status must be one of {sorted(self._WARRANT_STATES)}"
            )
        if self.units_alignment not in self._UNIT_STATES:
            raise ValueError(
                f"units alignment must be one of {sorted(self._UNIT_STATES)}"
            )
        if self.temporal_alignment not in self._TEMPORAL_STATES:
            raise ValueError(
                "temporal alignment must be one of "
                f"{sorted(self._TEMPORAL_STATES)}"
            )
        for name, state in (
            ("source aperture", self.source_aperture),
            ("target aperture", self.target_aperture),
        ):
            if state not in self._APERTURE_STATES:
                raise ValueError(
                    f"{name} must be one of {sorted(self._APERTURE_STATES)}"
                )
        if not math.isfinite(self.tolerance) or self.tolerance < 0:
            raise ValueError("tolerance must be finite and nonnegative")
        if not self.comparison_domain:
            raise ValueError("comparison_domain must be non-empty")
        if not self.non_claims:
            raise ValueError("non_claims must preserve at least one boundary")

        support = self.comparison_domain.get("support", {})
        time_window = self.comparison_domain.get("time_window", {})
        source_dimension = support.get("source_dimension")
        target_dimension = support.get("target_dimension")
        if not isinstance(source_dimension, int) or source_dimension < 1:
            raise ValueError("comparison domain source_dimension must be positive")
        if not isinstance(target_dimension, int) or target_dimension < 1:
            raise ValueError("comparison domain target_dimension must be positive")
        if time_window.get("end", 0) < time_window.get("start", 0):
            raise ValueError("comparison domain time_window must be ordered")

        if self.kind == "affine_bijection":
            self._validate_affine_spec()
        else:
            self._validate_kernel_spec()

    @classmethod
    def from_record(cls, record: Mapping[str, Any]) -> "CorrespondenceContract":
        divergence = record["divergence"]
        warrant = record["translation_warrant"]
        semantic = record["semantic_alignment"]
        aperture = record["aperture"]
        uncertainty = record["uncertainty_propagation"]
        return cls(
            contract_id=record["contract_id"],
            purpose=record["purpose"],
            source_frame_id=record["source_frame_id"],
            target_frame_id=record["target_frame_id"],
            comparison_domain=record["comparison_domain"],
            kind=record["kind"],
            directionality=record["directionality"],
            transform_spec=record["transform_spec"],
            divergence_name=divergence["name"],
            divergence_units=divergence["units"],
            tolerance=float(record["tolerance"]),
            warrant_status=warrant["status"],
            warrant_basis=warrant["basis"],
            units_alignment=semantic["units"],
            temporal_alignment=semantic["temporal"],
            source_aperture=aperture["source"],
            target_aperture=aperture["target"],
            uncertainty_method=uncertainty["method"],
            validity_scope=record["validity_scope"],
            non_claims=tuple(record["non_claims"]),
        )

    def admissibility(self) -> ComparisonResult:
        if self.warrant_status != "warranted":
            return ComparisonResult(
                ComparisonStatus.INCOMPARABLE,
                None,
                f"translation warrant is {self.warrant_status}",
            )
        if self.units_alignment == "incompatible":
            return ComparisonResult(
                ComparisonStatus.INCOMPARABLE,
                None,
                "unit semantics are incompatible",
            )
        if self.temporal_alignment == "unaligned":
            return ComparisonResult(
                ComparisonStatus.INCOMPARABLE,
                None,
                "temporal semantics are unaligned",
            )
        if (
            self.source_aperture == "insufficient"
            or self.target_aperture == "insufficient"
        ):
            return ComparisonResult(
                ComparisonStatus.INSUFFICIENT_APERTURE,
                None,
                "one or both frames lack the declared comparison support",
            )
        return ComparisonResult(
            ComparisonStatus.COMPARABLE,
            None,
            "contract passes declared admissibility gates",
        )

    def compare(
        self,
        source_observation: Sequence[float],
        target_observation: Sequence[float],
    ) -> ComparisonResult:
        gate = self.admissibility()
        if gate.status is not ComparisonStatus.COMPARABLE:
            return gate

        translated = self.translate(source_observation)
        target = _finite_vector("target_observation", target_observation)
        if len(translated) != len(target):
            raise ValueError("translated source and target dimensions must match")
        divergence = self._divergence(translated, target)
        status = (
            ComparisonStatus.WITHIN_TOLERANCE
            if divergence <= self.tolerance
            else ComparisonStatus.OUTSIDE_TOLERANCE
        )
        return ComparisonResult(
            status,
            divergence,
            f"{self.divergence_name}={divergence:.12g}; tolerance={self.tolerance:.12g}",
        )

    def translate(self, source_observation: Sequence[float]) -> tuple[float, ...]:
        source = _finite_vector("source_observation", source_observation)
        if self.kind == "affine_bijection":
            matrix = self.transform_spec["matrix"]
            offset = self.transform_spec["offset"]
            if len(source) != len(matrix):
                raise ValueError("source dimension does not match affine matrix")
            return tuple(
                sum(float(value) * source[column] for column, value in enumerate(row))
                + float(offset[row_index])
                for row_index, row in enumerate(matrix)
            )

        kernel = self.transform_spec["kernel"]
        if len(source) != len(kernel):
            raise ValueError("source dimension does not match kernel rows")
        _require_distribution("source_observation", source)
        target_dimension = len(kernel[0])
        translated = tuple(
            sum(source[row] * float(kernel[row][column]) for row in range(len(kernel)))
            for column in range(target_dimension)
        )
        _require_distribution("translated distribution", translated)
        return translated

    def _divergence(
        self,
        translated: Sequence[float],
        target: Sequence[float],
    ) -> float:
        if self.divergence_name == "euclidean_l2":
            return math.sqrt(
                sum((left - right) ** 2 for left, right in zip(translated, target))
            )
        _require_distribution("translated distribution", translated)
        _require_distribution("target_observation", target)
        return 0.5 * sum(
            abs(left - right) for left, right in zip(translated, target)
        )

    def _validate_affine_spec(self) -> None:
        if self.directionality != "bidirectional":
            raise ValueError("affine_bijection requires bidirectional semantics")
        if self.divergence_name != "euclidean_l2":
            raise ValueError("affine_bijection v0.1 requires euclidean_l2")
        matrix = self.transform_spec.get("matrix")
        offset = self.transform_spec.get("offset")
        if not isinstance(matrix, list) or not matrix:
            raise ValueError("affine matrix must be a non-empty list")
        dimension = len(matrix)
        if any(not isinstance(row, list) or len(row) != dimension for row in matrix):
            raise ValueError("affine matrix must be square")
        numeric_matrix = [list(_finite_vector("affine row", row)) for row in matrix]
        if not isinstance(offset, list) or len(offset) != dimension:
            raise ValueError("affine offset must match matrix dimension")
        _finite_vector("affine offset", offset)
        if _matrix_rank(numeric_matrix) != dimension:
            raise ValueError("affine_bijection matrix must be nonsingular")
        support = self.comparison_domain["support"]
        if (
            support["source_dimension"] != dimension
            or support["target_dimension"] != dimension
        ):
            raise ValueError("affine dimensions must match the comparison domain")

    def _validate_kernel_spec(self) -> None:
        if self.directionality != "source_to_target":
            raise ValueError("stochastic_kernel is source_to_target")
        if self.divergence_name != "total_variation":
            raise ValueError("stochastic_kernel v0.1 requires total_variation")
        kernel = self.transform_spec.get("kernel")
        if not isinstance(kernel, list) or not kernel:
            raise ValueError("kernel must be a non-empty list")
        if not isinstance(kernel[0], list) or not kernel[0]:
            raise ValueError("kernel rows must be non-empty lists")
        target_dimension = len(kernel[0])
        for index, row in enumerate(kernel):
            if not isinstance(row, list) or len(row) != target_dimension:
                raise ValueError("kernel rows must share a target dimension")
            _require_distribution(f"kernel row {index}", row)
        support = self.comparison_domain["support"]
        if (
            support["source_dimension"] != len(kernel)
            or support["target_dimension"] != target_dimension
        ):
            raise ValueError("kernel dimensions must match the comparison domain")


def _require_text(name: str, value: Any) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be non-empty text")


def _finite_vector(name: str, values: Sequence[float]) -> tuple[float, ...]:
    if isinstance(values, (str, bytes)) or not values:
        raise ValueError(f"{name} must be a non-empty numeric sequence")
    result = tuple(float(value) for value in values)
    if any(not math.isfinite(value) for value in result):
        raise ValueError(f"{name} must contain only finite values")
    return result


def _require_distribution(name: str, values: Sequence[float]) -> None:
    vector = _finite_vector(name, values)
    if any(value < 0 for value in vector):
        raise ValueError(f"{name} must be nonnegative")
    if not math.isclose(sum(vector), 1.0, rel_tol=1e-9, abs_tol=1e-9):
        raise ValueError(f"{name} must sum to 1")


def _matrix_rank(matrix: list[list[float]]) -> int:
    """Compute numerical rank by bounded Gaussian elimination."""

    work = [row[:] for row in matrix]
    row_count = len(work)
    column_count = len(work[0])
    rank = 0
    for column in range(column_count):
        pivot = max(range(rank, row_count), key=lambda row: abs(work[row][column]))
        if abs(work[pivot][column]) <= 1e-12:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        pivot_value = work[rank][column]
        work[rank] = [value / pivot_value for value in work[rank]]
        for row in range(row_count):
            if row == rank:
                continue
            factor = work[row][column]
            work[row] = [
                value - factor * pivot_entry
                for value, pivot_entry in zip(work[row], work[rank])
            ]
        rank += 1
        if rank == row_count:
            break
    return rank

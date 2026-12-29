"""Bounded executable semantics for the FOG-2 and FOG-3 repairs.

The module separates observation volume, task information, and realized
recoverability, and it distinguishes a path derivative from a metric-dependent
gradient.  Its deterministic fixtures are formal and synthetic validation
only; they do not establish a general scientific law or an observer-space
field ontology.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Sequence


@dataclass(frozen=True)
class ResourceProfile:
    """Conditions that must remain fixed for a bounded FOG-2 comparison."""

    design_samples_per_class: int
    estimator: str
    compute_budget: str
    access_signature: str
    task: str
    loss: str

    def __post_init__(self) -> None:
        if self.design_samples_per_class < 1:
            raise ValueError("design_samples_per_class must be positive")
        for name in (
            "estimator",
            "compute_budget",
            "access_signature",
            "task",
            "loss",
        ):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be non-empty text")


@dataclass(frozen=True)
class FogDelta:
    """One independently measured change under a declared matched profile."""

    signal_volume_delta: float
    recoverability_delta: float
    resource_profile: ResourceProfile
    task_information_delta: float | None = None
    access_matched: bool = True

    def __post_init__(self) -> None:
        for name in ("signal_volume_delta", "recoverability_delta"):
            if not math.isfinite(getattr(self, name)):
                raise ValueError(f"{name} must be finite")
        if self.task_information_delta is not None and not math.isfinite(
            self.task_information_delta
        ):
            raise ValueError("task_information_delta must be finite when supplied")

    def is_volume_conditioned_event(self) -> bool:
        """Return the bounded event without inferring information from volume."""

        return (
            self.access_matched
            and self.signal_volume_delta > 0
            and self.recoverability_delta < 0
        )

    def is_information_conditioned_event(self) -> bool:
        """Require an independent positive information measurement."""

        return (
            self.access_matched
            and self.task_information_delta is not None
            and self.task_information_delta > 0
            and self.recoverability_delta < 0
        )


def split_binary_channel(
    subcells_per_signal: int,
    *,
    correct_probability: float = 0.75,
) -> tuple[tuple[float, ...], tuple[float, ...]]:
    """Refine an informative binary signal with task-irrelevant subcells.

    The subcell index is independent of the class.  Increasing the number of
    subcells therefore increases alphabet size while leaving the class mutual
    information and Bayes decision rule unchanged.
    """

    if subcells_per_signal < 1:
        raise ValueError("subcells_per_signal must be positive")
    if not 0.5 < correct_probability < 1.0:
        raise ValueError("correct_probability must be between 0.5 and 1")
    high = correct_probability / subcells_per_signal
    low = (1.0 - correct_probability) / subcells_per_signal
    class_zero = (high,) * subcells_per_signal + (low,) * subcells_per_signal
    class_one = (low,) * subcells_per_signal + (high,) * subcells_per_signal
    return class_zero, class_one


def mutual_information_bits(
    class_zero: Sequence[float],
    class_one: Sequence[float],
) -> float:
    """Compute I(class; observation) for two equally likely classes."""

    p0, p1 = _paired_distributions(class_zero, class_one)
    information = 0.0
    for probability_zero, probability_one in zip(p0, p1):
        marginal = 0.5 * (probability_zero + probability_one)
        for conditional in (probability_zero, probability_one):
            if conditional > 0:
                information += 0.5 * conditional * math.log2(
                    conditional / marginal
                )
    return information


def bayes_accuracy(
    class_zero: Sequence[float],
    class_one: Sequence[float],
) -> float:
    """Return equal-prior oracle accuracy for known class distributions."""

    p0, p1 = _paired_distributions(class_zero, class_one)
    return 0.5 * sum(max(left, right) for left, right in zip(p0, p1))


def plugin_histogram_accuracy(
    class_zero: Sequence[float],
    class_one: Sequence[float],
    *,
    design_samples_per_class: int,
) -> float:
    """Exact mean accuracy of an unsmoothed finite-sample cell classifier.

    Each cell is assigned to the class with the larger relative-frequency
    count in two equal-size design samples.  Count ties are randomized.  The
    expectation is exact because per-cell correctness depends only on the two
    marginal binomial counts.
    """

    if design_samples_per_class < 1:
        raise ValueError("design_samples_per_class must be positive")
    p0, p1 = _paired_distributions(class_zero, class_one)
    total = 0.0
    for probability_zero, probability_one in zip(p0, p1):
        choose_zero = 0.0
        choose_one = 0.0
        for count_zero in range(design_samples_per_class + 1):
            mass_zero = _binomial_pmf(
                design_samples_per_class,
                count_zero,
                probability_zero,
            )
            for count_one in range(design_samples_per_class + 1):
                joint_mass = mass_zero * _binomial_pmf(
                    design_samples_per_class,
                    count_one,
                    probability_one,
                )
                if count_zero > count_one:
                    choose_zero += joint_mass
                elif count_one > count_zero:
                    choose_one += joint_mass
                else:
                    choose_zero += 0.5 * joint_mass
                    choose_one += 0.5 * joint_mass
        total += 0.5 * (
            probability_zero * choose_zero
            + probability_one * choose_one
        )
    return total


def path_derivative(
    fidelity_differential: Sequence[float],
    tangent: Sequence[float],
) -> float:
    """Evaluate the covector dI_F on a path tangent dot(gamma)."""

    differential = _finite_vector("fidelity_differential", fidelity_differential)
    velocity = _finite_vector("tangent", tangent)
    if len(differential) != len(velocity):
        raise ValueError("differential and tangent dimensions must match")
    return sum(component * speed for component, speed in zip(differential, velocity))


def metric_gradient(
    fidelity_differential: Sequence[float],
    inverse_metric: Sequence[Sequence[float]] | None,
) -> tuple[float, ...]:
    """Raise a fidelity covector only when an inverse metric is declared."""

    differential = _finite_vector("fidelity_differential", fidelity_differential)
    if inverse_metric is None:
        raise ValueError("a declared inverse metric is required for grad I_F")
    matrix = tuple(_finite_vector("inverse_metric row", row) for row in inverse_metric)
    if len(matrix) != len(differential) or any(
        len(row) != len(differential) for row in matrix
    ):
        raise ValueError("inverse metric must be square and match the differential")
    for row_index, row in enumerate(matrix):
        for column_index, value in enumerate(row):
            if not math.isclose(
                value,
                matrix[column_index][row_index],
                rel_tol=1e-12,
                abs_tol=1e-12,
            ):
                raise ValueError("inverse metric must be symmetric")
    _require_positive_definite(matrix)
    return tuple(
        sum(row[column] * differential[column] for column in range(len(row)))
        for row in matrix
    )


def discrete_path_differences(
    fidelity_values: Sequence[float],
    *,
    edge_lengths: Sequence[float] | None = None,
) -> tuple[float, ...]:
    """Return edge differences, optionally normalized by declared lengths."""

    values = _finite_vector("fidelity_values", fidelity_values)
    if len(values) < 2:
        raise ValueError("a discrete path requires at least two vertices")
    differences = tuple(
        values[index + 1] - values[index] for index in range(len(values) - 1)
    )
    if edge_lengths is None:
        return differences
    lengths = _finite_vector("edge_lengths", edge_lengths)
    if len(lengths) != len(differences):
        raise ValueError("edge_lengths must match the number of path edges")
    if any(length <= 0 for length in lengths):
        raise ValueError("edge lengths must be strictly positive")
    return tuple(delta / length for delta, length in zip(differences, lengths))


def _paired_distributions(
    class_zero: Sequence[float],
    class_one: Sequence[float],
) -> tuple[tuple[float, ...], tuple[float, ...]]:
    p0 = _finite_vector("class_zero", class_zero)
    p1 = _finite_vector("class_one", class_one)
    if len(p0) != len(p1) or not p0:
        raise ValueError("class distributions must be non-empty and equally sized")
    for name, values in (("class_zero", p0), ("class_one", p1)):
        if any(value < 0 for value in values):
            raise ValueError(f"{name} must be nonnegative")
        if not math.isclose(sum(values), 1.0, rel_tol=1e-12, abs_tol=1e-12):
            raise ValueError(f"{name} must sum to 1")
    return p0, p1


def _finite_vector(name: str, values: Sequence[float]) -> tuple[float, ...]:
    vector = tuple(float(value) for value in values)
    if not vector or any(not math.isfinite(value) for value in vector):
        raise ValueError(f"{name} must be a non-empty finite vector")
    return vector


def _binomial_pmf(trials: int, successes: int, probability: float) -> float:
    return (
        math.comb(trials, successes)
        * probability**successes
        * (1.0 - probability) ** (trials - successes)
    )


def _require_positive_definite(matrix: Sequence[Sequence[float]]) -> None:
    """Validate a symmetric matrix with a Cholesky factorization."""

    dimension = len(matrix)
    factor = [[0.0 for _ in range(dimension)] for _ in range(dimension)]
    for row in range(dimension):
        for column in range(row + 1):
            residual = matrix[row][column] - sum(
                factor[row][inner] * factor[column][inner]
                for inner in range(column)
            )
            if row == column:
                if residual <= 1e-12:
                    raise ValueError("inverse metric must be positive definite")
                factor[row][column] = math.sqrt(residual)
            else:
                factor[row][column] = residual / factor[column][column]

"""Typed exact and approximate observational relations for OBS-2.

Exact equality of observation kernels induces an equivalence relation.  A
divergence threshold instead induces a purpose- and tolerance-conditioned
neighborhood relation whose symmetry and transitivity are not assumed.  An
explicit connected-component closure is available when a quotient is needed,
but its chain-merging diagnostic must be retained.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
import math


Distribution = Sequence[float]
Divergence = Callable[[Distribution, Distribution], float]


@dataclass(frozen=True)
class ClosureComponent:
    """One component of an explicitly chain-closed epsilon neighborhood."""

    state_ids: tuple[str, ...]
    max_pairwise_divergence: float
    epsilon: float

    @property
    def chain_merged(self) -> bool:
        """Whether closure merged a pair outside the original threshold."""

        return self.max_pairwise_divergence > self.epsilon


def total_variation(left: Distribution, right: Distribution) -> float:
    """Return total-variation distance between finite distributions."""

    p = _normalized_distribution("left", left)
    q = _normalized_distribution("right", right)
    if len(p) != len(q):
        raise ValueError("distributions must have equal support size")
    return 0.5 * sum(abs(a - b) for a, b in zip(p, q))


def exact_observational_classes(
    kernels: Mapping[str, Distribution],
) -> tuple[tuple[str, ...], ...]:
    """Partition state identifiers by exact equality of observation kernels."""

    normalized = _normalized_kernels(kernels)
    classes: dict[tuple[float, ...], list[str]] = {}
    for state_id in sorted(normalized):
        classes.setdefault(normalized[state_id], []).append(state_id)
    return tuple(tuple(members) for members in classes.values())


def approximately_indistinguishable(
    left: Distribution,
    right: Distribution,
    *,
    divergence: Divergence,
    epsilon: float,
) -> bool:
    """Evaluate one directed tolerance relation without calling it equivalence."""

    _require_epsilon(epsilon)
    p = _normalized_distribution("left", left)
    q = _normalized_distribution("right", right)
    value = _divergence_value(divergence, p, q)
    return value <= epsilon


def epsilon_chain_closure(
    kernels: Mapping[str, Distribution],
    *,
    divergence: Divergence,
    epsilon: float,
) -> tuple[ClosureComponent, ...]:
    """Build an explicit equivalence closure from a symmetric neighborhood.

    Adjacency requires both directed divergence values to be within epsilon.
    Connected components form a genuine partition, but endpoints joined by a
    chain may be farther apart than epsilon.  ``chain_merged`` exposes that
    semantic broadening.
    """

    _require_epsilon(epsilon)
    normalized = _normalized_kernels(kernels)
    state_ids = tuple(sorted(normalized))
    adjacency = {state_id: set() for state_id in state_ids}
    pairwise: dict[tuple[str, str], float] = {}

    for left_index, left_id in enumerate(state_ids):
        for right_id in state_ids[left_index + 1 :]:
            left = normalized[left_id]
            right = normalized[right_id]
            symmetric_value = max(
                _divergence_value(divergence, left, right),
                _divergence_value(divergence, right, left),
            )
            pairwise[(left_id, right_id)] = symmetric_value
            if symmetric_value <= epsilon:
                adjacency[left_id].add(right_id)
                adjacency[right_id].add(left_id)

    components: list[ClosureComponent] = []
    remaining = set(state_ids)
    while remaining:
        start = min(remaining)
        stack = [start]
        members: set[str] = set()
        while stack:
            state_id = stack.pop()
            if state_id in members:
                continue
            members.add(state_id)
            stack.extend(adjacency[state_id] - members)
        remaining -= members
        ordered = tuple(sorted(members))
        maximum = 0.0
        for left_index, left_id in enumerate(ordered):
            for right_id in ordered[left_index + 1 :]:
                maximum = max(maximum, pairwise[(left_id, right_id)])
        components.append(
            ClosureComponent(
                state_ids=ordered,
                max_pairwise_divergence=maximum,
                epsilon=epsilon,
            )
        )
    return tuple(sorted(components, key=lambda item: item.state_ids))


def _normalized_kernels(
    kernels: Mapping[str, Distribution],
) -> dict[str, tuple[float, ...]]:
    if not kernels:
        raise ValueError("kernels must be a non-empty mapping")
    normalized: dict[str, tuple[float, ...]] = {}
    support_size: int | None = None
    for state_id, distribution in kernels.items():
        if not isinstance(state_id, str) or not state_id.strip():
            raise ValueError("state identifiers must be non-empty text")
        current = _normalized_distribution(state_id, distribution)
        if support_size is None:
            support_size = len(current)
        elif len(current) != support_size:
            raise ValueError("all kernels must share the same support size")
        normalized[state_id] = current
    return normalized


def _normalized_distribution(
    name: str,
    distribution: Distribution,
) -> tuple[float, ...]:
    values = tuple(float(value) for value in distribution)
    if not values:
        raise ValueError(f"{name} distribution must be non-empty")
    if any(not math.isfinite(value) or value < 0 for value in values):
        raise ValueError(f"{name} distribution must be finite and nonnegative")
    if not math.isclose(sum(values), 1.0, rel_tol=1e-12, abs_tol=1e-12):
        raise ValueError(f"{name} distribution must sum to one")
    return values


def _divergence_value(
    divergence: Divergence,
    left: Distribution,
    right: Distribution,
) -> float:
    value = float(divergence(left, right))
    if math.isnan(value) or value < 0:
        raise ValueError("divergence must return a nonnegative non-NaN value")
    return value


def _require_epsilon(epsilon: float) -> None:
    if not math.isfinite(epsilon) or epsilon < 0:
        raise ValueError("epsilon must be finite and nonnegative")

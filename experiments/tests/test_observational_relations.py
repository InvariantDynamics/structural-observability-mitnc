from __future__ import annotations

import math
import unittest

from ps_suite.observational_relations import (
    approximately_indistinguishable,
    epsilon_chain_closure,
    exact_observational_classes,
    total_variation,
)


class ObservationalRelationTests(unittest.TestCase):
    def test_exact_kernel_equality_partitions_states(self) -> None:
        classes = exact_observational_classes(
            {
                "x0": (0.75, 0.25),
                "x1": (0.75, 0.25),
                "x2": (0.25, 0.75),
            }
        )

        self.assertEqual(classes, (("x0", "x1"), ("x2",)))

    def test_epsilon_neighborhood_is_not_transitive(self) -> None:
        kernels = {
            "a": (1.0, 0.0),
            "b": (0.6, 0.4),
            "c": (0.2, 0.8),
        }

        self.assertTrue(
            approximately_indistinguishable(
                kernels["a"], kernels["b"], divergence=total_variation, epsilon=0.5
            )
        )
        self.assertTrue(
            approximately_indistinguishable(
                kernels["b"], kernels["c"], divergence=total_variation, epsilon=0.5
            )
        )
        self.assertFalse(
            approximately_indistinguishable(
                kernels["a"], kernels["c"], divergence=total_variation, epsilon=0.5
            )
        )

    def test_directed_divergence_need_not_be_symmetric(self) -> None:
        def binary_kl(left: tuple[float, ...], right: tuple[float, ...]) -> float:
            return sum(
                probability * math.log(probability / reference)
                for probability, reference in zip(left, right)
                if probability > 0
            )

        concentrated = (0.9, 0.1)
        balanced = (0.5, 0.5)
        self.assertTrue(
            approximately_indistinguishable(
                concentrated,
                balanced,
                divergence=binary_kl,
                epsilon=0.4,
            )
        )
        self.assertFalse(
            approximately_indistinguishable(
                balanced,
                concentrated,
                divergence=binary_kl,
                epsilon=0.4,
            )
        )

    def test_explicit_chain_closure_reports_semantic_broadening(self) -> None:
        components = epsilon_chain_closure(
            {
                "a": (1.0, 0.0),
                "b": (0.6, 0.4),
                "c": (0.2, 0.8),
            },
            divergence=total_variation,
            epsilon=0.5,
        )

        self.assertEqual(len(components), 1)
        self.assertEqual(components[0].state_ids, ("a", "b", "c"))
        self.assertAlmostEqual(components[0].max_pairwise_divergence, 0.8)
        self.assertTrue(components[0].chain_merged)

    def test_invalid_kernel_fails_closed(self) -> None:
        with self.assertRaisesRegex(ValueError, "sum to one"):
            exact_observational_classes({"x": (0.2, 0.2)})


if __name__ == "__main__":
    unittest.main()

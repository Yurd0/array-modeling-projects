"""Задание 39: модульные тесты для модуля array_utils (unittest).

Запуск из корня репозитория:
    python -m unittest discover -s tests -v
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from array_utils import (
    abs_negatives,
    array_max,
    array_mean,
    array_min,
    array_sum,
    binomial_pmf,
    count_by_sign,
    cyclic_shift_right,
    describe,
    even_filter,
    galton_bins_vectorized,
    normalize_bins,
    normal_pdf,
    reverse_array,
    second_maximum,
)


class ArrayUtilsTest(unittest.TestCase):
    """Проверка векторных операций над одномерными массивами."""

    def test_sum_and_mean(self):
        self.assertEqual(array_sum([1, 2, 3, 4]), 10.0)
        self.assertEqual(array_mean([1, 2, 3, 4]), 2.5)
        self.assertEqual(array_mean([]), 0.0)

    def test_min_max_without_builtins(self):
        data = [5, -3, 9, 0, 7]
        self.assertEqual(array_min(data), -3.0)
        self.assertEqual(array_max(data), 9.0)
        with self.assertRaises(ValueError):
            array_min([])

    def test_count_by_sign(self):
        self.assertEqual(
            count_by_sign([-2, 0, 3, -1, 5]),
            {"negative": 2, "zero": 1, "positive": 2},
        )

    def test_even_filter_and_abs(self):
        self.assertEqual(list(even_filter([1, 2, 3, 4, 6])), [2.0, 4.0, 6.0])
        self.assertEqual(list(abs_negatives([-4, 3, -7])), [4.0, 3.0, 7.0])

    def test_cyclic_shift_right(self):
        self.assertEqual(list(cyclic_shift_right([1, 2, 3, 4, 5], 3)), [3.0, 4.0, 5.0, 1.0, 2.0])
        self.assertEqual(list(cyclic_shift_right([1, 2, 3], 0)), [1.0, 2.0, 3.0])

    def test_reverse_array(self):
        self.assertEqual(list(reverse_array([1, 2, 3])), [3.0, 2.0, 1.0])

    def test_second_maximum(self):
        self.assertEqual(second_maximum([5, 1, 9, 4]), 5.0)
        self.assertIsNone(second_maximum([7]))

    def test_galton_bins_vectorized(self):
        bins = galton_bins_vectorized(rows=20, balls=1000, p=0.5, seed=42)
        self.assertEqual(len(bins), 21)
        self.assertEqual(bins.sum(), 1000.0)

    def test_binomial_pmf_sums_to_one(self):
        pmf = binomial_pmf(20, 0.5)
        self.assertAlmostEqual(float(pmf.sum()), 1.0, places=12)
        self.assertAlmostEqual(float(pmf.max()), float(pmf[10]), places=12)

    def test_normal_pdf_and_describe(self):
        peak = float(normal_pdf([0.0], mu=0.0, sigma=1.0)[0])
        self.assertAlmostEqual(peak, 0.398942, places=5)
        stats = describe([1, 2, 3, 4])
        self.assertAlmostEqual(stats["median"], 2.5)
        self.assertAlmostEqual(stats["variance"], 1.25)
        self.assertAlmostEqual(stats["std"], 1.118033, places=5)

    def test_normalize_bins(self):
        self.assertEqual(list(normalize_bins([1, 1, 2])), [0.25, 0.25, 0.5])


if __name__ == "__main__":
    unittest.main(verbosity=2)

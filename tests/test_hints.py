"""
Unit tests for HintEngine.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine.hints import HintEngine, HintType, is_prime, get_factors


class TestHints(unittest.TestCase):

    def test_prime_detector(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(7))
        self.assertTrue(is_prime(97))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(100))

    def test_factors_calculator(self):
        self.assertEqual(get_factors(12), [1, 2, 3, 4, 6, 12])
        self.assertEqual(get_factors(7), [1, 7])

    def test_even_odd_hint(self):
        txt_even, extra_even = HintEngine.get_hint(HintType.EVEN_ODD, 42, 1, 100)
        self.assertTrue(extra_even["is_even"])
        self.assertIn("EVEN", txt_even)

        txt_odd, extra_odd = HintEngine.get_hint(HintType.EVEN_ODD, 33, 1, 100)
        self.assertFalse(extra_odd["is_even"])
        self.assertIn("ODD", txt_odd)

    def test_range_halver(self):
        _, extra = HintEngine.get_hint(HintType.RANGE_HALVER, 25, 1, 100)
        self.assertEqual(extra["new_min"], 1)
        self.assertEqual(extra["new_max"], 50)

    def test_digit_sum_hint(self):
        _, extra = HintEngine.get_hint(HintType.DIGIT_SUM, 78, 1, 100)
        self.assertEqual(extra["digit_sum"], 15)


if __name__ == "__main__":
    unittest.main()

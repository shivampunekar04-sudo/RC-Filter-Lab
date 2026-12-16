"""Regression checks for E12 selection and tolerance corners."""
import unittest
from math import pi
from design import choose


class DesignTests(unittest.TestCase):
    def test_standard_value(self):
        r, nominal, low, high = choose(1500, 10)
        self.assertEqual(r, 10000)
        self.assertAlmostEqual(nominal, 1591.54943, places=4)
        self.assertAlmostEqual(low, 1 / (2 * pi * 10500 * 11e-9))
        self.assertAlmostEqual(high, 1 / (2 * pi * 9500 * 9e-9))

    def test_zero_tolerance(self):
        _, nominal, low, high = choose(1000, 100, 0, 0)
        self.assertEqual(low, nominal)
        self.assertEqual(high, nominal)

    def test_frequency_error_is_minimized(self):
        # 8.2k and 10k straddle the target. 10k is closer in frequency.
        self.assertEqual(choose(1755, 10)[0], 10000)
        self.assertEqual(choose(1800, 10)[0], 8200)

    def test_invalid_inputs(self):
        for args in [(0, 10), (100, -1), (float("nan"), 10), (1e12, 100),
                     (50, 10, 100), (50, 10, 5, -1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                choose(*args)


if __name__ == "__main__":
    unittest.main()

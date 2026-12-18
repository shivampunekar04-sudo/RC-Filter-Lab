import math
import unittest
from transient import pulse


class PulseTests(unittest.TestCase):
    def test_one_time_constant(self):
        rows = list(pulse(10, 10, 100))
        self.assertEqual(len(rows), 201)
        self.assertEqual(rows[0], (0, 1, 0))
        self.assertEqual(rows[100][:2], (100, 0))
        self.assertAlmostEqual(rows[100][2], 1 - math.exp(-1))
        self.assertAlmostEqual(rows[200][2], rows[100][2] * math.exp(-5))
        for i, (a, b) in enumerate(zip(rows, rows[1:])):
            self.assertLess(a[0], b[0])
            self.assertEqual(a[2] < b[2], i < 100)

    def test_load(self):
        self.assertAlmostEqual(list(pulse(8, 10, 50, 10, 2))[100][2],
                               (1 - math.exp(-1)) / 2)

    def test_short_and_invalid(self):
        self.assertAlmostEqual(list(pulse(10, 10, 1e-16))[100][2], 1e-18, delta=1e-30)
        with self.assertRaises(ValueError):
            list(pulse(10, 10, 0))

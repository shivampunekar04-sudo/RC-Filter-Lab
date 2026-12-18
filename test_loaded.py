import math
import unittest
from loaded import model
from sweep import sweep


class LoadingTests(unittest.TestCase):
    def test_open_matches_sweep(self):
        gain, tau, pole = model(10, 10)
        self.assertEqual((gain, tau), (1, 100))
        self.assertAlmostEqual(pole, list(sweep(10, 10))[200][0])

    def test_source_and_load(self):
        gain, tau, pole = model(8, 10, 2, 10)
        self.assertEqual((gain, tau), (0.5, 50))
        # Cross-check the pole directly with complex admittance in siemens.
        z = 1 / (1/10000 + 2j*math.pi*pole*1e-8)
        h = z / (10000 + z)
        self.assertAlmostEqual(abs(h), gain/math.sqrt(2))
        self.assertAlmostEqual(h.real, -h.imag)

    def test_invalid(self):
        for inputs in [(0, 1), (1, -1), (1, 1, -1), (1, 1, 0, 0),
                       (1, 1, 0, math.nan)]:
            with self.assertRaises(ValueError):
                model(*inputs)

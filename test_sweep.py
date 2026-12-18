"""Exercise the CSV exporter against real-valued transfer functions."""
import math
import subprocess
import sys
import unittest
from sweep import sweep


class SweepTests(unittest.TestCase):
    def test_four_decades(self):
        for r, c in [(0.001, 0.001), (10, 10), (10000, 1e6)]:
            rows = list(sweep(r, c))
            self.assertEqual(len(rows), 401)
            for i, (hz, lp, lag, hp, lead) in enumerate(rows):
                x = 10 ** ((i - 200) / 100)
                self.assertAlmostEqual(hz * 2 * math.pi * r * c * 1e-6, x)
                self.assertAlmostEqual(lp, -10 * math.log10(1 + x*x))
                self.assertAlmostEqual(hp, -10 * math.log10(1 + 1/(x*x)))
                self.assertAlmostEqual(lag, -math.degrees(math.atan(x)))
                self.assertAlmostEqual(lead - lag, 90)

    def test_invalid_input_writes_no_partial_csv(self):
        for args in [('0','1'), ('10','nan'), ('inf','20')]:
            proc = subprocess.run([sys.executable, 'sweep.py', *args], capture_output=True)
            self.assertEqual(proc.returncode, 2)
            self.assertEqual(proc.stdout, b'')


if __name__ == '__main__':
    unittest.main()

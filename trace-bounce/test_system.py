import unittest
import itertools
import subprocess
import sys
from pathlib import Path
from line import arrivals, voltage
from pulse import pulse
from reference import simulate


class SystemTests(unittest.TestCase):
    def test_delay_queues(self):
        worst = 0
        for r, z, load, rise in itertools.product(
                (0, 15, 48, 80), (45, 50, 55), (0, 50, 120, float('inf')), (1, 4, 30)):
            e = pulse(arrivals(r, z, load), 8, rise/10)
            for i, v in enumerate(simulate(r, z, load, 10, rise, 80, 300)):
                worst = max(worst, abs(v-voltage(e, i/10, rise/10)))
        print(f"43,200 sample comparisons, maximum difference {worst:.3g} V")
        self.assertLess(worst, 1e-11)

    def test_reproduce(self):
        for tool, data in [('demo.py', 'waveform.csv'), ('select_r.py', 'corners.csv')]:
            self.assertEqual(subprocess.check_output([sys.executable, tool]), Path(data).read_bytes())

    def test_invalid_pulse(self):
        p = subprocess.run([sys.executable, 'demo.py', '--width', '0'], capture_output=True)
        self.assertEqual(p.returncode, 2)
        self.assertFalse(p.stdout)

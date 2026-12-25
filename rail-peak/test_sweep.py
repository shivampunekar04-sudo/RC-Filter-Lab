import itertools
import math
from pathlib import Path
import subprocess
import sys
import unittest
from board import board
from pdn import rail
from optimize import rank, PARTS
from sweep import grid, peak


def reference(net, f):
    # Expand the three parallel impedances as ABC/(AB+BC+CA).
    w = 2*math.pi*f
    a, b, c = [complex(x.r, w*x.l-(1/w/x.c if x.c else 0)) for x in net]
    return a*b*c/(a*b+b*c+c*a)


class Verification(unittest.TestCase):
    def test_complex(self):
        worst = 0
        for r in PARTS:
            for ratios in itertools.product((.8,1.2),(.8,1.2),(.6,1.4)):
                net = board(r,*ratios)
                for f in grid():
                    worst = max(worst, abs(reference(net,f)-rail(net,f)))
        print(f'67312 complex samples, max difference {worst:.3g} ohm')
        self.assertLess(worst, 1e-12)

    def test_dense(self):
        worst = 0
        for r in PARTS:
            for ratios in itertools.product((.8,1.2),(.8,1.2),(.6,1.4)):
                net = board(r,*ratios)
                fine = max(abs(reference(net,f)) for f in grid(6001))
                worst = max(worst, abs(peak(net)[1]/fine-1))
        print(f'112 dense sweeps, max relative difference {worst:.3g}')
        self.assertLess(worst, .0001)

    def test_rank(self):
        rows = rank()
        self.assertEqual(rows[0][0], 330)
        self.assertAlmostEqual(rows[0][1], 246.26609, places=4)

    def test_exports(self):
        for script, csv in [('demo.py','nominal.csv'), ('optimize.py','corners.csv')]:
            self.assertEqual(subprocess.check_output([sys.executable,script]),Path(csv).read_bytes())

    def test_bad_current(self):
        p = subprocess.run([sys.executable,'demo.py','--ma','nan'], capture_output=True)
        self.assertEqual(p.returncode, 2)
        self.assertFalse(p.stdout)

import math
import unittest
from board import board
from pdn import Branch, rail
from sweep import grid, peak


class Network(unittest.TestCase):
    def test_invalid(self):
        for x in (0, -1, math.nan, math.inf):
            with self.assertRaises(ValueError):
                Branch(1, x)
            with self.assertRaises(ValueError):
                rail(board(), x)
        with self.assertRaises(ValueError):
            board(-1)
        with self.assertRaises(ValueError):
            rail([], 1e6)

    def test_resonance(self):
        for branch in board()[1:]:
            f = 1/(math.tau*math.sqrt(branch.l*branch.c))
            self.assertAlmostEqual(abs(rail([branch], f)), branch.r)

    def test_parallel(self):
        b = board()[1]
        for f in grid():
            self.assertAlmostEqual(abs(rail([b,b],f)-b.z(f)/2), 0)

    def test_endpoint(self):
        self.assertEqual(peak(board()[:1])[0], 30e6)
        self.assertEqual(grid()[0], 1e6)
        with self.assertRaises(ValueError):
            grid(1)

    def test_opposing_currents(self):
        net = board()
        f, z = peak(net)
        v = rail(net, f)
        currents = [v/b.z(f) for b in net]
        self.assertLess(abs(sum(currents)-1), 1e-12)
        self.assertLess(currents[1].imag*currents[2].imag, 0)
        self.assertGreater(z, abs(rail(net[:2], f)))
        self.assertAlmostEqual(f/1e6, 11.0706, places=4)

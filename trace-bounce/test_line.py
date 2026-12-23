import unittest
from line import arrivals, voltage
from pulse import pulse, vertices, crossings
from select_r import rank, corners


class LineTests(unittest.TestCase):
    def test_open(self):
        self.assertEqual(arrivals(0, count=3), [(1, 6.6), (3, -6.6), (5, 6.6)])

    def test_short(self):
        self.assertEqual(voltage(arrivals(15, load=0), 9), 0)

    def test_matched_far(self):
        self.assertAlmostEqual(voltage(arrivals(25, load=50), 20), 2.2)

    def test_matched_near(self):
        self.assertEqual(voltage(arrivals(50), .999), 0)
        self.assertAlmostEqual(voltage(arrivals(50), 1.2, .4), 1.65)
        self.assertAlmostEqual(voltage(arrivals(50), 13), 3.3)

    def test_dc(self):
        for r in (12, 40, 80):
            for load in (20, 75, 1000):
                self.assertAlmostEqual(voltage(arrivals(r, load=load, count=100), 201),
                                       3.3*load/(r+load))

    def test_bad_parameters(self):
        for options in (dict(z=0), dict(delay=-1), dict(count=0), dict(load=float('nan'))):
            with self.assertRaises(ValueError):
                arrivals(15, **options)
        with self.assertRaises(ValueError):
            pulse([], 1, 2)

    def test_edges(self):
        for r, expected in ((15, 2), (48, 1), (50, 1)):
            pts = vertices(pulse(arrivals(r), 8, .4), .4)
            self.assertEqual(len(crossings(pts, 2.6)), expected)
            self.assertAlmostEqual(pts[-1][1], 0)
        self.assertEqual(crossings([(0, 0), (2, 4), (3, 4)], 4), [2])

    def test_selection(self):
        self.assertEqual(len(list(corners(33))), 8)
        self.assertEqual(rank()[0][0], 33)
        self.assertAlmostEqual(rank()[0][-1], 6.6*55/(55+12+32.67)-3.3)

# SPDX-License-Identifier: Apache-2.0
# Tests for fibercount.py (vuza-canons 0.9.0). Made by MV2 of Munim, Inc., with AI agents.
import json
import os
import random
import unittest

import fibercount as fc

HERE = os.path.dirname(os.path.abspath(__file__))


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


class TestArithmetic(unittest.TestCase):
    def test_small_cyclotomics(self):
        self.assertEqual(fc.cyclotomic(1), (-1, 1))
        self.assertEqual(fc.cyclotomic(2), (1, 1))
        self.assertEqual(fc.cyclotomic(6), (1, -1, 1))
        self.assertEqual(fc.cyclotomic(12), (1, 0, -1, 0, 1))
        self.assertEqual(fc.cyclotomic(36), (1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 1))
        self.assertIn(-2, fc.cyclotomic(105))

    def test_product_is_x_n_minus_1(self):
        # independent of the radical shortcut: prod_{d | n} Phi_d = x^n - 1
        for n in (72, 216, 612):
            prod = [1]
            for d in range(1, n + 1):
                if n % d == 0:
                    prod = poly_mul(prod, list(fc.cyclotomic(d)))
            self.assertEqual(prod, [-1] + [0] * (n - 1) + [1], n)

    def test_degrees(self):
        self.assertEqual(len(fc.cyclotomic(3672)) - 1, 1152)     # phi(8) phi(27) phi(17)
        self.assertEqual(len(fc.cyclotomic(4104)) - 1, 1296)     # phi(8) phi(27) phi(19)
        self.assertEqual(len(fc.cyclotomic(62424)) - 1, 19584)   # phi(8) phi(27) phi(289)

    def test_rem_matches_divmod(self):
        rng = random.Random(7)
        den = list(fc.cyclotomic(90))
        for _ in range(5):
            num = [rng.randrange(-3, 4) for _ in range(200)]
            _, r1 = fc.poly_divmod(num, den)
            self.assertEqual(fc.poly_rem(num, den), r1)

    def test_phi_controls(self):
        # same class mod 36, same residue mod 17, antipodal mod 3672: Phi_3672 divides
        self.assertTrue(fc.phi_divides(3672, [0, 1836]))
        self.assertFalse(fc.phi_divides(3672, [0]))
        self.assertTrue(fc.phi_divides(216, [0, 72, 144]))
        self.assertFalse(fc.phi_divides(216, [0, 72]))


class TestPieces(unittest.TestCase):
    def test_premise_2317(self):
        self.assertEqual(fc.lemma_premise(2, 3, 17),
                         {"classes": 36, "max_class": 4, "distinct_mod_r": True, "below_r": True})

    def test_route_closed_when_c3_holds(self):
        self.assertIsNone(fc.route_lift(2, 3, 5, 30, random.Random(1)))

    def test_route_lift_is_lift(self):
        X, _, M0 = fc.tile(2, 3, 17)
        A = fc.route_lift(2, 3, 17, 102, random.Random(5))
        self.assertEqual(sorted(a % M0 for a in A), X)
        self.assertTrue(fc.phi_divides(216, A))

    def test_conditions_of_theorem(self):
        self.assertTrue(fc.closed_by_fibercount(2, 3, 17, 3, 3))    # 6 < 17
        self.assertTrue(fc.closed_by_fibercount(2, 3, 17, 4, 3))    # 12 < 17
        self.assertFalse(fc.closed_by_fibercount(2, 3, 17, 3, 4))   # 18 > 17
        self.assertFalse(fc.closed_by_splitting(2, 3, 17, 3, 3))    # 17 < 36
        self.assertTrue(fc.closed_by_splitting(2, 3, 37, 3, 3))     # 37 > 36

    def test_fiber_sizes(self):
        s, periodic = fc.fiber_sizes([0, 17, 34, 3], 17, 289)
        self.assertEqual(s[0], 1)
        self.assertEqual(s[3], 1)
        self.assertFalse(periodic)


class TestResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads(json.dumps(fc.compute()))
        with open(os.path.join(HERE, "fibercount.json")) as f:
            cls.ref = json.load(f)

    def test_version(self):
        self.assertEqual(self.doc["version"], self.ref["version"])

    def test_summary(self):
        self.assertEqual(self.doc["summary"], self.ref["summary"])

    def test_sections(self):
        for section in ("premise", "conditions", "route_lifts", "least_open_23", "open_17_below_1e6"):
            self.assertEqual(self.doc[section], self.ref[section], section)


if __name__ == "__main__":
    unittest.main()

# SPDX-License-Identifier: Apache-2.0
# Tests for rigidfibre.py (vuza-canons 0.10.0). Made by MV2 of Munim, Inc., with AI agents.
import json
import os
import unittest

import rigidfibre as rf

HERE = os.path.dirname(os.path.abspath(__file__))


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return out


class TestArithmetic(unittest.TestCase):
    def test_small_cyclotomics(self):
        self.assertEqual(rf.cyclotomic(2), (1, 1))
        self.assertEqual(rf.cyclotomic(6), (1, -1, 1))
        self.assertEqual(rf.cyclotomic(8), (1, 0, 0, 0, 1))
        self.assertEqual(rf.cyclotomic(36), (1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 1))

    def test_product_is_x_n_minus_1(self):
        # independent of the radical shortcut: prod_{d | n} Phi_d = x^n - 1
        for n in (36, 216, 648):
            prod = [1]
            for d in range(1, n + 1):
                if n % d == 0:
                    prod = poly_mul(prod, list(rf.cyclotomic(d)))
            self.assertEqual(prod, [-1] + [0] * (n - 1) + [1], n)

    def test_residue(self):
        self.assertFalse(any(rf.residue(6, [(1, 1), (5, 1), (0, -1)])))   # zeta6 + zeta6^-1 = 1
        self.assertTrue(any(rf.residue(6, [(2, 1), (4, 1), (0, -1)])))    # that sum is -1
        self.assertFalse(any(rf.residue(216, [(0, 1), (72, 1), (144, 1)])))
        self.assertEqual(rf.residue(8, [(4, 1)]), (-1, 0, 0, 0))

    def test_signs_used_in_the_theorem(self):
        # xi of order 2^a: xi(L) = xi(-L) = -1 for L = 2^(a-1) 3^(b-1), and xi(P/2) = -1
        for a in range(3, 7):
            for b in range(3, 6):
                L = 2 ** (a - 1) * 3 ** (b - 1)
                half = 2 ** (a - 1) * 3 ** b
                self.assertFalse(any(rf.residue(2 ** a, [(L, 1), (-L, 1), (0, 2)])))
                self.assertFalse(any(rf.residue(2 ** a, [(half, 1), (0, 1)])))


class TestPieces(unittest.TestCase):
    def test_pairs(self):
        self.assertEqual(rf.pair_solutions(6), [[1, 5]])
        self.assertEqual(rf.pair_solutions(10), [])
        self.assertEqual(rf.pair_solutions(15), [])

    def test_triples(self):
        self.assertEqual(rf.triple_solutions(6), [[0, 1, 4], [0, 2, 5]])
        self.assertEqual(rf.triple_solutions(15), [])
        self.assertTrue(rf.triple_form_ok(10, rf.triple_solutions(10)))

    def test_single_position_small(self):
        self.assertEqual(rf.single_position(2, 3, 3),
                         {"positions": 4, "multisets": 20, "pass": 4, "all_single": True})

    def test_config_factors(self):
        self.assertEqual(rf.config_factors(17, 1), [14])
        self.assertEqual(rf.config_factors(17, 2), [11, 17])

    def test_rules(self):
        self.assertTrue(rf.closed_by_rigid(2, 3, 17, 3, 4))      # 18 <= 19
        self.assertFalse(rf.closed_by_fibercount(2, 3, 17, 3, 4))
        self.assertTrue(rf.closed_by_rigid(2, 3, 23, 5, 3))      # 24 <= 25
        self.assertFalse(rf.closed_by_rigid(2, 3, 17, 5, 3))     # 24 > 19
        self.assertFalse(rf.closed_by_rigid(2, 3, 19, 5, 3))     # 24 > 21

    def test_kplus1(self):
        self.assertEqual(rf.kplus1_23(100), [[17, 3, 4], [23, 5, 3], [47, 6, 3], [53, 3, 5], [71, 5, 4]])


class TestResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads(json.dumps(rf.compute()))
        with open(os.path.join(HERE, "rigidfibre.json")) as f:
            cls.ref = json.load(f)

    def test_version(self):
        self.assertEqual(self.doc["version"], self.ref["version"])

    def test_summary(self):
        self.assertEqual(self.doc["summary"], self.ref["summary"])

    def test_sections(self):
        for section in ("pairs", "triples", "single_position", "product_nonvanishing", "injective_36",
                        "local_216", "local_648", "config_factors_17", "least_open_23",
                        "open_17_below_1e6", "kplus1_23"):
            self.assertEqual(self.doc[section], self.ref[section], section)


if __name__ == "__main__":
    unittest.main()

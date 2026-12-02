# SPDX-License-Identifier: Apache-2.0
# Tests for jointcount.py (vuza-canons 0.11.0). Made by MV2 of Munim, Inc., with AI agents.
import json
import os
import unittest

import jointcount as jc

HERE = os.path.dirname(os.path.abspath(__file__))


class TestOmega(unittest.TestCase):
    def test_powers_by_multiplication(self):
        # each table entry is the previous one times omega, and omega^6 = 1
        w = jc.OMEGA_POW[1]
        for k in range(6):
            self.assertEqual(jc.omega_mul(jc.OMEGA_POW[k], w), jc.OMEGA_POW[(k + 1) % 6], k)

    def test_phi6_vanishes(self):
        # omega^2 - omega + 1 = 0
        w2, w1 = jc.OMEGA_POW[2], jc.OMEGA_POW[1]
        self.assertEqual((w2[0] - w1[0] + 1, w2[1] - w1[1]), (0, 0))

    def test_column_sets(self):
        self.assertEqual(jc.zero_sets(), [[], [0, 3], [1, 4], [2, 5], [0, 2, 4], [1, 3, 5], [0, 1, 3, 4],
                                          [0, 2, 3, 5], [1, 2, 4, 5], [0, 1, 2, 3, 4, 5]])
        self.assertEqual(jc.unit_sets(), [[0], [1, 5], [0, 1, 4], [0, 2, 5], [0, 1, 3, 5], [0, 1, 2, 4, 5]])


class TestLocal(unittest.TestCase):
    def test_functionals(self):
        self.assertEqual(jc.local_d2([1, 5]), -2)
        self.assertEqual(jc.local_d2([0, 2, 4], -1), -3)
        self.assertEqual(jc.local_d3x2([0, 3], 0, 1), 4)
        self.assertEqual(jc.local_d3x2([0, 2, 4], 1, 2), 0)

    def test_no_violation(self):
        loc = jc.local_check()
        self.assertEqual(loc["violations"], 0)
        self.assertTrue(loc["g_free"])

    def test_weights_are_forced(self):
        # w2 * D2 + w3 * D3 <= extra for the column {mu - 1, mu + 1} (D2 = 3, D3 = 2, extra 1) and for a
        # triangle with D2 = -3 (extra 3), together with w2 + w3 = 1, force w2 = -1, w3 = 2.
        sols = [(w2, 1 - w2) for w2 in range(-5, 6) if 3 * w2 + 2 * (1 - w2) <= 1 and -3 * w2 <= 3]
        self.assertEqual(sols, [(-1, 2)])


class TestConcrete(unittest.TestCase):
    def test_216(self):
        self.assertEqual(jc.concrete_check(3, 3),
                         {"P": 216, "a": 3, "b": 3, "column_checks": 12096, "max_excess": 0,
                          "ct_matches_model": True})


class TestPeriods(unittest.TestCase):
    def test_rules(self):
        self.assertTrue(jc.closed_by_joint(17, 5, 3))       # K = 24 < 34: 249696
        self.assertFalse(jc.closed_by_joint(17, 4, 4))      # K = 36 > 34: 374544
        self.assertTrue(jc.closed_by_joint(19, 4, 4))       # K = 36 < 38
        self.assertEqual(jc.k_value(7, 3), 96)

    def test_least_open(self):
        self.assertEqual(jc.least_open(17), [374544, 4, 4])
        self.assertEqual(jc.least_open(19), [623808, 6, 3])


class TestResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads(json.dumps(jc.compute()))
        with open(os.path.join(HERE, "jointcount.json")) as f:
            cls.ref = json.load(f)

    def test_version(self):
        self.assertEqual(self.doc["version"], self.ref["version"])

    def test_summary(self):
        self.assertEqual(self.doc["summary"], self.ref["summary"])

    def test_sections(self):
        for section in ("local", "concrete", "least_open", "least_open_overall", "newly_settled_below_2e6",
                        "open_17_below_1e6"):
            self.assertEqual(self.doc[section], self.ref[section], section)


if __name__ == "__main__":
    unittest.main()

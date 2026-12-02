# SPDX-License-Identifier: Apache-2.0
"""vuza-canons 0.11.0: the joint 2-adic / 3-adic count (notes/joint_count.md).

Made by MV2 of Munim, Inc., with AI agents. Code Apache-2.0; results CC BY 4.0.

Setting (notes/rigid_fibres.md): p = 2, q = 3, P = 2^a 3^b (a, b >= 3), L = P/6, and a rigid
counterexample's complement B has fibres B_z over Z_{r^e} with k_z points in each class mod 6. When
K = 2^(a-2) 3^(b-2) < 2r some fibre is the product transversal Y, and every fibre has Y's column sums.

The proof sums two vanishing coefficients over all fibres: order 2^a (the folded class of Y's even and
of its odd points) and order 3^b (the coset of each of Y's three residues mod 3^b). Relative to Y each
class t of each fibre gets a 2-adic deficit D2_t and a 3-adic deficit D3_t; the sums are 6 r^e each.
The key inequality, checked here column by column, is

    2 * D3_t - D2_t <= k - 1      (k = points of the fibre in class t).

Summing gives 6 r^e <= 6 r^(e-1) (K - r), i.e. K >= 2r. So the route is closed whenever K < 2r.

This file checks the finite facts exactly (integers only):
  * the subsets of Z_6 whose omega-sum is 0 or 1 (omega = exp(2 pi i/6));
  * the inequality for every column set and every way a column can project (local model);
  * the same inequality on the true residues mod 2^a and 3^b at P = 216, 648 and 1296, for every
    choice of reference point, and that the c_t column matches the local model there;
  * the periods that the new bound settles and the least periods still open.
"""
import argparse
import itertools
import json
import os

VERSION = "0.11.0"

# omega = exp(2 pi i / 6) in the Z-basis (1, omega) of Z[omega], with omega^2 = omega - 1
OMEGA_POW = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def omega_mul(u, v):
    """Product in Z[omega]: (x1 + y1 w)(x2 + y2 w) with w^2 = w - 1."""
    x1, y1 = u
    x2, y2 = v
    yy = y1 * y2
    return (x1 * x2 - yy, x1 * y2 + y1 * x2 + yy)


def omega_sum(ms):
    x = y = 0
    for m in ms:
        u, v = OMEGA_POW[m % 6]
        x += u
        y += v
    return (x, y)


def subsets6():
    out = []
    for size in range(7):
        out.extend(itertools.combinations(range(6), size))
    return out


def zero_sets():
    """Column sets of a column whose common sum is 0."""
    return [list(s) for s in subsets6() if omega_sum(s) == (0, 0)]


def unit_sets():
    """Column sets S with sum over S of omega^m equal to omega^0 (the column c_t of Y, shifted to mu = 0)."""
    return [list(s) for s in subsets6() if omega_sum(s) == (1, 0)]


def local_d2(ms, sign=1):
    """Order-2^a coefficient at Y's folded class: point c + L m sits at pi(c) + m 2^(a-1) mod 2^a."""
    return sign * sum(1 if m % 2 == 0 else -1 for m in ms)


def local_d3x2(ms, offset, g):
    """Twice the real-part functional n(tau) - (n(tau+H) + n(tau+2H))/2 on one coset mod 3^b.
    The point c + L m sits at offset + m g in the coset, g = 2^(a-1) mod 3."""
    return sum(2 if (offset + m * g) % 3 == 0 else -1 for m in ms)


def local_check():
    """The key inequality in the local model, column by column.

    Column c_t (set S with sum omega^mu, mu = 0): D2 = 1 - d2, 2 D3 = 2 - d3x2, extra = |S| - 1.
    Other column (zero sum, any projection): D2 = -d2, 2 D3 = -d3x2, extra = |Z|.
    """
    ct_table = []
    violations = 0
    g_free = True
    for s in unit_sets():
        d2 = local_d2(s)
        d3 = local_d3x2(s, 0, 1)
        if local_d3x2(s, 0, 2) != d3:
            g_free = False
        delta2 = 1 - d2
        two_delta3 = 2 - d3
        if two_delta3 - delta2 > len(s) - 1:
            violations += 1
        ct_table.append([s, len(s), delta2, two_delta3])
    zero_table = []
    for z in zero_sets():
        best = None
        for sign in (1, -1, 0):
            d2 = local_d2(z, sign)
            options = [0] + [local_d3x2(z, o, g) for o in range(3) for g in (1, 2)]
            for d3 in options:
                lhs = d2 - d3
                if lhs > len(z):
                    violations += 1
                best = lhs if best is None else max(best, lhs)
        zero_table.append([z, best, len(z)])
    return {"ct_table": ct_table, "zero_table": zero_table, "g_free": g_free,
            "violations": violations}


def concrete_check(a, b):
    """The inequality on the true residues mod 2^a and 3^b, for every reference point y_t of every class t.

    For a reference y_t = c_t + L m_t (e = y_t mod 2^a, tau = y_t mod 3^b) and every column c of class t:
    v2[m] = +1 / -1 / 0 if c + L m is e / e + 2^(a-1) / neither mod 2^a; v3[m] = 2 / -1 / 0 if it is tau /
    tau + 3^(b-1) or tau + 2 3^(b-1) / neither mod 3^b. Column c_t takes every unit set shifted by m_t,
    every other column every zero set.
    """
    P = 2 ** a * 3 ** b
    L = P // 6
    m2 = 2 ** a
    h = m2 // 2
    m3 = 3 ** b
    H = m3 // 3
    zs = zero_sets()
    us = unit_sets()
    checks = 0
    excess = None
    model_ok = True
    for t in range(6):
        cols = [c for c in range(L) if c % 6 == t]
        for ct in cols:
            for mt in range(6):
                yt = ct + L * mt
                e = yt % m2
                eh = (e + h) % m2
                tau = yt % m3
                tau1 = (tau + H) % m3
                tau2 = (tau + 2 * H) % m3
                for c in cols:
                    v2 = []
                    v3 = []
                    for m in range(6):
                        y = c + L * m
                        r2 = y % m2
                        r3 = y % m3
                        v2.append(1 if r2 == e else (-1 if r2 == eh else 0))
                        v3.append(2 if r3 == tau else (-1 if r3 == tau1 or r3 == tau2 else 0))
                    if c == ct:
                        for s in us:
                            ms = [(mt + x) % 6 for x in s]
                            d2 = sum(v2[m] for m in ms)
                            d3 = sum(v3[m] for m in ms)
                            if d2 != local_d2(s) or d3 != local_d3x2(s, 0, 1):
                                model_ok = False
                            diff = (1 - d3 + d2) - (len(s) - 1)
                            excess = diff if excess is None else max(excess, diff)
                            checks += 1
                    else:
                        for s in zs:
                            d2 = sum(v2[m] for m in s)
                            d3 = sum(v3[m] for m in s)
                            diff = (d2 - d3) - len(s)
                            excess = diff if excess is None else max(excess, diff)
                            checks += 1
    return {"P": P, "a": a, "b": b, "column_checks": checks, "max_excess": excess,
            "ct_matches_model": model_ok}


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def k_value(a, b):
    return 2 ** (a - 2) * 3 ** (b - 2)


def closed_by_joint(r, a, b):
    """0.11.0 rule for X_{2,3,r}: the route is closed at 2^a 3^b r^e when K < 2r."""
    return k_value(a, b) < 2 * r


def least_open(r, amax=40, bmax=26):
    """Least period 2^a 3^b r^e (e >= 2) still open after 0.11.0: [M, a, b] with e = 2."""
    best = None
    for a in range(3, amax + 1):
        for b in range(3, bmax + 1):
            if k_value(a, b) > 2 * r:
                m = 2 ** a * 3 ** b * r * r
                if best is None or m < best[0]:
                    best = [m, a, b]
    return best


def periods(r, limit):
    """All (M, a, b, e) with M = 2^a 3^b r^e < limit, a, b >= 3, e >= 2."""
    out = []
    e = 2
    while 216 * r ** e < limit:
        a = 3
        while 2 ** a * 27 * r ** e < limit:
            b = 3
            while 2 ** a * 3 ** b * r ** e < limit:
                out.append((2 ** a * 3 ** b * r ** e, a, b, e))
                b += 1
            a += 1
        e += 1
    return out


def open_below(r, limit):
    return sorted(m for (m, a, b, e) in periods(r, limit) if k_value(a, b) > 2 * r)


def newly_settled_below(limit):
    """Periods open after 0.10.0 (K >= r + 3) and settled by 0.11.0 (K < 2r), for primes r >= 17."""
    out = []
    r = 17
    while 216 * r * r < limit:
        if is_prime(r):
            for (m, a, b, e) in periods(r, limit):
                k = k_value(a, b)
                if r + 3 <= k < 2 * r:
                    out.append(m)
        r += 1
    return sorted(out)


def compute():
    local = local_check()
    concrete = [concrete_check(3, 3), concrete_check(3, 4), concrete_check(4, 4)]
    lo = [[r] + least_open(r) for r in (17, 19, 23, 29, 31, 37)]
    overall = None
    for r in range(17, 200):
        if is_prime(r):
            m, a, b = least_open(r)
            if overall is None or m < overall[0]:
                overall = [m, r, a, b, 2]
    settled = newly_settled_below(2000000)
    open17 = open_below(17, 1000000)
    bad = local["violations"] + sum(1 for c in concrete if c["max_excess"] > 0 or not c["ct_matches_model"])
    summary = {
        "theorem": "p = 2, q = 3: the route Phi_{2^alpha 3^beta} | A (alpha, beta >= 3) is closed whenever "
                   "2^(a-2) 3^(b-2) < 2r",
        "weights": [-1, 2],
        "least_open_overall": overall[0],
        "newly_settled_below_2e6": len(settled),
        "open_17_below_1e6": len(open17),
        "violations": bad,
    }
    return {
        "version": VERSION,
        "summary": summary,
        "local": local,
        "concrete": concrete,
        "least_open": lo,
        "least_open_overall": overall,
        "newly_settled_below_2e6": settled,
        "open_17_below_1e6": open17,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out-dir", default="out")
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    doc = compute()
    path = os.path.join(args.out_dir, "jointcount.json")
    with open(path, "w") as f:
        json.dump(doc, f, indent=1)
    print(json.dumps(doc["summary"], indent=1))


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: Apache-2.0
# Closing the open route of the Tan-Zhang Apery tiles: the fiber-count theorem.
# Part of vuza-canons. Made by MV2 of Munim, Inc., with AI agents.
# Licensed under the Apache License 2.0.
"""fibercount: the open route Phi_{p^a q^b} of the Tan-Zhang tiles, closed at small exponents.

Setting (notes/apery_lifts.md, vuza-canons 0.8.0). p < q < r primes, r in <p, q>,
X = X_{p,q,r} = {pqr j + s : j < pq, s in Ap(<p,q>; r)} in Z_{M0}, M0 = p^2 q^2 r.
A lift A of X to Z_M (A = X mod M0) tiles; 0.8.0 left one route open for T2 on the
complement's side: Phi_{p^alpha q^beta} | A with alpha, beta >= 3 (it is used when C3 fails,
e.g. for every X_{2,3,r} with r >= 17).

Theorem (notes/fiber_count.md). Let C1 and C2 hold, M = p^a q^b r^e (times primes that the
0.8.0 Step 0 reduction removes), A a lift of X to Z_M and A (+) B = Z_M. If
        p^(a-2) q^(b-2) < r,
then Phi_{p^alpha q^beta} | B for all 3 <= alpha <= a, 3 <= beta <= b, so every such tiling
satisfies T2. For X_{2,3,17} this settles 62424 = 2^3 3^3 17^2, the least period 0.8.0 left
open; the least period still open becomes 187272 = 2^3 3^4 17^2.

Proof outline. (1) Lemma: Phi_{p^alpha q^beta r} never divides a lift (each class mod
p^2 q^2 has fewer than r points with distinct residues mod r; linear disjointness).
(2) So, with the 0.8.0 route gamma >= 2, every fiber B_z = {y : (y, z) in B} of
Z_M = Z_{p^a q^b} x Z_{r^e} has the same order-p^alpha q^beta Fourier coefficient.
(3) Fiber sizes are r-periodic and divisible by pq (Step 2 of 0.8.0), and sum over one
period to p^(a-1) q^(b-1); if p^(a-2) q^(b-2) < r some fiber is empty, so the common
coefficient is 0.

This module checks the finite inputs exactly: the class structure behind the Lemma for seven
tiles; on random lifts that DO use the open route (Phi_216 | A) that Phi_{216 r} and
Phi_{216 r^2} never divide A, by exact division by the cyclotomic polynomials; that those
lifts tile with two complements whose fiber profiles obey the counting identity; and the
table of periods left open.

Usage:
  python fibercount.py --out-dir out
"""
import argparse
import functools
import json
import os
import random
import sys

VERSION = "0.9.0"

TRIPLES = [(2, 3, 5), (2, 3, 7), (2, 3, 11), (2, 3, 13), (2, 3, 17), (2, 3, 19), (2, 5, 7)]
ROUTE_TRIPLES = [(2, 3, 17), (2, 3, 19)]
TABLE_PRIMES = [17, 19, 23, 29, 31, 37]


# ---------------------------------------------------------------- arithmetic
def factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def is_prime(n):
    return n >= 2 and factorize(n) == {n: 1}


def in_semigroup2(n, p, q):
    """n in the numerical semigroup <p, q> = {i p + j q : i, j >= 0}."""
    return n >= 0 and any((n - i * p) % q == 0 for i in range(n // p + 1))


# ------------------------------------------------- exact cyclotomic division
def poly_divmod(num, den):
    """Integer polynomials as coefficient lists, lowest degree first; den monic."""
    num = list(num)
    dd = len(den) - 1
    if den[dd] != 1:
        raise ValueError("divisor must be monic")
    if len(num) - 1 < dd:
        return [0], num
    q = [0] * (len(num) - dd)
    for i in range(len(num) - 1, dd - 1, -1):
        c = num[i]
        if c:
            q[i - dd] = c
            for j in range(dd + 1):
                num[i - dd + j] -= c * den[j]
    return q, num[:dd]


def poly_rem(num, den):
    """Remainder of num modulo the monic den, using only den's nonzero coefficients."""
    num = list(num)
    dd = len(den) - 1
    if den[dd] != 1:
        raise ValueError("divisor must be monic")
    if len(num) - 1 < dd:
        return num
    nz = [(j, c) for j, c in enumerate(den[:dd]) if c]
    for i in range(len(num) - 1, dd - 1, -1):
        c = num[i]
        if c:
            num[i] = 0
            base = i - dd
            for j, d in nz:
                num[base + j] -= c * d
    return num[:dd]


@functools.lru_cache(maxsize=None)
def cyclotomic(n):
    """Phi_n as a tuple of integer coefficients, lowest degree first.
    Uses Phi_n(x) = Phi_rad(n)(x^(n / rad(n))); squarefree n by exact division of x^n - 1."""
    rad = 1
    for prime in factorize(n):
        rad *= prime
    if rad != n:
        base = cyclotomic(rad)
        step = n // rad
        out = [0] * ((len(base) - 1) * step + 1)
        for i, c in enumerate(base):
            out[i * step] = c
        return tuple(out)
    poly = [-1] + [0] * (n - 1) + [1]  # x^n - 1
    for d in range(1, n):
        if n % d == 0:
            poly, r = poly_divmod(poly, list(cyclotomic(d)))
            if any(r):
                raise ArithmeticError("cyclotomic recursion failed at %d" % n)
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return tuple(poly)


def phi_divides(N, pts):
    """Exact test of Phi_N | sum x^y over the multiset pts (residues taken mod N)."""
    poly = [0] * N
    for y in pts:
        poly[y % N] += 1
    return not any(poly_rem(poly, list(cyclotomic(N))))


def is_tiling(A, B, M):
    seen = [0] * M
    for a in A:
        for b in B:
            seen[(a + b) % M] += 1
    return all(c == 1 for c in seen)


# ------------------------------------------------------------ the tiles
def apery_set(p, q, r):
    """Ap(<p,q>; r): the least element of <p,q> in each residue class mod r."""
    if not in_semigroup2(r, p, q):
        raise ValueError("r must lie in the numerical semigroup <p, q>")
    best = {}
    for n in range(r + (p - 1) * (q - 1)):
        c = n % r
        if c not in best and in_semigroup2(n, p, q):
            best[c] = n
    if len(best) != r:
        raise ArithmeticError("Apery set incomplete")
    return sorted(best.values())


def tile(p, q, r):
    """(X, B0, M0): the standard Tan-Zhang tile, its subgroup complement, its period."""
    ap = apery_set(p, q, r)
    K = p * q * r
    M0 = K * p * q
    X = sorted(K * j + s for j in range(p * q) for s in ap)
    B0 = [r * j for j in range(p * q)]
    return X, B0, M0


def cells(p, q, ap):
    N = [[0] * q for _ in range(p)]
    for s in ap:
        N[s % p][s % q] += 1
    return N


def conditions(p, q, N):
    c1 = any(len({N[u][t] % p for t in range(q)}) > 1 for u in range(p))
    c2 = any(len({N[u][t] % q for u in range(p)}) > 1 for t in range(q))
    c3 = any(not in_semigroup2(N[u][t], p, q) for u in range(p) for t in range(q))
    return c1, c2, c3


# ------------------------------------------------------- Lemma 1, its input
def lemma_premise(p, q, r):
    """In each class of X mod p^2 q^2 the points have pairwise distinct residues mod r,
    and every class has fewer than r points. (These two facts are all Lemma 1 uses.)"""
    X, _, _ = tile(p, q, r)
    D = p * p * q * q
    classes = {}
    for x in X:
        classes.setdefault(x % D, []).append(x % r)
    sizes = [len(v) for v in classes.values()]
    return {
        "classes": len(classes),
        "max_class": max(sizes),
        "distinct_mod_r": all(len(set(v)) == len(v) for v in classes.values()),
        "below_r": max(sizes) < r,
    }


# ------------------------------------------- lifts that use the open route
def route_lift(p, q, r, k, rng):
    """A random lift of X to Z_{M0 k} (pq | k) with Phi_{p^3 q^3} | A: inside each class
    mod p^2 q^2 the points are spread over Z_pq as randomly rotated p-cycles and q-cycles.
    Returns None when some class size is not in <p, q> (C3 holds: the route is closed)."""
    if k % (p * q):
        raise ValueError("pq must divide k")
    X, _, M0 = tile(p, q, r)
    D = p * p * q * q
    nord = D * p * q
    classes = {}
    for x in X:
        classes.setdefault(x % D, []).append(x)
    target = {}
    for z in sorted(classes):
        pts = list(classes[z])
        n = len(pts)
        sols = [(i, (n - i * p) // q) for i in range(n // p + 1) if (n - i * p) % q == 0]
        if not sols:
            return None
        alpha, beta = rng.choice(sols)
        ws = []
        for _ in range(alpha):
            s0 = rng.randrange(p * q)
            ws += [(s0 + q * i) % (p * q) for i in range(p)]
        for _ in range(beta):
            s0 = rng.randrange(p * q)
            ws += [(s0 + p * i) % (p * q) for i in range(q)]
        rng.shuffle(pts)
        for x, w in zip(pts, ws):
            target[x] = (z + D * w) % nord
    rinv = pow(r, -1, p * q)
    A = []
    for x in X:
        delta = ((target[x] - x) % nord) // D
        t = (delta * rinv) % (p * q) + p * q * rng.randrange(k // (p * q))
        A.append(x + M0 * t)
    return sorted(A)


def fiber_sizes(B, r, re_):
    """s(z) = #{b in B : b = z mod r^e}; returns (s(0..r-1), whether s is r-periodic)."""
    s = [0] * re_
    for b in B:
        s[b % re_] += 1
    periodic = all(s[z] == s[z % r] for z in range(re_))
    return s[:r], periodic


def route_check(p, q, r, trials, seed):
    """On lifts that use the open route at the least exponents (a = b = 3, e = 2):
    Phi_{p^3 q^3} | A (control), Phi_{p^3 q^3 r} and Phi_{p^3 q^3 r^2} never divide A
    (Lemma 1 and the 0.8.0 route gamma >= 2), A tiles with the standard complement and with
    a second one, and that complement's fibers obey the counting identity."""
    X, B0, M0 = tile(p, q, r)
    k = p * q * r
    M = M0 * k
    N = p ** 3 * q ** 3
    rng = random.Random(seed)
    B_std = sorted(b + M0 * i for b in B0 for i in range(k))
    shifts = [rng.randrange(p * q) for _ in B0]
    B_var = sorted(b + p * q * r * t + M0 * i for b, t in zip(B0, shifts) for i in range(k))
    out = {"M": M, "N": N, "trials": trials, "phi_N": 0, "phi_Nr": 0, "phi_Nr2": 0,
           "tiles_std": 0, "tiles_var": 0}
    for _ in range(trials):
        A = route_lift(p, q, r, k, rng)
        if A is None:
            return None
        out["phi_N"] += phi_divides(N, A)
        out["phi_Nr"] += phi_divides(N * r, A)
        out["phi_Nr2"] += phi_divides(N * r * r, A)
        out["tiles_std"] += is_tiling(A, B_std, M)
        out["tiles_var"] += is_tiling(A, B_var, M)
    sigma, periodic = fiber_sizes(B_var, r, r * r)
    out["sigma_var"] = sigma
    out["sigma_periodic"] = periodic
    out["sigma_sum"] = sum(sigma)
    out["sigma_pq_divides"] = all(s % (p * q) == 0 for s in sigma)
    out["phi_N_divides_B_var"] = phi_divides(N, B_var)
    return out


# ------------------------------------------------------ which periods stay open
def closed_by_fibercount(p, q, r, a, b):
    """The new theorem's condition (with C1 and C2): p^(a-2) q^(b-2) < r."""
    return p ** (a - 2) * q ** (b - 2) < r


def closed_by_splitting(p, q, r, a, b):
    """Laba-Londner, arXiv:2407.11374 Cor. 1.5(1) with p1 = r: r > p^(a-1) q^(b-1)."""
    return r > p ** (a - 1) * q ** (b - 1)


def least_open_23(r):
    """For X_{2,3,r} with C3 failing (r >= 17): least period 2^a 3^b r^e (a, b >= 3, e >= 2)
    at which neither 0.8.0, Laba-Londner (Cor. 6.2, Cor. 1.5) nor the new theorem decides T2."""
    best = None
    for a in range(3, 20):
        for b in range(3, 14):
            if closed_by_fibercount(2, 3, r, a, b) or closed_by_splitting(2, 3, r, a, b):
                continue
            M = 2 ** a * 3 ** b * r * r
            if best is None or M < best[0]:
                best = (M, a, b)
    return {"old": 216 * r * r, "new": best[0], "a": best[1], "b": best[2],
            "splitting_covers_old": closed_by_splitting(2, 3, r, 3, 3)}


def open_periods_23(r, limit):
    """Every period 2^a 3^b r^e < limit (a, b >= 3, e >= 2) still open for X_{2,3,r}."""
    out = []
    e = 2
    while r ** e * 216 < limit:
        a = 3
        while 2 ** a * 27 * r ** e < limit:
            b = 3
            while 2 ** a * 3 ** b * r ** e < limit:
                if not (closed_by_fibercount(2, 3, r, a, b) or closed_by_splitting(2, 3, r, a, b)):
                    out.append(2 ** a * 3 ** b * r ** e)
                b += 1
            a += 1
        e += 1
    return sorted(out)


# ------------------------------------------------------------------- report
def key(t):
    return "%d,%d,%d" % t


def compute():
    premise = {key(t): lemma_premise(*t) for t in TRIPLES}
    conds = {}
    for t in TRIPLES:
        c1, c2, c3 = conditions(t[0], t[1], cells(t[0], t[1], apery_set(*t)))
        conds[key(t)] = {"C1": c1, "C2": c2, "C3": c3}
    routes = {key(t): route_check(*t, trials=3, seed=20261202 + t[2]) for t in ROUTE_TRIPLES}
    table = {str(r): least_open_23(r) for r in TABLE_PRIMES}
    summary = {
        "lemma_premise_all": all(v["distinct_mod_r"] and v["below_r"] for v in premise.values()),
        "route_lifts_use_route": all(v["phi_N"] == v["trials"] for v in routes.values()),
        "lemma_never_fails": all(v["phi_Nr"] == 0 for v in routes.values()),
        "gamma2_never_fails": all(v["phi_Nr2"] == 0 for v in routes.values()),
        "all_tile": all(v["tiles_std"] == v["trials"] and v["tiles_var"] == v["trials"]
                        for v in routes.values()),
        "counting_identity": all(v["sigma_periodic"] and v["sigma_pq_divides"]
                                 and v["sigma_sum"] == 36 for v in routes.values()),
        "closes_62424": closed_by_fibercount(2, 3, 17, 3, 3),
        "least_open_17": table["17"]["new"],
    }
    return {
        "version": VERSION,
        "premise": premise,
        "conditions": conds,
        "route_lifts": routes,
        "least_open_23": table,
        "open_17_below_1e6": open_periods_23(17, 10 ** 6),
        "summary": summary,
    }


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="out")
    args = ap.parse_args(argv)
    os.makedirs(args.out_dir, exist_ok=True)
    doc = compute()
    with open(os.path.join(args.out_dir, "fibercount_full.json"), "w") as f:
        json.dump(doc, f, indent=1)
    print(json.dumps(doc["summary"], indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# SPDX-License-Identifier: Apache-2.0
# The rigid case of the Tan-Zhang open route: one transversal Y, and why it cannot sum to zero.
# Part of vuza-canons. Made by MV2 of Munim, Inc., with AI agents.
# Licensed under the Apache License 2.0.
"""rigidfibre: the open route of the Tan-Zhang tiles closed when p^(a-2) q^(b-2) <= r + 2.

Setting (notes/fiber_count.md, vuza-canons 0.9.0). X = X_{p,q,r} satisfies C1 and C2,
A is a lift of X to Z_M, M = p^a q^b r^e (a, b >= 3), A (+) B = Z_M, P = p^a q^b,
L = P / (pq), K = p^(a-2) q^(b-2). Write Z_M = Z_P x Z_{r^e} and B_z for the fibre over z.
0.9.0 proved T2 when K < r. If the route is used (Phi_{p^al q^be} does not divide B), every
fibre is nonempty and holds k(z mod r) points in each class mod pq, sum_d k_d = K.

New (notes/rigid_fibres.md):
  Lemma 4. The order-P Fourier coefficient is the same on every fibre. Every column
           {c + L m : m in Z_pq} lies in one class mod pq, so a fibre with one point per
           class (k = 1) is determined by that coefficient: all such fibres are ONE set Y.
  Lemma 5. Y is a product: Y = CRT(E x T), E one point per class mod p in Z_{p^a}, T one
           per class mod q in Z_{q^b}. (Phi_{p^a} | B forces Y-hat(xi) into q Z[zeta].)
           Hence Y-hat(xi) != 0 at every order p^al, q^be with al, be >= 2.
  Lemma 6. A fibre with k = 2 exists only if pq = 6 and is then (Y - L) u (Y + L).
           A fibre with k = 3 exists only if p = 2 and is then Y u W u (W + P/2).
  Theorem. If K <= r + 2, then Phi_{p^al q^be} | B for all 3 <= al <= a, 3 <= be <= b.
           (At order 2^a: sum over fibres = r^(e-1) Y-hat(xi) (n1 - 2 n2 + n3) with
           factors r - 3, r - 6 or r, never 0.)
For X_{2,3,17} this settles 187272 = 2^3 3^4 17^2 (K = 18 = r + 1), and every 2^3 3^4 17^e;
the least period still open becomes 249696 = 2^5 3^3 17^2.

This module checks the finite facts the proof uses, exactly (integer polynomial arithmetic):
the two- and three-term root-of-unity equations (Lemma 6), the single-position lemma behind
Lemma 5, that product transversals never vanish, that order-36 coefficients separate all
6^6 transversals of Z_36 mod 6 (Lemma 4 at the smallest size), the local fibre forms at
P = 216 and P = 648 on the true cyclotomic coefficients, the configuration factors, and the
table of periods left open.

Usage:
  python rigidfibre.py --out-dir out
"""
import argparse
import functools
import itertools
import json
import os
import sys

VERSION = "0.10.0"

PQ_LIST = [6, 10, 14, 15, 21, 22, 26, 33, 35]
SINGLE_CASES = [(2, 3, 3), (2, 3, 4), (2, 5, 3), (3, 2, 3), (3, 2, 4), (3, 5, 3), (5, 2, 2)]
PRODUCT_CASES = [(2, 3), (2, 4), (2, 5), (3, 3), (3, 4), (5, 2)]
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
        return num + [0] * (dd - len(num))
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


def residue(n, terms):
    """Coordinates of sum c x^e (terms: list of (e, c)) in Z[zeta_n] = Z[x]/Phi_n, power basis."""
    poly = [0] * n
    for e, c in terms:
        poly[e % n] += c
    return tuple(poly_rem(poly, list(cyclotomic(n))))


def power_table(n):
    """residue(n, [(j, 1)]) for j = 0 .. n-1."""
    return [residue(n, [(j, 1)]) for j in range(n)]


def vec_add(*vs):
    return tuple(sum(t) for t in zip(*vs))


# ------------------------------------------------ Lemma 6: the root equations
def pair_solutions(n):
    """All {x, y}, x < y in Z_n, with zeta_n^x + zeta_n^y = 1."""
    out = []
    for x, y in itertools.combinations(range(n), 2):
        if not any(residue(n, [(x, 1), (y, 1), (0, -1)])):
            out.append([x, y])
    return out


def triple_solutions(n):
    """All {x, y, w} distinct in Z_n with zeta_n^x + zeta_n^y + zeta_n^w = 1."""
    out = []
    for x, y, w in itertools.combinations(range(n), 3):
        if not any(residue(n, [(x, 1), (y, 1), (w, 1), (0, -1)])):
            out.append([x, y, w])
    return out


def triple_form_ok(n, sols):
    """Lemma 6 predicts: for even n exactly the {0, j, j + n/2} (j not 0, n/2); none for odd n."""
    if n % 2:
        return sols == []
    want = sorted(sorted([0, j, j + n // 2]) for j in range(1, n // 2))
    return sorted(sols) == want


# ------------------------------------------------- Lemma 5: single position
def single_position(prime, mult, exp):
    """Multisets of `mult` points in one class mod `prime` of Z_{prime^exp}: those whose
    sum of zeta^x is divisible by `mult` in Z[zeta_{prime^exp}] (gcd(prime, mult) = 1).
    Lemma 5 says: exactly the multisets with all points at one position."""
    N = prime ** exp
    positions = list(range(0, N, prime))
    total = 0
    passing = 0
    all_single = True
    for combo in itertools.combinations_with_replacement(positions, mult):
        total += 1
        res = residue(N, [(x, 1) for x in combo])
        if all(c % mult == 0 for c in res):
            passing += 1
            if len(set(combo)) != 1:
                all_single = False
    return {"positions": len(positions), "multisets": total, "pass": passing,
            "all_single": all_single}


def product_nonvanishing(prime, exp):
    """Every set E with one point in each class mod `prime` of Z_{prime^exp}: count the pairs
    (E, al), 2 <= al <= exp, with sum_{e in E} zeta_{prime^al}^e = 0. Lemma 5 says none."""
    N = prime ** exp
    classes = [range(rho, N, prime) for rho in range(prime)]
    sets = 0
    vanish = 0
    for E in itertools.product(*classes):
        sets += 1
        for al in range(2, exp + 1):
            if not any(residue(prime ** al, [(e, 1) for e in E])):
                vanish += 1
    return {"sets": sets, "vanish": vanish}


# ------------------------------------------ Lemma 4 at the smallest size
def injective_36():
    """All 6^6 transversals of Z_36 mod 6: are their order-36 coefficients pairwise distinct?"""
    table = power_table(36)
    seen = set()
    count = 0
    for combo in itertools.product(*[range(t, 36, 6) for t in range(6)]):
        count += 1
        v = [0] * len(table[0])
        for j in combo:
            for i, c in enumerate(table[j]):
                v[i] += c
        seen.add(tuple(v))
    return {"transversals": count, "distinct": len(seen)}


# ------------------------------- Lemmas 4 and 6 on the true coefficients
def local_forms(P, Y, triples):
    """For each class t mod 6 of Z_P (P = 2^a 3^b, a, b >= 2): the 2-subsets (and, if asked,
    3-subsets) of the class whose order-P coefficient equals that of the single point Y[t].
    Lemma 6 predicts {Y[t] - L, Y[t] + L} (L = P/6) and {Y[t], w, w + P/2}."""
    table = power_table(P)
    L = P // 6
    pairs = []
    trips = []
    ok = True
    for t in range(6):
        y = Y[t]
        target = table[y]
        pts = list(range(t, P, 6))
        found = [sorted([u, v]) for u, v in itertools.combinations(pts, 2)
                 if vec_add(table[u], table[v]) == target]
        pairs.append(len(found))
        if found != [sorted([(y - L) % P, (y + L) % P])]:
            ok = False
        if triples:
            ft = [sorted([u, v, w]) for u, v, w in itertools.combinations(pts, 3)
                  if vec_add(table[u], table[v], table[w]) == target]
            trips.append(len(ft))
            for s in ft:
                rest = [x for x in s if x != y]
                if len(rest) != 2 or (rest[1] - rest[0]) % P != P // 2:
                    ok = False
    out = {"pairs": pairs, "forms_ok": ok}
    if triples:
        out["triples"] = trips
    return out


# ------------------------------------------------ the configuration factors
def config_factors(r, excess):
    """Fibre classes with k = 2 (n2 of them) or k = 3 (n3), n2 + 2 n3 = excess, the rest k = 1.
    The order-2^a coefficient of B is r^(e-1) Y-hat (n1 - 2 n2 + n3); return the factors."""
    out = []
    for n3 in range(excess // 2 + 1):
        n2 = excess - 2 * n3
        n1 = r - n2 - n3
        out.append(n1 - 2 * n2 + n3)
    return out


# ------------------------------------------------------ which periods stay open
def closed_by_fibercount(p, q, r, a, b):
    """0.9.0: p^(a-2) q^(b-2) < r."""
    return p ** (a - 2) * q ** (b - 2) < r


def closed_by_rigid(p, q, r, a, b):
    """0.10.0 (this module): p^(a-2) q^(b-2) <= r + 2."""
    return p ** (a - 2) * q ** (b - 2) <= r + 2


def closed_by_splitting(p, q, r, a, b):
    """Laba-Londner, arXiv:2407.11374 Cor. 1.5(1) with p1 = r: r > p^(a-1) q^(b-1)."""
    return r > p ** (a - 1) * q ** (b - 1)


def least_open_23(r, rule):
    best = None
    for a in range(3, 20):
        for b in range(3, 14):
            if rule(2, 3, r, a, b) or closed_by_splitting(2, 3, r, a, b):
                continue
            M = 2 ** a * 3 ** b * r * r
            if best is None or M < best[0]:
                best = (M, a, b)
    return best


def table_23(r):
    old = least_open_23(r, closed_by_fibercount)
    new = least_open_23(r, closed_by_rigid)
    return {"old": old[0], "new": new[0], "a": new[1], "b": new[2]}


def open_periods_23(r, limit):
    """Every period 2^a 3^b r^e < limit (a, b >= 3, e >= 2) still open for X_{2,3,r}."""
    out = []
    e = 2
    while r ** e * 216 < limit:
        a = 3
        while 2 ** a * 27 * r ** e < limit:
            b = 3
            while 2 ** a * 3 ** b * r ** e < limit:
                if not (closed_by_rigid(2, 3, r, a, b) or closed_by_splitting(2, 3, r, a, b)):
                    out.append(2 ** a * 3 ** b * r ** e)
                b += 1
            a += 1
        e += 1
    return sorted(out)


def kplus1_23(limit):
    """(r, a, b) with K = 2^(a-2) 3^(b-2) = r + 1 <= limit, r prime >= 17: the exponent pairs
    newly settled for X_{2,3,r} (K = r + 2 is impossible here: K is even, r odd)."""
    out = []
    for i in range(1, 12):
        for j in range(1, 8):
            K = 2 ** i * 3 ** j
            if K <= limit and K - 1 >= 17 and is_prime(K - 1):
                out.append([K - 1, i + 2, j + 2])
    return sorted(out)


# ------------------------------------------------------------------- report
def compute():
    pairs = {str(n): pair_solutions(n) for n in PQ_LIST}
    trip = {n: triple_solutions(n) for n in PQ_LIST}
    triples = {str(n): len(v) for n, v in trip.items()}
    single = {"%d,%d,%d" % c: single_position(*c) for c in SINGLE_CASES}
    product = {"%d,%d" % c: product_nonvanishing(*c) for c in PRODUCT_CASES}
    inj = injective_36()
    Y = [0, 1, 2, 3, 4, 5]
    local216 = local_forms(216, Y, True)
    local648 = local_forms(648, Y, False)
    primes = [r for r in range(5, 200) if is_prime(r)]
    factors_ok = all(f != 0 for r in primes for x in (1, 2) for f in config_factors(r, x))
    table = {str(r): table_23(r) for r in TABLE_PRIMES}
    summary = {
        "pairs_only_pq6": pairs["6"] == [[1, 5]] and all(pairs[str(n)] == [] for n in PQ_LIST if n != 6),
        "triples_only_even": all(triple_form_ok(n, v) for n, v in trip.items()),
        "single_position_lemma": all(v["pass"] == v["positions"] and v["all_single"]
                                     for v in single.values()),
        "product_never_vanishes": all(v["vanish"] == 0 for v in product.values()),
        "transversal_injective_36": inj["distinct"] == inj["transversals"] == 6 ** 6,
        "local_forms_ok": local216["forms_ok"] and local648["forms_ok"],
        "config_factors_nonzero": factors_ok,
        "closes_187272": closed_by_rigid(2, 3, 17, 3, 4),
        "closes_457056": closed_by_rigid(2, 3, 23, 5, 3),
        "least_open_17": table["17"]["new"],
        "least_open_23": table["23"]["new"],
    }
    return {
        "version": VERSION,
        "pairs": pairs,
        "triples": triples,
        "single_position": single,
        "product_nonvanishing": product,
        "injective_36": inj,
        "local_216": local216,
        "local_648": local648,
        "config_factors_17": {"1": config_factors(17, 1), "2": config_factors(17, 2)},
        "least_open_23": table,
        "open_17_below_1e6": open_periods_23(17, 10 ** 6),
        "kplus1_23": kplus1_23(1000),
        "summary": summary,
    }


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="out")
    args = ap.parse_args(argv)
    os.makedirs(args.out_dir, exist_ok=True)
    doc = compute()
    with open(os.path.join(args.out_dir, "rigidfibre_full.json"), "w") as f:
        json.dump(doc, f, indent=1)
    print(json.dumps(doc["summary"], indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())

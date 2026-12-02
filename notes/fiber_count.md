# The open route of the Tan–Zhang Apéry tiles, closed at small exponents

vuza-canons 0.9.0, 2026-12-02. Made by MV2 of Munim, Inc., with AI agents. Text CC BY 4.0, code Apache-2.0.
**Not yet checked by a human expert.** `fibercount.py` re-checks the finite inputs exactly, and
`test_fibercount.py` asserts that it reproduces `fibercount.json`.

## Summary

0.8.0 (`notes/apery_lifts.md`) proved T2 for every tiling by a lift of Tan and Zhang's standard tile
X_{p,q,r} under three counting conditions C1–C3. Where C3 fails, it left one route open: Φ_{p^α q^β} | A with
α, β ≥ 3. For X_{2,3,r} this happens for every prime r ≥ 17, and the least unsettled period was
2³·3³·17² = 62424.

**Theorem.** Let C1 and C2 hold, let M = p^a q^b r^e (other primes are removed by the 0.8.0 Step 0 reduction),
let A be a lift of X_{p,q,r} to ℤ_M and A ⊕ B = ℤ_M. If

  p^{a−2} q^{b−2} < r,

then Φ_{p^α q^β} | B for all 3 ≤ α ≤ a, 3 ≤ β ≤ b. Hence A and B satisfy T2.

**Consequences.**
- Period 62424 is settled for X_{2,3,17} (2·3 = 6 < 17), and so is 2⁴·3³·17^e (12 < 17).
- For X_{2,3,r}, the route stays open only at periods 2^a 3^b r^e with a, b ≥ 3, e ≥ 2 and
  2^{a−2}3^{b−2} > r. The least such period is 187272 = 2³·3⁴·17² for r = 17, and 311904 for r = 19
  (table below).
- The theorem strictly contains the case of Łaba–Londner's splitting theorem
  ([arXiv:2407.11374](https://arxiv.org/abs/2407.11374), Cor. 1.5(1)) that applies here. With p₁ = r, that
  theorem needs r > p^{a−1}q^{b−1}, which is pq times more than our r > p^{a−2}q^{b−2}. It covers every
  tiling at those periods, while ours covers only lifts of X.
- A counterexample that uses this route would be very rigid. Every fibre B_z (below) must be nonempty and hold
  a multiple of pq points. At 187272, for example, every one of the 289 fibres over ℤ_{289} holds exactly
  6 points, except one class of 17 fibres that hold 12.

## Notation

Write P = p^a q^b and identify ℤ_M = ℤ_P × ℤ_{r^e} by the Chinese remainder theorem. A character of ℤ_M is a pair
(ξ, η), and its order is ord ξ · ord η. Φ_N | B iff B̂ vanishes at every character of order N. For z ∈ ℤ_{r^e}
let B_z = {y ∈ ℤ_P : (y, z) ∈ B} be the fibre over z, and s(z) = |B_z|.

From 0.8.0 we use:
- **(T1)** S_A = {p², q², r}, so Φ_{r^γ} | B for 2 ≤ γ ≤ e.
- **(Step 1, γ ≥ 2)** For α, β ∈ {0, 1} ∪ [3, ∞) and γ ≥ 2, Φ_{p^α q^β r^γ} never divides a lift.
- **(Step 2)** Under C1 and C2, the fold of B to ℤ_{pqr} is B_{pqr}(x) = w(x mod r): its count does not depend
  on x mod pq. (Equivalently, Φ_p, Φ_q, Φ_pq, Φ_pr, Φ_qr and Φ_pqr all divide B.)

## Lemma 1 (new): Φ_{p^α q^β r} never divides a lift

Let α, β ≥ 3 and N = p^α q^β r. Apply (R1) of 0.8.0: split by p (α − 1 times) and by q (β − 1 times). Then
Σ_{a∈A} ζ_N^a = 0 iff for every class z mod p^{α−1}q^{β−1} the sum Σ_{a≡z} ζ_{pqr}^{(a−z)/(p^{α−1}q^{β−1})} is 0.

Because α − 1, β − 1 ≥ 2, each such class lies inside one class of A mod p²q², that is, of X mod p²q². By the
two counts of 0.8.0, that class consists of the points Kj + s, one for each s ∈ Ap in a fixed cell (u, t). So it
has at most N(u, t) < r points (Ap has r elements and at least two nonempty cells, since 0 and p lie in
different cells), and their residues mod r are pairwise distinct (a ≡ s mod r, and Apéry elements are distinct
mod r). The exponent u_a = (a − z)/(p^{α−1}q^{β−1}) then has pairwise distinct residues mod r as well.

Write ζ_{pqr}^{u} = ε_u ζ_r^{c_u} with ε_u ∈ μ_{pq} and c_u ≡ (unit)·u mod r. Since ℚ(ζ_r) and ℚ(ζ_{pq}) are
linearly disjoint, a sum Σ_c β_c ζ_r^c with β_c ∈ ℚ(ζ_{pq}) vanishes iff all r coefficients β_c are equal (lemma
(L) of 0.8.0). Here each β_c is 0 or a single root of unity, and fewer than r of them are nonzero. So a
nonempty class never sums to 0, and Φ_N ∤ A. ∎

## Proof of the theorem

Fix N₀ = p^α q^β with 3 ≤ α ≤ a, 3 ≤ β ≤ b, and a character ξ of ℤ_P of order N₀. Put
F(z) = Σ_{y∈B_z} ξ(y). Its Fourier transform over ℤ_{r^e} is F̂(η) = B̂(ξ, η).

1. **F is constant.** For η ≠ 0 of order r^γ, the character (ξ, η) has order N₀ r^γ. For γ = 1, Lemma 1 gives
   Φ_{N₀r} ∤ A. For γ ≥ 2, Step 1 gives Φ_{N₀r^γ} ∤ A. In a tiling, every Φ_d with 1 < d | M divides A or B,
   so B̂(ξ, η) = 0. Only F̂(0) survives, so F(z) = B̂(ξ, 0)/r^e for every z.
2. **Fibre sizes are r-periodic.** ŝ(η) = B̂(0, η), which vanishes when ord η = r^γ, γ ≥ 2, by (T1). So
   s(z) = σ(z mod r).
3. **pq divides every σ(d).** Fold B to ℤ_{pq} × ℤ_r. By Step 2, the number of points over (t, d) is w(d) for
   every t. Summing over t gives pq·w(d) = Σ_{z≡d (r)} s(z) = r^{e−1}σ(d), and gcd(pq, r) = 1.
4. **Total.** Σ_{d∈ℤ_r} r^{e−1}σ(d) = |B| = pq·p^{a−2}q^{b−2}r^{e−1}, so Σ_d σ(d) = p^{a−1}q^{b−1}.
5. **An empty fibre.** By 3 and 4, at most p^{a−2}q^{b−2} residues d have σ(d) > 0. If p^{a−2}q^{b−2} < r,
   some d has σ(d) = 0. Then the r^{e−1} fibres over z ≡ d are empty, so F(z) = 0 there. Since F is constant,
   B̂(ξ, 0) = 0.

This holds for every ξ of order N₀, so Φ_{N₀} | B. Every other route for T2 on B's side is closed by 0.8.0
(Steps 1–2), and T2 for A is inherited from X. ∎

If instead p^{a−2}q^{b−2} > r (equality is impossible, since r is prime and the left side is a composite
number), steps 1–4 still give the rigid structure stated in the summary: if Φ_{N₀} ∤ B, then F is a nonzero
constant, every fibre is nonempty, and σ(d) ≥ pq for every d.

## Periods still open for X_{2,3,r}

| r | least open period, 0.8.0 | least open period now | (a, b) |
|---|---|---|---|
| 17 | 62424 | 187272 | (3, 4) |
| 19 | 77976 | 311904 | (5, 3) |
| 23 | 114264 | 457056 | (5, 3) |
| 29 | 181656 | 1089936 | (4, 4) |
| 31 | 207576 | 1245456 | (4, 4) |
| 37 | 295704* | 2365632 | (6, 3) |

\* For r ≥ 37, Łaba–Londner's splitting theorem already covers 2³3³r², so 0.8.0's "least open" was too
cautious there. Below 10⁶, the open periods for r = 17 are 187272, 249696, 374544, 499392, 561816, 749088
and 998784 (`fibercount.json`).

## What the code checks

- For the seven tiles of 0.8.0: every class mod p²q² has pairwise distinct residues mod r and fewer than r
  points. These are the only inputs to Lemma 1.
- For X_{2,3,17} at M = 62424 and X_{2,3,19} at M = 77976: random lifts that **use** the open route (Φ₂₁₆ | A,
  built class by class from rotated 2- and 3-cycles) never have Φ_{216r} or Φ_{216r²}, by exact division by
  the cyclotomic polynomial. They tile with the standard complement and with a second complement. That
  complement's fibre sizes are r-periodic, divisible by 6, and sum to 36 over one period.
- The table above, and that the conditions of the theorem and of Łaba–Londner Cor. 1.5(1) are evaluated as
  stated.

The checks test the inputs and the bookkeeping. The theorem itself rests on the hand proof above.

## Prior work

- H. Tan, Y. Zhang, arXiv:2609.06677: the tiles. Their Theorem 7.4 treats one multiscale periodic set.
- I. Łaba, I. Londner, arXiv:2106.14042 (Thm 6.1, Cor. 6.2): the reduction to {p, q, r}-smooth periods and to
  r | k. arXiv:2407.11374 (Thm 1.2, Cor. 1.5): T2 for **all** tilings of period p₁^{n₁}p₂^{n₂}p₃^{n₃} with
  p₁ > p₂^{n₂−1}p₃^{n₃−1}. For our periods, this needs r > p^{a−1}q^{b−1}. We need only r > p^{a−2}q^{b−2},
  but only for lifts of X.
- G. Kiss, C. Marshall, M. Matolcsi, G. Somlai, arXiv:2611.13593: weak complements failing T2, and T2 for the
  fixed tile S180 at every period. Lifts are not covered.
- New here: Lemma 1, the fibre-count theorem, the settlement of 62424 and the other periods with
  p^{a−2}q^{b−2} < r, and the rigid structure any counterexample on this route must have.

## Limits

This is a hand proof with machine-checked inputs, and it has not been refereed. It covers lifts of the standard
tiles (L = r, h = 1) that satisfy C1 and C2, which includes every X_{2,3,r}. It does not cover the C1/C2-failure
routes of other triples, the multiscale tiles, or any other tile. An open period is not a counterexample.

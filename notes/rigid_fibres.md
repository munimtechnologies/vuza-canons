# The rigid case of the open route: one transversal, and why it cannot sum to zero

vuza-canons 0.10.0, 2026-12-02. Made by MV2 of Munim, Inc., with AI agents. Text CC BY 4.0, code Apache-2.0.
**Not yet checked by a human expert.** `rigidfibre.py` checks the finite facts below exactly, and
`test_rigidfibre.py` asserts that it reproduces `rigidfibre.json`.

## Summary

0.9.0 (`notes/fiber_count.md`) closed the last open route for lifts of Tan and Zhang's standard tiles
X_{p,q,r} whenever K := p^{a−2}q^{b−2} < r, at periods M = p^a q^b r^e. Above that, a counterexample on this
route would have to be rigid: every fibre of the complement B over ℤ_{r^e} is nonempty, holds the same number
k of points in each class mod pq, and carries the same nonzero Fourier coefficient. At 187272 = 2³·3⁴·17² this
meant 16 residue classes of fibres with 6 points and one class with 12.

**Theorem.** Let C1 and C2 hold, let M = p^a q^b r^e with a, b ≥ 3, let A be a lift of X_{p,q,r} to ℤ_M and
A ⊕ B = ℤ_M. If

  p^{a−2} q^{b−2} ≤ r + 2,

then Φ_{p^α q^β} | B for all 3 ≤ α ≤ a, 3 ≤ β ≤ b. Hence A and B satisfy T2.

**Consequences for p = 2, q = 3.** K = 2^{a−2}3^{b−2} is even and r is odd, so the new cases are K = r + 1.
- **187272 is settled** (K = 18 = 17 + 1), and with it every period 2³·3⁴·17^e. The least period still open for
  X_{2,3,17} is now **249696 = 2⁵·3³·17²**. Below 10⁶, six periods remain open for r = 17: 249696, 374544,
  499392, 561816, 749088, 998784.
- For r = 23 the least open period moves from 457056 to **685584 = 2⁴·3⁴·23²**.
- In total, the theorem settles the exponent pair with K = r + 1 for each of r = 17, 23, 47, 53, 71, 107, 191, 383,
  431, 647, 863, 971 (K ≤ 1000, `rigidfibre.json`), at every e.

The proof has three new lemmas about the rigid case, and they hold for every K < 2r:
- all fibres with one point per class mod pq are **the same set** Y;
- Y is a **product**: one point per class mod p in ℤ_{p^a}, times one point per class mod q in ℤ_{q^b};
- a fibre with two points per class exists only for pq = 6 and is then (Y − L) ∪ (Y + L); a fibre with three
  points per class exists only for p = 2 and is then Y ∪ W ∪ (W + P/2).

## Notation

As in 0.9.0: P = p^a q^b, ℤ_M = ℤ_P × ℤ_{r^e} (CRT), B_z = {y ∈ ℤ_P : (y, z) ∈ B}. Put L = P/(pq) = p^{a−1}q^{b−1}
and write each y ∈ ℤ_P as y = c + L m with 0 ≤ c < L and m ∈ ℤ_pq. The **column** c is {c + L m : m ∈ ℤ_pq}.
Since a, b ≥ 2, pq | L, so every column lies in one residue class mod pq.

Facts used from 0.8.0 and 0.9.0:
- (T1) S_A = {p², q², r}. So Φ_s | B for every prime power s | M except p², q², r.
- (Step 1) For α, β ∈ {0, 1} ∪ [3, ∞) and γ ≥ 2, Φ_{p^α q^β r^γ} never divides a lift.
- (Step 2) Under C1 and C2, Φ_p, Φ_q, Φ_pq, Φ_pr, Φ_qr, Φ_pqr all divide B.
- (Lemma 1) For α, β ≥ 3, Φ_{p^α q^β r} never divides a lift.
- (Rigid case) If Φ_{p^α q^β} ∤ B for some 3 ≤ α ≤ a, 3 ≤ β ≤ b, then every fibre is nonempty, |B_z| = pq·k(z mod r)
  with k_d ≥ 1, and Σ_{d ∈ ℤ_r} k_d = K.

In a tiling, every Φ_d with 1 < d | M divides A or B. For a character ξ of ℤ_P write F_ξ(z) = Σ_{y ∈ B_z} ξ(y);
its Fourier transform over ℤ_{r^e} is B̂(ξ, ·).

## Lemma 2: every fibre is equidistributed mod pq

Let ξ have order p, q or pq. B̂(ξ, 0) = 0 by (T1) and (Step 2). For η of order r it is 0 by (Step 2) (orders pr, qr,
pqr), and for η of order r^γ, γ ≥ 2, by (Step 1). So F_ξ ≡ 0: each fibre's counting function on ℤ_pq has no
nontrivial Fourier coefficient, so it is constant. A fibre with pq·k points has exactly k in each class mod pq.

## Lemma 3: the column sums are the same on every fibre

Let ξ have order P, and put ζ = ξ(1), ω = ζ^L, a primitive pq-th root of unity. For η ≠ 0 of order r^γ, the
character (ξ, η) has order P r^γ, which never divides a lift (Lemma 1 for γ = 1, Step 1 for γ ≥ 2). So it divides B,
and F_ξ(z) is the same for all z. Now ζ^{c + Lm} = ζ^c ω^m. Since Φ_P(x) = Φ_pq(x^L), ζ has degree L over ℚ(ω),
so 1, ζ, …, ζ^{L−1} is a basis of ℚ(ζ) over ℚ(ω). Hence the column sums

  S_c(z) = Σ_{y ∈ B_z, y ≡ c (mod L)} ω^{(y − c)/L} ∈ ℤ[ω]

do not depend on z.

## Lemma 4: one transversal

Suppose some residue d has k_d = 1. Fix a fibre Y = B_z over it. Y has one point in each class mod pq, so it has
at most one point in each column, and S_c is either 0 or the single root ω^m that names the point. By Lemma 3,
every fibre with k = 1 has the same column sums, so it **equals Y**. Write y_t for the point of Y in class t mod pq,
and c_t for its column.

(`rigidfibre.py` checks the smallest instance by brute force: the 6⁶ = 46656 transversals of ℤ_36 mod 6 have
46656 different order-36 coefficients.)

## Lemma 5: Y is a product

Let ξ have order p^a (so Φ_{p^a} | B by T1, since a ≥ 3) and put ε = ξ(L), a primitive p-th root of unity. Then
F_ξ(z) = Σ_c ξ(c) g_{z,c}(ε), where g_{z,c}(x) = Σ x^m over the points of B_z in column c. By Lemma 3,
g_{z,c} − g_{Y,c} vanishes at ω, so it equals Φ_pq(x)·u(x) for an integer polynomial u. Now
Φ_pq(x) Φ_q(x) = Φ_q(x^p), so Φ_pq(ε) = q / Φ_q(ε), and Φ_q(ε) = (ε^q − 1)/(ε − 1) is a unit in ℤ[ε]. Hence

  F_ξ(z) ≡ Ŷ(ξ)  (mod q ℤ[ξ(1)])  for every z,

and 0 = B̂(ξ, 0) = Σ_z F_ξ(z) ≡ r^e Ŷ(ξ). As r is invertible mod q, **Ŷ(ξ) ∈ q ℤ[ζ_{p^a}]**.

Write Ŷ(ξ) = Σ_j n_j ζ^j with n_j the number of points of Y that are ≡ j mod p^a. The powers ζ^i, i < p^{a−1}, are a
basis of ℤ[ζ] over ℤ[ζ^{p^{a−1}}], and ζ^{p^{a−1}}, …, ζ^{(p−1)p^{a−1}} is a ℤ-basis of the latter. So q divides
Ŷ(ξ) iff, for each i, the p counts n_{i + p^{a−1}s} (s ∈ ℤ_p) are congruent mod q. Fix a class ρ mod p; it holds
exactly q points of Y and contains whole fibres i. If a fibre's counts are ≡ c_i mod q with 0 ≤ c_i < q, its total
is p c_i + q t_i with t_i ≥ 0. Summing, p Σ c_i + q Σ t_i = q, so q | Σ c_i, while Σ c_i ≤ q/p < q. So every c_i = 0,
every count is a multiple of q, and **all q points of class ρ are congruent mod p^a**. The same argument with
Φ_{q^b} gives: the p points of Y in each class mod q are congruent mod q^b.

So y_t mod p^a depends only on t mod p, and y_t mod q^b only on t mod q: Y = CRT(E × T) with E ⊂ ℤ_{p^a} one point
per class mod p and T ⊂ ℤ_{q^b} one point per class mod q. In particular, for ξ of order p^α with 2 ≤ α ≤ a,
Ŷ(ξ) = q Σ_{e ∈ E} ξ(e) ≠ 0: by the same basis argument, a sum of p roots of unity of order p^α, one per class mod
p, vanishes only if the counts in each fibre mod p^{α−1} are constant, and each such fibre holds one point.

(`rigidfibre.py` checks both steps exhaustively for seven small (prime, count, exponent) cases and six product
families, e.g. all 19683 transversals of ℤ_81 mod 3 at orders 9, 27 and 81.)

## Lemma 6: fibres with two or three points per class

Let a fibre f have k points in class t mod pq. By Lemmas 3 and 4, the column c_t of f has sum ω^{m_t} and every
other column in class t has sum 0. Elementary facts about roots of unity: two sum to 0 only if antipodal; three sum
to 0 only as a rotated triangle {u, uω₃, uω₃²}; four sum to 0 only as two antipodal pairs (if u₁ + u₂ = w ≠ 0,
the pair {u₁, u₂} is determined by w, so {u₁, u₂} = {−u₃, −u₄}).

- **k = 2.** Two points in different columns give two nonzero column sums, but only c_t may be nonzero. Two
  points in one column c ≠ c_t leave column c_t empty. So both lie in c_t and ω^{m₁} + ω^{m₂} = ω^{m_t}, that is,
  ω^{m₁ − m_t} + ω^{m₂ − m_t} − 1 = 0. By the triangle fact, ω^{m_i − m_t} = e^{±iπ/3}, which is a pq-th root of
  unity only if 6 | pq. So **pq = 6** and the points are y_t ± L: f = (Y − L) ∪ (Y + L).
- **k = 3.** The same exclusions leave two shapes: y_t plus an antipodal pair in another column, or three points in
  c_t with ω^{x} + ω^{y} + ω^{w} − 1 = 0; by the four-term fact one of them is y_t itself and the other two are
  antipodal. Antipodal pq-th roots exist only for even pq. So **p = 2** and f = Y ∪ W ∪ (W + P/2), W a transversal
  mod pq.

(`rigidfibre.py` solves both equations exhaustively for pq ∈ {6, 10, 14, 15, 21, 22, 26, 33, 35}, and checks the
forms on the true cyclotomic coefficients: at P = 216, in each class mod 6 exactly one pair and 17 triples match a
point, all of the predicted shape; at P = 648 exactly one pair.)

## Proof of the theorem

K < r is 0.9.0, and K = r is impossible (K is divisible by p and q). Let K ∈ {r + 1, r + 2} and suppose the route is
used. Then Σ_d (k_d − 1) ∈ {1, 2}, so at most two classes have k_d > 1, and some class has k_d = 1 (r ≥ 5): Y exists.
The possible profiles are: one class with k = 2; two classes with k = 2; one class with k = 3.

If p is odd, Lemma 6 rules all three out. If p = 2 and q > 3, only "one class with k = 3" survives. Take ξ of order
2^a. Then ξ(L) = ξ(−L) = −1 and ξ(P/2) = −1, so a k = 1 fibre contributes Ŷ(ξ), a k = 2 fibre Ŷ(ξ)(ξ(L) + ξ(−L))
= −2Ŷ(ξ), and a k = 3 fibre Ŷ(ξ) + Ŵ(ξ)(1 + ξ(P/2)) = Ŷ(ξ). Summing over all r^e fibres,

  B̂(ξ, 0) = r^{e−1} Ŷ(ξ) (n₁ − 2n₂ + n₃),

where n_k counts residues with that k. The three profiles give r − 3, r − 6 and r, none of which is 0 for a prime
r ≥ 5. By Lemma 5, Ŷ(ξ) ≠ 0. So B̂(ξ, 0) ≠ 0, which contradicts Φ_{2^a} | B. ∎

## What is still open, and what the lemmas say there

For p = 2, q = 3, the route stays open only when K = 2^{a−2}3^{b−2} ≥ r + 3. When K < 2r, Lemmas 4–6 still apply:
in a counterexample, at least 2r − K residue classes have fibres that all equal one product transversal Y, and
every other fibre has the same order-P column sums as Y. The first profile we cannot yet exclude has a class with
k = 4. Such fibres may contain 3-cycles {w, w + P/3, w + 2P/3}, which shift the order-2^a coefficient by multiples of 3.
At 249696 (K = 24, r = 17), any profile has at least 10 residue classes of Y-fibres.
Closing k = 4 and beyond needs a new idea. One candidate is a joint use of the order-2^a and order-3^b
coefficients together with nonnegativity.

## Prior work

- H. Tan, Y. Zhang, arXiv:2609.06677: the tiles.
- I. Łaba, I. Londner, arXiv:2407.11374, Cor. 1.5: T2 for all tilings with r > p^{a−1}q^{b−1}. It does not reach
  these periods (for 187272 it would need 17 > 108).
- G. Kiss, C. Marshall, M. Matolcsi, G. Somlai, arXiv:2611.13593: the fixed tile S180 at every period.
- vuza-canons 0.8.0 and 0.9.0 (this repository): conditions C1–C3, Lemma 1, the fibre-count theorem.
- A search on 2 December 2026 (arXiv, Google Scholar, the web) found no other treatment of lifts of these tiles.
  The new preprint arXiv:2611.22849 is about tiles of prime-power size, so it does not apply here.

## Limits

This is a hand proof with machine-checked finite inputs, and no referee has checked it. It covers lifts of the
standard Tan–Zhang tiles under C1 and C2, and it closes only the cases K ≤ r + 2. It says nothing about other tiles.

# The joint 2-adic and 3-adic count: the rigid case is impossible below K = 2r

vuza-canons 0.11.0, 2026-12-02. Made by MV2 of Munim, Inc., with AI agents. Text CC BY 4.0, code Apache-2.0.
**Not yet checked by a human expert.** `jointcount.py` checks the finite facts below exactly, and
`test_jointcount.py` asserts that it reproduces `jointcount.json`.

## Summary

0.10.0 (`notes/rigid_fibres.md`) showed that a counterexample on the last open route for lifts of Tan and
Zhang's tile X_{2,3,r} must be rigid, and closed the route when K := 2^{a−2}3^{b−2} ≤ r + 2. It used only the
order-2^a coefficient. This note uses the order-2^a and order-3^b coefficients **together**. Both must vanish
on B, and relative to the transversal Y each class of each fibre pays for any deviation with extra points. One
linear combination of the two deficits costs at least one extra point per unit, so the total runs out.

**Theorem.** Let A be a lift of X_{2,3,r} (r ≥ 5 prime) to ℤ_M, M = 2^a 3^b r^e with a, b ≥ 3, and A ⊕ B = ℤ_M.
If

  2^{a−2} 3^{b−2} < 2r,

then Φ_{2^α 3^β} | B for all 3 ≤ α ≤ a, 3 ≤ β ≤ b. Hence A and B satisfy T2.

This doubles the 0.9.0 threshold (K < r) and replaces the 0.10.0 one (K ≤ r + 2).

**Consequences** (`jointcount.json`):
- Ten periods below 2·10⁶ that were open after 0.10.0 are settled: 249696, 311904, 467856, 685584, 1089936,
  1245456, 1453248, 1634904, 1660608, 1868184 (r = 17, 19, 19, 23, 29, 31, 29, 29, 31, 31).
- The least open period of the whole family X_{2,3,r} is now **374544 = 2⁴·3⁴·17²** (K = 36 > 34 = 2r).
  For r = 17 the open periods below 10⁶ are 374544, 499392, 561816, 749088 and 998784.
- Least open period per prime: r = 19: 623808; r = 23: 914112; r = 29: 2179872; r = 31: 2490912;
  r = 37: 4731264.

## Setting and facts used

Notation as in 0.9.0 and 0.10.0: P = 2^a 3^b, ℤ_M = ℤ_P × ℤ_{r^e}, fibres B_z ⊂ ℤ_P (z ∈ ℤ_{r^e}),
L = P/6 = 2^{a−1}3^{b−1}, columns {c + Lm : m ∈ ℤ_6} (0 ≤ c < L), each inside one class t mod 6. ω = e^{2πi/6}.

If the route is used, 0.9.0 gives the rigid case: every fibre holds k_z = k(z mod r) ≥ 1 points in each class
mod 6, and Σ_{d∈ℤ_r} k_d = K. From 0.10.0:
- (Lemma 3) the column sums σ_c = Σ_{y ∈ B_z, y ≡ c (L)} ω^{(y−c)/L} do not depend on z;
- (Lemma 4) if some k_d = 1, all fibres with k = 1 are one set Y; it has one point y_t in each class t mod 6,
  y_t = c_t + L m_t, so σ_{c_t} = ω^{m_t} and σ_c = 0 for every other column;
- (Lemma 5) the three even points of Y are congruent mod 2^a (call the residue e₀), the three odd ones too (e₁),
  and the two points of Y in each class mod 3 are congruent mod 3^b (τ₀, τ₁, τ₂).
- (T1) Φ_{2^a} | B and Φ_{3^b} | B, since S_A = {4, 9, r} and a, b ≥ 3.

If K < 2r then Σ_d (k_d − 1) = K − r < r, so some k_d = 1 and Y exists.

## Step 1: the shapes a class can take

Fix a fibre and a class t, with k points in it. Column c_t has a subset S ⊂ ℤ_6 of positions with
Σ_{m∈S} ω^m = ω^{m_t}; every other column of class t has a subset with ω-sum 0. Exhaustively (μ = m_t):
- sum ω^μ: {μ}, {μ ± 1}, {μ} ∪ {μ+1, μ+4}, {μ} ∪ {μ+2, μ+5}, {μ, μ+1, μ+3, μ+5}, ℤ_6 \ {μ+3};
- sum 0: ∅, three antipodal pairs, two triangles {s, s+2, s+4}, three unions of two pairs, ℤ_6.

## Step 2: the two vanishing coefficients

**Order 2^a.** Let ξ have order 2^a and h = 2^{a−1}. Since L ≡ h (mod 2^a), the point c + Lm lies at
π(c) + mh mod 2^a. Σ_z F_ξ(z) = B̂(ξ, 0) = 0, and a sum Σ_j N(j) ζ_{2^a}^j vanishes iff N(j) = N(j + h) for all j.
Apply this at j = e₀, where only even classes can contribute:

  Σ_z Σ_{t even} ρ₂(z, t) = 0,  ρ₂(z, t) = #{points of class t at e₀} − #{at e₀ + h}.

For Y, ρ₂ = 1 for each class. Put Δ₂(z, t) = 1 − ρ₂(z, t). Then Σ_{z, t even} Δ₂ = 3r^e, the same for odd
classes at e₁, and **Σ_{z,t} Δ₂ = 6r^e**.

**Order 3^b.** Let χ have order 3^b and H = 3^{b−1}. Then L ≡ 2^{a−1}H (mod 3^b), so the points of a column
move inside one coset j + {0, H, 2H}. A sum Σ_j N(j) ζ_{3^b}^j vanishes iff N is constant on every such coset,
so in particular N(τ) − (N(τ+H) + N(τ+2H))/2 = 0. At τ = τ_i only the two classes t ≡ i (mod 3) contribute:

  Σ_z Σ_{t ≡ i (3)} ρ₃(z, t) = 0,  ρ₃ = n(τ_i) − (n(τ_i + H) + n(τ_i + 2H))/2 over the points of class t.

For Y, ρ₃ = 1 per class. Put Δ₃ = 1 − ρ₃. Summing over i, **Σ_{z,t} Δ₃ = 6r^e**.

## Step 3: the key inequality

**Claim.** For every fibre z and class t, 2Δ₃(z, t) − Δ₂(z, t) ≤ k_z − 1.

Both sides add up over the columns of class t if the "1" of Δ₂ and Δ₃ and the "−1" on the right go to column
c_t. So it suffices to check each column. Relative to y_t, the point c_t + L(m_t + x) contributes (−1)^x to ρ₂
and 1 (x ≡ 0 mod 3) or −1/2 (otherwise) to ρ₃. A zero-sum column contributes ±(−1)^m or 0 to ρ₂ (depending on
whether c ≡ e, e + h or neither mod 2^a), and to ρ₃ it contributes, per point, 1 or −1/2 according to its
place in τ's coset, or 0 if the column lies in another coset.

| column c_t (μ = 0) | points | Δ₂ | Δ₃ | 2Δ₃ − Δ₂ | extra points |
|---|---|---|---|---|---|
| {0} | 1 | 0 | 0 | 0 | 0 |
| {1, 5} | 2 | 3 | 2 | 1 | 1 |
| {0, 1, 4} or {0, 2, 5} | 3 | 0 | 1 | 2 | 2 |
| {0, 1, 3, 5} | 4 | 3 | 0 | −3 | 3 |
| {0, 1, 2, 4, 5} | 5 | 0 | 2 | 4 | 4 |

| other column (zero sum) | points | largest 2Δ₃ − Δ₂ over all placements |
|---|---|---|
| antipodal pair | 2 | 2 |
| triangle | 3 | 3 |
| two pairs | 4 | 4 |
| all six | 6 | 0 |

Every row satisfies the claim. `jointcount.py` checks this table exhaustively in the local model (all subsets of
ℤ_6, every sign and every coset placement), and again on the true residues mod 2^a and 3^b at
P = 216, 648 and 1296: for every class, every choice of reference point y_t and every column (12096, 114048 and
461376 column checks), with no violation, and with column c_t matching the local model exactly.

The weights are forced. With w₂Δ₂ + w₃Δ₃ ≤ extra and w₂ + w₃ = 1, the column {μ ± 1} needs w₂ ≤ −1 and a
triangle whose three points sit at e₀ (Δ₂ = −3, three extra points) needs w₂ ≥ −1.

## Step 4: proof of the theorem

Suppose Φ_{2^α3^β} ∤ B for some 3 ≤ α ≤ a, 3 ≤ β ≤ b. Then we are in the rigid case, and since K < 2r, Y exists.
Sum the claim over all r^e fibres and 6 classes. The left side is 2·6r^e − 6r^e = 6r^e. The right side is
6 Σ_z (k_z − 1) = 6 r^{e−1}(K − r). So r ≤ K − r, that is K ≥ 2r, a contradiction. ∎

## What is left

For X_{2,3,r} the route is open only when K > 2r (K = 2r is impossible). Then a profile with no k = 1 fibre is
possible (at 374544: r = 17, K = 36, e.g. fifteen residues with k = 2 and two with k = 3), and Y need not exist.
When Y does exist, the count above leaves a slack of 6r^{e−1}(K − 2r) points, which is small at 374544. Two
next steps: (i) the same count with a k = 2 fibre as the reference when no Y exists; (ii) using the other
folded coefficients, which the inequality above ignores (columns that land outside e₀, e₁, τ₀, τ₁, τ₂ still
have to cancel).

## Prior work

- H. Tan, Y. Zhang, arXiv:2609.06677: the tiles.
- I. Łaba, I. Londner, arXiv:2407.11374, Cor. 1.5: T2 for all tilings with r > 2^{a−1}3^{b−1} = 6K. Our
  condition K < 2r reaches twelve times further, but only for lifts of X.
- G. Kiss, C. Marshall, M. Matolcsi, G. Somlai, arXiv:2611.13593: the fixed tile S180 at every period.
- vuza-canons 0.9.0 and 0.10.0 (this repository): the rigid case and Lemmas 1–5.
- A search on 2 December 2026 (web, arXiv, Google Scholar) found no other work on lifts of these tiles and no
  new December preprint on T2.

## Limits

This is a hand proof with machine-checked finite inputs, and no referee has checked it. It depends on Lemmas 3–5
of 0.10.0, which are also unrefereed. It covers lifts of the standard tiles X_{2,3,r} only. An open period is not
a counterexample.

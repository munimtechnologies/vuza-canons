# vuza-canons

Exhaustive enumeration of rhythmic tiling canons (Vuza canons) and a systematic test of the
**Coven–Meyerowitz T2 conjecture**. Also renders canons as audio.

Made by MV2 of Munim, Inc., with AI agents. Licensed under Apache-2.0 (notes and results files: CC BY 4.0). Version 0.11.0.

## The question

A *rhythmic canon* of period N is a tiling Z_N = S ⊕ R. The voices enter at the offsets in S, each
voice plays the rhythm R, and together they strike every pulse of the cycle exactly once. Dan Tudor Vuza
(1991) found canons in which **neither** rhythm repeats itself (*Vuza canons*). They exist only for
special periods: 72, 108, 120, 144, 168, 180, …

The same objects are central to an open problem in mathematics. Coven and Meyerowitz (1999) gave two
conditions on the cyclotomic factors of a finite set of integers, T1 and T2, and proved:
- T1 and T2 together imply that the set tiles the integers;
- T1 is necessary for tiling;
- T2 is necessary when the size of the set has at most two prime factors.

**Whether T2 is always necessary is open.** Łaba and Londner call it the main open question in the
theory of integer tilings. Amiot showed that any counterexample can be collapsed to a **Vuza canon** that
fails T2, so Vuza canons are where a counterexample would have to show up.

## New in 0.11.0: the joint 2-adic / 3-adic count (`jointcount.py`, `notes/joint_count.md`)

0.10.0 closed the last open route for lifts of X_{2,3,r} when K = 2^{a−2}3^{b−2} ≤ r + 2, using the order-2^a
coefficient alone. 0.11.0 uses the order-2^a and order-3^b coefficients together.

- Relative to the product transversal Y, each class t of each fibre of B gets a 2-adic deficit Δ₂ and a 3-adic
  deficit Δ₃. Both vanishing conditions say the deficits add up to 6r^e.
- **Key inequality:** 2Δ₃ − Δ₂ ≤ k − 1 for every class of every fibre (k points per class). It is checked
  column by column, exhaustively, in a local model and on the true residues at P = 216, 648 and 1296.
- Summing gives 6r^e ≤ 6r^{e−1}(K − r). **Theorem: the route is closed whenever 2^{a−2}3^{b−2} < 2r**, so every
  tiling by a lift of X_{2,3,r} at such a period satisfies T2.
- **Ten periods below 2·10⁶ are newly settled**, among them 249696, 311904, 467856 and 685584. The least open period
  of the whole family is now **374544 = 2⁴·3⁴·17²** (K = 36 > 34). Least open for r = 19 is 623808, for r = 23
  914112.

**No human expert has checked the proof yet.**

## 0.10.0: the rigid case (`rigidfibre.py`, `notes/rigid_fibres.md`)

- **One transversal.** The order-p^a q^b coefficient is the same on every fibre, and every column
  {c + Lm} (L = p^{a−1}q^{b−1}) lies in one class mod pq. So all fibres with one point per class are **one set Y**.
- **Y is a product.** Φ_{p^a} | B forces Ŷ into qℤ[ζ_{p^a}], which forces Y = CRT(E × T) (one point per class mod p
  in ℤ_{p^a}, one per class mod q in ℤ_{q^b}). So Ŷ never vanishes at orders p^α, q^β with α, β ≥ 2.
- **Two and three points per class.** A fibre with k = 2 exists only for pq = 6 and is (Y − L) ∪ (Y + L). One with
  k = 3 exists only for p = 2 and is Y ∪ W ∪ (W + P/2).
- **Theorem.** If **p^{a−2}q^{b−2} ≤ r + 2**, Φ_{p^α q^β} divides every complement of every lift, so T2 holds.
  187272 = 2³·3⁴·17² is settled.

## 0.9.0: the open route closed at small exponents (`fibercount.py`, `notes/fiber_count.md`)

- **Lemma.** Φ_{p^α q^β r} (α, β ≥ 3) never divides a lift. Each class mod p²q² has fewer than r points
  with distinct residues mod r, and ℚ(ζ_r) and ℚ(ζ_pq) are linearly disjoint.
- **Theorem.** If C1 and C2 hold and the period is M = p^a q^b r^e with **p^{a−2} q^{b−2} < r**, then
  Φ_{p^α q^β} divides every complement of every lift, so every such tiling satisfies T2. Fibre sizes are
  r-periodic, divisible by pq, and sum to p^{a−1}q^{b−1}, so some fibre is empty, and the common coefficient is 0.
- **62424 is settled.** For these periods this is pq times stronger than the bound in Łaba–Londner's splitting
  theorem (arXiv:2407.11374, Cor. 1.5: r > p^{a−1}q^{b−1}), but it covers only lifts of X.

## 0.8.0: the whole Apéry family, every period (`aperylifts.py`, `notes/apery_lifts.md`)

Tan and Zhang's standard tiles X_{p,q,r} (primes p < q < r, r ∈ ⟨p, q⟩, period p²q²r, Apéry core
Ap(⟨p,q⟩; r)) carry the unsupported divisor Φ_pq. S180 is the case (2, 3, 5).

- **S180 and C180 at every period.** Every tiling of Z_{180k} by a lift of S180 or C180 satisfies T2, for
  **every** k. **This corrects 0.7.0**, which called 6300 the least unsettled period. It is settled.
- **Theorem.** Let N(u, t) count the Apéry elements in each class mod pq. Under two exact conditions C1 and C2
  on this table, **Φ_pq divides every complement of every lift** of X_{p,q,r}, at every period. Add a third
  condition C3, and every such tiling satisfies T2. The conditions are exact.
- **p = 2, q = 3.** C1 and C2 hold for every prime r ≥ 5. C3 holds exactly for r ∈ {5, 7, 11, 13}. For r ≥ 17 the
  route Φ_{2^α3^β} (α, β ≥ 3) is used: an explicit lift of X_{2,3,17} carries Φ₂₁₆ and still tiles.

## 0.7.0: the last route is closed for S180/C180 (`phi6close.py`, `notes/phi6_close.md`)

**Theorem.** Let A be a lift of S180 or C180 to Z_{180k} (A ≡ X mod 180), where every prime factor of k is
2, 3 or 5, and let A ⊕ B = Z_{180k}. Then Φ₆ divides B. (0.8.0 extends this to every k.)

## 0.6.0: every route but Φ₆ is closed (`liftroutes.py`, `notes/lift_routes.md`)

**Theorem.** If every prime factor of k is 2, 3 or 5, then no lift of S180 or C180 has Φ_N | A for any order
N at which T2 for B could fail, except N = 6.

## 0.5.1: the fold proposition (`foldlemma.py`, `notes/fold_lemma.md`)

**Proposition.** Let A ⊕ B = Z_M with |A| = 30, Φ₅ and Φ₆ dividing A(x), and Φ₂, Φ₃, Φ₁₀, Φ₁₅, Φ₃₀ not
dividing it. Write M/180 = 5^s·k′ with 5 ∤ k′. If Φ₆ does not divide B(x), then k′ ≥ 6.

## 0.5.0: hunting where the weak counterexamples live (`liftsat.py`)

- **Tan and Zhang** (arXiv:2609.06677) show that 180 is the least period of an unsupported divisor. Their
  period-180 tiles S180 and C180 have size 30, signature {4, 5, 9} and unsupported Φ_6. Their Theorem 7.4
  classifies every complement of one multiscale periodic set. We cover **arbitrary** lifts.
- **Kiss, Marshall, Matolcsi and Somlai** (arXiv:2611.13593) prove that tiles like these have nonnegative
  rational **weak** complements that fail T2. Their Theorem 1.5 covers the **fixed** tile S180 at every period;
  lifts are not covered.

## Where T2 is really open (since 0.3.0)

- **Łaba–Londner, Corollary 6.2** (arXiv:2106.14042): in a tiling A ⊕ B = Z_M, T2 can only fail if **at least
  three primes divide both |A| and |B|**.
- The three-shared-primes case is proven for M = p²q²r² (Łaba–Londner, Invent. Math. 2023; even case,
  Res. Math. Sci. 2025) and for the families of their splitting theorem (arXiv:2407.11374).
- `t2open.py` encodes exactly these published results. By our reading, **the smallest period where some
  tiling is not covered is M = 1800 = 2³·3²·5²**. Our theorems settle the lifts of the Tan–Zhang tiles there,
  **not** every tiling at those periods.
- Preprints by J. Prajapati (arXiv:2609.22280), "Reduction of integer tiles via CRT and base-p digits"
  (arXiv:2609.14026) and C. Li et al. claim a proof of T2 for all integer tiles. They are unrefereed, and we
  treat T2 as open.

## Everything in the repo

- `vuza.py`, `tilec.c`, `closure.py`: Vuza canons, every complement by exact cover (Python and C), closures.
- `t2open.py`: the map of where T2 is still open.
- `profsat.py`: the all-tilings profile search (0.4.0).
- `liftsat.py`: the lift search over tiles with unsupported divisors (0.5.0).
- `foldlemma.py`, `notes/fold_lemma.md`, `fold_lemma.json`: the fold proposition (0.5.1).
- `fold6sat.py`: the solver on the hard negatives and on 5400 (0.5.1).
- `liftroutes.py`, `notes/lift_routes.md`, `lift_routes.json`: every route but Φ₆ closed (0.6.0).
- `phi6close.py`, `notes/phi6_close.md`, `phi6_close.json`: Φ₆ closed at 5-smooth periods (0.7.0).
- `aperylifts.py`, `notes/apery_lifts.md`, `aperylifts.json`: the whole standard Apéry family (0.8.0).
- `fibercount.py`, `notes/fiber_count.md`, `fibercount.json`: the open route closed when K < r (0.9.0).
- `rigidfibre.py`, `notes/rigid_fibres.md`, `rigidfibre.json`: the rigid case, closed when K ≤ r + 2 (0.10.0).
- `jointcount.py`, `notes/joint_count.md`, `jointcount.json`: the joint count, closed when K < 2r for p = 2, q = 3 (0.11.0).
- WAV rendering of a canon, one pitch per voice, so the interlocking can be heard.

## Earlier pre-registered predictions

- **0.1.0** (`run_cases.py`): P1–P4; job vuza-t2-v1 finished on 2026-11-27 with no T1 or T2 failure in any
  completed case.
- **0.2.0** (`closure.py`): P5–P9. **0.3.0**: P10–P12. **0.4.0** (`profsat.py`): P13–P16.
- **0.5.0 / 0.5.1**: L1–L5 (liftsat) and F1–F4 (fold6sat). F3 predicted "no verified failure at 5400"; it
  is now a theorem.

The "wow" outcome would be a tile that fails T2: a counterexample to a 27-year-old conjecture. For lifts of
the standard Tan–Zhang tiles, the answer is now no, except on one route at sparse large periods
(Φ_{2^α3^β} for X_{2,3,r}, r ≥ 17, with 2^{a−2}3^{b−2} > 2r; from 374544 for r = 17). There the complement may
have no one-point-per-class fibre at all. That case is the next target.

## Run

```
pip install -r requirements.txt        # numpy is optional (speed only)
pip install -r requirements-sat.txt    # OR-Tools, only for profsat.py, liftsat.py and fold6sat.py
python -m unittest -v test_vuza test_closure test_t2open test_profsat test_liftsat test_foldlemma test_fold6sat test_liftroutes test_phi6close test_aperylifts test_fibercount test_rigidfibre test_jointcount
python jointcount.py --out-dir out
python rigidfibre.py --out-dir out
python fibercount.py --out-dir out
python aperylifts.py --out-dir out --scan 60
python t2open.py --limit 20000 --out out/t2_open_periods.json
```

## Honest limits

- The fold proposition, the route theorem, the Φ₆ theorem, the Apéry-family theorem, the fibre-count theorem,
  the rigid-case theorem and the joint-count theorem are hand proofs with machine-checked finite steps. No human
  expert has refereed them yet.
- They cover lifts of the standard Tan–Zhang tiles and of C180 (and their dilates), not every tiling at these
  periods and not every tile with an unsupported divisor. The joint count covers p = 2, q = 3 only.
- CP-SAT answers INFEASIBLE without a proof certificate; UNKNOWN means the time limit ran out.
- `t2open.py` is only as complete as the list of results it encodes. It can only err toward calling a
  period open, never toward calling an open one closed.

## References

- E. M. Coven, A. Meyerowitz, *Tiling the integers with translates of one finite set*, J. Algebra 212 (1999).
- R. Tijdeman, *Decomposition of the integers as a direct sum of two subsets*, Number theory (Paris 1992–93), LMS Lecture Note Ser. 215 (1995).
- T. Y. Lam, K. H. Leung, *On vanishing sums of roots of unity*, J. Algebra 224 (2000).
- I. Łaba, I. Londner, *Combinatorial and harmonic-analytic methods for integer tilings*, arXiv:2106.14042.
- I. Łaba, I. Londner, *The Coven–Meyerowitz tiling conditions for 3 odd prime factors*, Invent. Math. 232 (2023); *… the even case*, Res. Math. Sci. 12 (2025).
- I. Łaba, I. Londner, *Splitting for integer tilings*, arXiv:2407.11374 (IMRN 2025).
- G. Kiss, I. Łaba, C. Marshall, G. Somlai, *Lower bounds for mask polynomials with many cyclotomic divisors*, arXiv:2507.11672.
- G. Kiss, C. Marshall, M. Matolcsi, G. Somlai, *Nonnegative weak tilings and the Coven–Meyerowitz condition (T2)*, arXiv:2611.13593.
- H. Tan, Y. Zhang, *Unsupported cyclotomic divisors in three-prime integer tilings*, arXiv:2609.06677.
- E. Amiot, *New perspectives on rhythmic canons and the spectral conjecture*, J. Math. Music 3 (2009).
- F. Jedrzejewski, *Enumeration of Vuza canons*, arXiv:1304.6609.
- G. Auricchio, L. Ferrarini, S. Gualandi, L. Pernazza, *Computing aperiodic tiling rhythmic canons via SAT models*, Constraints (2024); arXiv:2112.05249.

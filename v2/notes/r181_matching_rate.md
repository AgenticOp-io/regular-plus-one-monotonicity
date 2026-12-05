# r181: referee of thm:matching-linear-rate, and the long step without it

Outcome: **gap in thm:matching-linear-rate (now a conjecture); thm:long-step re-proved
without it, except in the window L ≍ √n.**

## 1. The gap

`thm:matching-linear-rate` claimed Var Y/(EY)² = O(1/n²) for the perfect-matching count
Y of a uniform D-regular graph, min(D, n−D) ≥ cn. The proof averages the extension ratio
R(k) = N(H)N(∅)/N(M)² over the overlap k of two perfect matchings and expands log R(k)
to order 1/n.

Every N(·) is evaluated by the v1 saddle-point argument (v1 `thm:half`, `thm:band`,
`prop:saddle-prefactor`). What that argument controls:

- box max|θ_j| ≤ n^{-1/2+1/20}: the fifth-order remainder is O(n^{-1/4}) relative
  (v1 proof of thm:half), and the complement of the box is exp(−c n^{1/10});
- the determinant ratio is "1 + O(k/n)", with no expansion;
- the cubic and quartic terms inside the box (the analogue of c_m = K4/4 − T3/12 − T1/4
  in `hyp:mllt`) are never expanded for a host with n−k deleted edges. Their second
  difference over the three hosts is a 1/n-order quantity that the proof does not compute.

So the ratio is known to relative o(1), at best O(n^{-1/4}). The 1/n coefficient
c(k) = −γ + W(k) + 1/2 − k is a formal expansion of the origin value, the Gaussian width
and two traces. "The identity was checked" is true of the algebra, but the terms being
added are not shown to be all the terms of order 1/n, and the remainder is not shown to
be O(1/n²). `rem:matching-trace-coefficient` itself records that the packages did not
cancel until a further term was added to make them cancel.

The same objection applies to v1 `prop:band-rate` (O(1/n)), `prop:half-rate` and
`prop:distance-rate` (O(1/n²)). It does not apply to v1 `thm:band` (o(1)), which needs
only the precision the argument has (not refereed here; r188).

No published result gives the rate: McKay 2011 (arXiv:1002.3018) has relative error
O(n^{-b}) with small b for subgraph probabilities in dense regular graphs. Stated from
memory, not re-read at source.

## 2. Numerics (v2/scripts/r181_matching_relvar_mc.py)

Switch-chain samples, exact matching counts.

| a | n | D | relvar | n²·relvar |
|---|---|---|--------|-----------|
| 1/2 | 12 | 6 | 2.53e-4 | 0.036 |
| 1/2 | 16 | 8 | 6.90e-5 | 0.018 |
| 1/2 | 20 | 10 | 3.05e-5 | 0.012 |
| 3/4 | 12 | 9 | 3.58e-7 | 1.0e-4 |
| 3/4 | 16 | 12 | 4.14e-7 | 1.1e-4 |
| 3/4 | 20 | 15 | 3.33e-7 | 1.3e-4 |

At a = 1/2 the relative variance falls faster than 1/n² on this range. At a = 3/4 it is
about flat (complement degree is 2, 3, 4, so this is not the asymptotic regime). Neither
contradicts O(1/n²); neither tests it. The chain's mixing was not measured.

## 3. The long step does not need it (outside one window)

`thm:long-step` (G_d ⊂ G_{d+L}, four linear margins, L = o(n)) was proved by a chain of
L matching deletions, each of total variation O(1/n). New proof, in main.tex:

- L constant: L applications of `thm:plus-one-recorded` (v1 +1 theorem; linear degree,
  so no Gao20 assumption). Rests on v1 `thm:band`.
- L → ∞, L² = o(n): `thm:deletion-below-sqrt`.
- √n = o(L) = o(n): `thm:factor-moment-sparse` at host degrees d+L and n−1−d
  (hypotheses D−L ≥ c(n−1), n−1−D ≥ c(n−1) hold at both), Chebyshev,
  `thm:long-from-flat`, then glue maximal couplings.

The factor-moment route existed already (`thm:long-from-moment`); the text around it
still said flatness past √n was open, which `thm:factor-moment-sparse` had closed.

**Open window: L ≍ √n.** `thm:linear-below-sqrt` needs L² = o(n); the error O(n/L²) of
`thm:mllt-sparse` is bounded but not small there; chains do not help. It closes under
either of:

- (W1) matching relvar = o(1/n) at linear degree (weaker than the conjecture), via
  `lem:matching-step-l1` and a union bound over O(√n) steps;
- (W2) Var Z_L/(EZ_L)² → 0 at L ≍ √n. `lem:sparse-second-diff` improves the ratio error to
  O(1/(na)) = O(1/L), which is small at L = C√n; what is missing is validity of
  `thm:mllt-sparse` at a ≥ C0·n^{-1/2} for a fixed C0 (its constants do not depend on ω,
  so this may be a reading of the existing proof), and then C < C0.

(W2) is the cheaper next step.

**(W2) attempted (same round).** Reading the proof of `thm:mllt-sparse`:

- Slip found and fixed in the annulus step. The tilt remainder was bounded by
  Cn(βρ_s² + β²ρ_s + β³) = "O(n^{-1/8}ω^{-1/2}) → 0". That is false: the β³ term does not
  exist (R(ξ,0)=0), and with the a-weights the β²ρ_s term is n^{1/4+ε}ω^{-3/2}, which
  diverges for ω ≤ n^{7/36}. As written the proof covered only L ≫ n^{25/36}. Fix: the
  sum is ≤ C n a^{-1/2} ρ_s ‖ξ‖² = o(1)·n‖ξ‖², absorbed by the Gaussian decay in ξ; this
  holds for every ω. The cross term costs e^{O(‖ξ‖²)}, not e^{Cn‖ξ‖²}. Conclusion of the
  theorem unchanged.
- At a ≥ C0·n^{-1/2}, C0 large: the proof goes through with the degree-(2r+4) cumulants
  kept as e_m, and `lem:sparse-second-diff` gives Var Z_L/(EZ_L)² → 0. Recorded as a
  sketch in `rem:long-step-window`; unchecked: constant-size tilt in the B_s^{n-1}
  expansion, uniformity of the O(1) parts in the second-difference lemma.
- This does not close the window: √n/ω ≤ L < C0√n remains. C0 comes from the quartic loss
  e^{C/a} in the product bound; no small constant from this method. Closing it needs (W1)
  or a new idea.

## 4. Changes

- main.tex: `thm:matching-linear-rate` is a `conjecture` (label kept); its proof is
  `rem:matching-linear-rate-heuristic`. All references say "Conjecture".
  `lem:matching-step-l1` and `lem:deletion-density` are titled conditional.
  `thm:long-step` restated (L² = o(n) or √n = o(L)) and re-proved;
  `rem:long-step-window` added; `cor:long-step-all` restricted to L outside
  [√n/ω, ω√n]; intro and status paragraphs updated. Build: 124 pages, no undefined
  references.
- Now conditional on the conjecture (titles not yet changed; r180 ledger should
  propagate): the peel statements whose proofs cite it or `lem:deletion-density`
  (`thm:peel-bounded-to-flat`, the two- and three-matching peel results, the
  fixed-length peel moments, `thm:successive-peel` if it uses the O(L/n) rate).

## 5. For the integration plan

S1's headline becomes: long step for every L = o(n) outside L ≍ √n. It now rests on S2
(`thm:deletion-below-sqrt` ← Gao20 Thm 6; `thm:factor-moment-sparse` ← `thm:mllt-sparse`
← IM25 Thm 2.6/Lem 2.7), so r183 and r184 are the referee steps that carry it. Not
refereed here: `thm:mllt-sparse`, `thm:linear-below-sqrt`, `thm:long-from-flat` beyond
reading the proof, v1 `thm:band`.

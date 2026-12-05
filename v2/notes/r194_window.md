# r194: the long-step window L ≍ √n

**Verdict: PARTIAL.** The window √n/ω ≤ L < C0√n is **not** closed. The proved range
of `thm:long-step` is unchanged (L² = o(n), or √n = o(L) = o(n)). New and proved:
an exact chaining budget (`prop:chain-budget`, `cor:window-criterion`) and a tilt lemma
(`lem:factor-tilt`). The round also found a **gap in the written proof of
`thm:mllt-sparse`** (§4), which the range √n = o(L) depends on. r196 found the same gap independently.

## 1. Route (a): chain sub-√n steps

What a single step gives. `thm:deletion-below-sqrt` outputs a pair G ⊂ H whose marginals are
o(1) in TV from uniform. It is not an exact coupling, and its rate is whatever the relative
variance v_ℓ of the ℓ-factor count gives. The proof of `thm:linear-below-sqrt` gives only
v_ℓ = o(1). Its error terms are:

- the determinant ratio O((k+ℓ²)/n) at overlap k ≤ κℓ², which is **never expanded**;
- the box remainder of the v1 saddle, of order n^{-1/4};
- the Gao20 Thm 6 edge probabilities (1+O(ℓ/n)), the stub-wedge o(1), and O(ℓ⁴/n²).

So the best rate its proof could support is v_ℓ = O(ℓ²/n + n^{-1/4}).

The budget is exact: `prop:chain-budget` (proved, by gluing maximal couplings) gives
P(fail) ≤ ½ Σ_i (√v_i⁺ + √v_i⁻). Here TV = ½E|Z/EZ−1| ≤ ½√v, by Cauchy–Schwarz on the identity
in the proof of `thm:long-from-flat`. With ⌈L/ℓ⌉ steps the budget is o(1) iff
√v_ℓ = o(ℓ/√n), i.e. **v_ℓ = o(ℓ²/n)** for some ℓ (`cor:window-criterion`). For ℓ = 1 this is
(W1), matching relvar o(1/n).

Why the available bound fails. v_ℓ = O(ℓ²/n) puts the budget at Θ(L/√n): bounded, not small.
The identified logarithm ℓ(a−1)(ℓ(a−1)+a)/(2a²n) is Θ(ℓ²/n). If that were the true size of
log(1+v_ℓ), no ℓ would work, and second-moment chaining could not close the window at all.
`rem:no-l2n` (heuristic) and `rem:eight-factors` (exact counts at n = 8) suggest the ℓ²/n term
cancels. If v_ℓ = O(ℓ/n), say, then the budget is L/√(ℓn) → 0 for any ℓ → ∞. Proving that
cancellation with a quantified error, for a single ℓ = o(√n), closes the window. This is the
same type of problem as (W1) (r193).

## 2. Route (b): one step below √n plus one past C0√n

Steps only add. L1 + L2 ≥ L2 ≥ C0√n, so this adds nothing below C0√n. More generally, a
bounded number of steps from the two covered ranges sums to o(√n) or ω(√n), never ≍ √n.
The old text said "a chain cannot help". That is corrected: an unbounded chain can help,
but it needs per-step rates (§1).

## 3. Route (c): interpolate the second-moment bounds

Algebra. In `thm:mllt-sparse` a joint cumulant with total degree Σℓ_j over r groups is
O(n(na)^{r−Σℓ_j/2}), so log N_m is a series in 1/(na) = 1/L: n/L, n/L², n/L³, …. The n/L
term cancels in the second difference (`lem:cumulant-constant`), and so does the a^{-2} part
of the n/L² term (`lem:sparse-second-diff`). **Formally**, Var Z/(EZ)² = O(1/L + n/L³) for all
n^{1/3} ≪ L, which contains the window and matches the formal size 1/√n of the matching side
at L = √n. Inside the window the IM25 truncation conditions hold: α ≍ n^{3ε}L^{-1/2}, and
nα^{17} = O(n^{-9/8}) at L ≍ √n. So the obstruction is not in the box.

Analysis, where it fails. Every bound on ∫|F| loses e^{Θ(1/a)} = e^{Θ(n/L)} against ∫F,
because |∫F| ≈ ∫|F|·e^{−Var X/2} and Var X ≍ 1/a. A vertex with a factor angle of order 1 gains
only e^{−Θ(na)} = e^{−Θ(L)}. In the window both exponents are ≍ √n, so the outcome depends on
constants. That is the source of C0, in both the β-split of the annulus and the far-vertex
sum. It is not a weakness of the constants: absolute-value bounds cannot avoid it.

New lemma (`lem:factor-tilt`, proved). Take ξ = (0, ξ_F) with ξ_F of **any** size, and complex y
with |y|∞ ≤ 1/5. Then χ(ξ+y) = χ(ξ)χ(y)e^{Ψ_ξ(y)}, with Ψ_ξ analytic, Ψ_ξ(0) = 0 and
|Ψ_ξ| ≤ 165a|y|∞, and |χ(ξ)| ≤ exp(−(2c³/π²)a‖ξ_F‖²). The reason is that factor events have
probability O(a), so a factor tilt changes χ only on an O(a) event. A vertex with large factor
angles therefore factorises as

- a gain of χ(ξ)^{n−1}, i.e. e^{−Ω(L‖ξ_F‖²)};
- times the untilted star;
- times a perturbation of total size O(n^ε L^{1/2}) = o(L) on the box.

The spot check `v2/scripts/r194_factor_tilt_check.py` (`python -I`, asserts) passed, with
max |Ψ|/bound = 0.036. It is floating point and not part of the proof.

What is missing. A **signed tilted-bulk lemma**:
|∫_{B_s^{n−y}} F_Y| ≤ e^{O(y)} G_{n−y} e^{c_m}, uniformly for y ≤ C log n/a tilted vertices.
This means rerunning IM25 Thm 2.6 with non-identical edge functions. The tilts put complex
linear terms on the bulk vertices, of size O(y√a) per vertex in rescaled coordinates. Δ₁ stays
small for y ≲ √n log n, but the linear terms must be removed by a complex shift (completing the
square) before the cumulant expansion. With the lemma, each far vertex costs e^{O(1)} against a
gain of e^{−Ω(L)}, C0 disappears, and the window closes down to L ≫ n^{1/3} (with s, ε re-tuned
near n^{1/3}). Without it, nothing new is proved. Estimated size: a full round on its own.

## 4. Gap in the written proof of thm:mllt-sparse (found independently by r196)

The annulus step bounds I(ξ), the integral with **exactly one** vertex x outside B_s and all
others in B_s. Configurations with **two or more** vertices outside B_s are not covered:

- the β-region bound handles a vertex with ‖Θ̃‖ > β, where the gain e^{−c₂K²/a} beats the
  product-bound loss e^{C/a};
- two vertices with ρ_s ≤ ‖Θ̃‖ ≤ β and total Gaussian cost Σ n‖Θ̃_x‖² < C/a fall in neither
  case, since the product bound loses e^{C/a} = e^{C√n/ω} and they gain only e^{−2c n^{2ε}}.

At linear a (`thm:mllt`) the loss is O(1) and there is no gap. For a → 0 there is one. The
repair is the multi-vertex version of the tilt with small tilts, i.e. the same signed lemma as
§3 restricted to |ξ|∞ → 0. r196 (merged during this round) reports the same gap, item (A) in r196_mllt_sparse.md, and tags the theorem. Until it is repaired, `thm:mllt-sparse` → `thm:factor-moment-sparse`
→ `thm:long-step` (√n = o(L)) rests on that step. This is recorded in `rem:long-step-window`.
r196 also flags the structural proof of `lem:sparse-second-diff`; r195's exact Δ₂ ≡ 0 bears on it. So the formal 1/L in §3 rests on r195/r196.

## 5. Changes

- main.tex: `lem:factor-tilt` (after `lem:mllt-tilt`). `rem:long-step-window`: the "chain cannot
  help" sentence is corrected, and a new r194 paragraph covers (a), (b), (c) and the
  mllt-sparse gap. `prop:chain-budget` and `cor:window-criterion` are added after the remark.
  `thm:long-step` is unchanged, because the window is not closed.
- Build: 126 pages, 0 errors, 0 undefined references.

## 6. Next

1. §4 is confirmed by r196. The range √n = o(L) needs the multi-vertex tilt.
2. A dedicated round: the signed tilted-bulk lemma (§3). It would fix §4 and close the window
   in one go.
3. Alternatively, (W1) or any v_ℓ = o(ℓ²/n) (r193 line) closes the window through
   `cor:window-criterion`.

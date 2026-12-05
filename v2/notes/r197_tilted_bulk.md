# r197: signed tilted-bulk lemma, gap (A) of thm:mllt-sparse (2026-12-04)

**Verdict: PROVED for gap (A).** The annulus step of `thm:mllt-sparse` is replaced by Step 6 of its
proof, with a new `lem:diagram-weights`. The gap flag and the "annulus step incomplete" tag are
removed. `thm:mllt-sparse` → `thm:factor-moment-sparse` → `thm:long-step` (range √n = o(L) = o(n)) no
longer rest on the annulus.
**New, after merging r198** (which proved `lem:sparse-second-diff`, gap (B)): `thm:mllt-sqrt` and
`cor:factor-moment-sqrt` give Var Z_L/(EZ_L)² → 0 for L ≥ C0(c)√n. `thm:long-step` now holds for
L ≥ C0√n (statement and proof extended), which completes the old "upper part of the window" sketch.
**The window √n/ω ≤ L < C0√n is not closed.** C0 is not removed, and L ≫ n^{1/3} is not proved (§4).

Script: `v2/scripts/r197_tilted_bulk_checks.py` (`python -I`, asserts, exact). It checks three things:
(1) the whitening identities, the pinned and full covariances, and their exact difference
−β₋²y/(n²(n−2)) (sympy, exact algebraic numbers, several n and y);
(2) the derivative-count inequality used for Δ̂_t(g_S) (Fractions, all index tuples);
(3) the exponent bookkeeping: every o(1) claim is a sum of monomials n^p a^q that tends to 0 uniformly
on a ∈ [ω n^{-1/2}, 1].
Build: 128 pages, 0 errors, 0 undefined references.

## 1. Idea: partition in whitened coordinates, not per-vertex balls

The old argument used balls B_s per vertex in Θ̃ coordinates. Step 5's IM25 region is the
parallelepiped T(S), which is not a product of per-vertex sets. So "one vertex outside B_s, the rest
inside" could not be fed to IM25 with other vertices pinned. Step 6 instead uses x = T⁻¹Θ̃. In these
coordinates the quadratic form is exactly |x|², and T(S) = {|x|∞ ≤ n^ε}. For S ⊆ [n] put

U_S = {n^ε < |x_j|∞ ≤ Y (j ∈ S), |x_k|∞ ≤ n^ε (k ∉ S)},  Y = K(1/a + n^{2ε})^{1/2}.

The U_S partition U = {|x|∞ ≤ Y}, and U_∅ = T(S). For fixed x_S the bulk is exactly Step 5's setting:
independent truncated normals on [−n^ε, n^ε]^{m(n−y)}, with no linear Gaussian cross term (the form is
diagonal in x). The bad vertices enter only through Φ̃: the pairs meeting S, and a common mean shift
d = c∗β₋ n⁻¹ Σ_S x_j of size O(n^{-3/2} y Y) = o(τ). So no complex shift is needed. r194 anticipated
one, but the large cross term it feared does not appear in x coordinates.

## 2. Step 6, piece by piece

- **U ⊆ R and analyticity.** a^{-1/2}β → 0 with β = C n^{-1/2} Y, because Y²/(na) → 0 for a ≥ ω n^{-1/2}.
- **(a) R∖U.** Product bound. One vertex with |x_j| > Y gains e^{-c₃Y²} ≤ e^{-c₃K²(1/a + n^{2ε})}, which beats
  e^{C₁/a + C'/a}. A large mean gains e^{-cnK²}. This also covers the former "Case II": no split in a is needed.
- **(b) |S| ≥ y_max ≍ 1/(a n^{2ε}).** Product bound: (n e^{-c₃n^{2ε}})^{y_max} beats e^{C/a}. Also y_max ≤ n^{1/2}.
- **(c) 1 ≤ |S| < y_max, signed.**
  - (c1) IM25 Thm 2.6 holds for g_S(x') = Φ̃(T(x_S, x')) with 2α. D_V ≤ ζ^{|V|} sup|∂_V g| (r185 remark 1),
    the chain rule with ∂Θ̃_j/∂x_k = c∗(δ_jk + β₋/n), and the count Σ_{P∋k₁} M_P + (2/n) Σ_P M_P
    (script item 2). The pairs meeting S add C n^{ε−1/2} y a^{-1/2}β² + C n^{2ε−1} y a^{-1/2}β to
    Δ̂₁ and Δ̂₂, which is o(α) (script item 3).
  - (c2) Re h_S ≤ Re h + δ_n(|S| + |x_S|²) + n^{-10}, with δ_n → 0.
    `lem:diagram-weights` is a tree count with vertex-dependent weights: |κ| ≤ C n^{-L} W_root Π W'.
    Root the tree at a non-reference group. Every group from S (E_ℓ, F_ℓ), from the mean shift (D_{ℓ,i}),
    or from the pairs of h that meet S then has root weight ≤ C(na)^{-1/2}(y + σ₁ + σ₂), and every
    non-root weight is ≤ 1. Pinned and full covariances differ by O(y/n³) in every bulk entry
    (exact, script item 1), and telescoping costs Cy(na)^{-1/2}. The constants (degree-0 groups) are
    ≤ C(Y/√(na))σ₂ + o(1)σ₁.
- **(d) Summation.** |∫_{U_S} F| ≤ 5(C e^{-n^{2ε}/3})^{|S|} |∫_{U_∅} F|. Summing over S gives e^{-n^{2ε}/4} relative to the main term.

Nothing rests on a formal expansion or a numerical check. The scripts check only exact algebra and
exponent arithmetic.

## 3. What r196 flagged, and status

| r196 item (A) | status |
|---|---|
| ≥ 2 bad vertices omitted | closed: the partition by S, with (b) and (c) |
| "tilt changes each cumulant by o(1)" asserted | replaced by (c2) with explicit bounds |
| passage K_{n−1}/Q_{n−1} → vertex-reduced form | not needed: in x coordinates the bulk form is exactly the identity, and the comparison is with h of Step 5 through pinning (exact covariance difference) |
| vertices between ρ_s/2 and ρ_s (dyadic) | not needed: the regions are exact boxes in x |
| ρ_s < β case split (Case II) | subsumed by (a) |

## 4. Window and C0 (asked by r194)

**L ≥ C0√n: proved** (`thm:mllt-sqrt`, `cor:factor-moment-sqrt`, `thm:long-step` extended). Run the proof of
`thm:mllt-sparse` with ω replaced by a constant C0, and keep Re h_m instead of expanding it. The places
where ω was used are:
- Step 5: α, q and a^{-1/2}τ are ≤ C n^{-1/4+3ε} C0^{-1/2}.
- Step 6: script item 4 shows the only bounds that do not vanish by a power of n are Y²/(na) = K²/C0²
  and Y/√(na) = K/C0. K = K(c) is fixed in Step 6(a) independently of C0, so C0 ≥ C(c)K works.
- Far vertices: c₄C0² > 2(C+C').

The triangle inequality, with N_m > 0, gives N_m = 2^m G e^{Re h_m}(1+o(1)). Then
`lem:sparse-second-diff` (r198) gives ΔRe h = O(1/(na)): its proof uses only Step 5 and na² ≥ 1.

**Not closed: √n/ω ≤ L < C0√n, and n^{1/3} ≪ L ≪ √n.** C0 is not removed. Three things are missing:

1. **Far vertices** (outside R) are still bounded in absolute value: a gain of e^{-c₄L/2} against e^{C/a}.
   The route is to add the lem:factor-tilt tilts (and G angles up to the polydisc) as further
   E-groups in (c2). Their linear coefficients are O(a^{1/2}) rescaled, so the root weight is y(na)^{1/2},
   which pairs with the (na)^{-1/2} of R₃ to give O(y). Δ̂₁ is O(n^{ε−1/2} a^{-1/2} log n). The degree-0
   term must use |χ(ξ)|^{n−y} exactly, not a Taylor bound. This is plausible and not written.
2. **Below √n**, Step 6's region U leaves R, because Y²/(na) ≍ K²/(na²) is no longer small. So the bad
   vertices between the (na)^{-1/2} scale and the polydisc also need the extended E-groups of item 1.
   The weight −3 terms (n/L³) must be bounded with explicit constants.
3. **ε and s** must be re-tuned near L = n^{1/3} (α ≍ n^{3ε}L^{-1/2}).

So √n/ω ≤ L < C0√n and n^{1/3} ≪ L ≪ √n stay open. `thm:long-step` and its statement are unchanged.

## 5. main.tex changes

- New `lem:diagram-weights` (before `thm:mllt-sparse`).
- `thm:mllt-sparse`: title tag removed. The B_s, annulus and Case I/II text is replaced by a pointer
  and the new Step 6. Step 5's B_s ⊆ T(S) sentence and its closing line are replaced.
- `rem:long-step-window`: point (i) settled; new r197 paragraph covering what is closed and items 1–3 above.
- `rem:mllt-status` and the introduction now describe the signed bad-set step instead of the "signed annulus".
- After merging r198/r199: new `thm:mllt-sqrt` and `cor:factor-moment-sqrt` (after `thm:factor-moment-sparse`).
  The statement and proof of `thm:long-step` are extended to L ≥ C0(c)√n. `rem:long-step-window` is updated:
  the sketch is now completed, and the window is √n/ω ≤ L < C0√n. Script item 4 records the ω-dependent bounds.
- Build after the merge: 129 pages, 0 errors, 0 undefined references.

## 6. Next

- The far-vertex E-groups via lem:factor-tilt (§4, item 1) are a short round on the same diagram lemma.
  Together with (B) and a re-tuning they would give the window down to n^{1/3}.

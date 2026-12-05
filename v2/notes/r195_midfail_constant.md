# r195: mid-window constant (2026-12-04). Verdict: PARTIAL. Exact identity PROVED (Delta_2 == 0); variance-rate consequence not re-refereed

## Result
With every pair type (equal, shared vertex, disjoint) the weight -2 second difference
Delta_2(a,lam) = d_3 + d_1 - 2 d_2 of the five packages (EPhi6, 1/2 Var W, -Cov(X,Im Phi5), -1/2 kappa_3(X,X,W), kappa_4(X)/24)
is **identically 0 as a rational function of (a, lam)**. In fact d_m(a,lam) = -m/4 identically (m=1,2,3).
Constant 287/216 is wrong; its sign question is moot: the true constant is 0.
Package second differences (exact, all lam): e.g. p44 = (61a^2lam^2-50a^2lam-7a^2-61a lam^3+50a lam^2+7a lam+8lam^3-8lam^2)/(8a lam^2 (a-lam)).
Residues a*Delta*lam/(1-lam) as a->0: p6+p44 = 1/2, p35 = 11/6, p334 = -13/3, p3333 = 2, sum 0.

## Method / proof
`v2/scripts/r195_midfail_symbolic.py` (`python -I`, ~20 s): loads the r185 Wick machinery (connected Wick classes, exact
edge-pattern enumeration in n, gammas from Q^{-1}), but evaluates the pair-law cumulant tensors and every colour
contraction in the exact field Q(a,lam) (sympy frac_field, einsum on an opaque scalar wrapper). Asserts:
sum of packages + m/4 = 0 (m=1,2,3), hence Delta_2 = 0; the four residues; lem:phi6-varw-delta closed form.
Cross-checks: r185_wick_independent.py (grid, still passes: 9 grid points + lam=1/2 polynomials), r185_wick_selftest.py (brute-force Gaussian
moments), r185_exact_counts.py (exact counts of regular graphs, n^-1 coeff -m/4; not rerun here, unchanged).
Bug found while writing: a first version of my contraction reused one slot for both ends of an internal pair; the assertion at m=2 caught it
(a symbolic result disagreeing with r185 at a grid point). Fixed; the final script agrees with r185 at the grid.

## Status of the paper statement
main.tex: prop:mid-window-residue (label kept) is now a theorem stating the exact identity plus the residues. Its rate consequence,
Var Z/(EZ)^2 = O(1/n + n/L^3) (o(L^3/n^3) only for L >> n^{2/3}), is stated as conditional on lem:a-minus-two-class.

## Missing for a full rate theorem (why PARTIAL)
- lem:a-minus-two-class error control: corrections O(1/n) relative to gamma_eq/gamma_share/combinatorial counts and the weight -1 second
  differences are bounded by sketch (O(n^-2 a^-2), K4/T3/T1 pole-free), not derived with the exact finite-n weights; the 1/n coefficient is
  also only the limit n->oo of the edge sums, so the O(n^-1) remainder for finite n is not exhibited.
- thm:mllt-sparse remainder n^{-3/8} vs claimed n^{-1} (r165 audit, r196's job).
- The packages are expanded only to weight -2; weight -3 terms are bounded by lem:edge-cumulants, not computed.
Purged/marked superseded: r165_audit.md, wolfram-checks.md, factor-rate-next-order.md, r170_mllt.md, sparse-mllt-residual.md, PROGRAM.md, STATUS.md (banners); main.tex quotes are all inside retraction text.

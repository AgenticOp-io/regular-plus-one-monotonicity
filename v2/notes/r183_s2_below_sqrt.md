# r183: referee of S2 below sqrt n (2026-12-05)

Scope: thm:linear-below-sqrt, thm:half-below-sqrt, thm:deletion-below-sqrt (with lem:contain-short, lem:stub-wedge,
lem:wedge-tail, prop:origin-linear), checked against Gao20 Thm 6 as read in r178. Script: v2/scripts/r183_s2_checks.py
(run with `python -I`; all asserts pass).

## Verdicts
- **thm:linear-below-sqrt: sound with fixes; sourcing gap.** The 1/n bookkeeping checks out: with z = lambda^{-1} exp(c_k),
  n*G(n) -> L(a-1)(L(a-1)+a)/(2a^2) at a = 1/3, 0.4, 1/2 (script). The origin expansion of prop:origin-linear holds
  with eta(x) = -x log x - (1-x) log(1-x) (n^2 * residual bounded at n = 1e5, 1e6). Fixes made: eta defined; "ledger"
  references removed. Gap: the box/determinant bound ("coercive bound", exp(-c n^{1/10})) is taken from the unpublished
  companion PlusOneV1, not from a published source. Gao20 Thm 6 is used only for conditional edge probabilities, which
  is correctly stated. Unwritten step: the identification of the host extension ratio with the G(n,L) edge probabilities
  in lem:contain-short; it is asserted in one sentence and should be spelled out.
- **thm:half-below-sqrt: sound with fixes; sourcing gap (same PlusOneV1 dependence).** Exponent bookkeeping verified:
  n*F(n) -> L(L-1)/2 for L = 2, 3, 5. Fixes: lem:contain-short used maximum degree d_0 and the hypothesis L^{5/2} log n = o(n),
  but its caller (lem:stub-wedge) applies it to subgraphs of an L-regular graph with L^2 = o(n) only. The lemma now has
  maximum degree L and the bound |theta_A| <= C((Q(A)+1)/n + L^4/n^2) under L^2 = o(n), which is what its proof gives.
  The sentence calling the L^3 identity "the cancellation of the 1/n coefficients" was wrong: the total 1/n coefficient is
  L(L-1)/2; the checked identity is the cubic part only. Fixed.
- **thm:deletion-below-sqrt: sound with fixes; sourcing gap.** The Chebyshev arithmetic is right (alpha = v^{1/3} gives
  v/alpha^2 = alpha). Gap: the factor-to-TV lemma and the "uniform containment pair" are cited to PlusOneV1 only, and the
  identification of the reweighted lower marginal with the L-factor count at degree n-1-d is stated, not derived. Under the
  paper's rule (proved or resting only on published results) this theorem should be marked conditional on PlusOneV1 until
  that lemma is written out or published. Not changed in the text in this round.

## Checks not done
- The Remark on 4-, 5-, 6-regular enumerations (eight-factors, cycle prediction) and the "19355 graphs" figures: not recomputed.
- Gao20 Thm 6 hypotheses (Delta^2 = o(M), Delta(H1) <= d) were checked against the usage in lem:contain-short by hand,
  and are met with Delta = L; the uniformity claim was not re-derived from the source text.
- Remaining "ledger" references in main.tex (around lines 6146, 8206, 9683) are outside these statements and untouched.

## Edits (v2/paper/main.tex)
- lem:contain-short: hypothesis and conclusion restated for maximum degree L; d_0 and L^{5/2} log n removed.
- prop:origin-linear: eta defined; "ledger" references replaced by pointers to this note.
- thm:half-below-sqrt: wording of the cancellation sentence corrected.
- Build: pdflatex twice, 136 pages, 0 errors, 0 undefined references.

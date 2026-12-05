# r216 fixes (2026-12-05)

## (a) thm:long-sparse-near-complete: contiguity, not TV (r215 HIGH 3)
- Statement now says each marginal is **contiguous** to the uniform regular graph of the same degree, with a note that the TV upgrade is open.
- Proof: the step "contiguity passes that marginal bound to F" was a TV transfer. Contiguity does not give TV; the text now says so. The F'-marginal TV bound (uniform density ratio P(disjoint|F') = c(1+o(1))) is kept as stated.
- Program paragraph (~line 1280-1330 area, "Theorem long-sparse-near-complete settles ...") now says "gives contiguity (not total variation)".
- Other statements with TV in the same family (lines ~1280, 1318, 1528, 8116) were not reviewed in this round; they may carry the same gap.

## (b) S3 second derivative (r186 finding 2)
- **The claim is false.** Exact closed form (sympy, r216_d2.py):
  n^2 d_K^2 Phi0 = 2 D^4 N(D,L) / (L^4 (D-2)^2 (D-1)^2 (D-L)^4), with N the degree-7 polynomial printed by the script.
  For fixed L>=2 it grows like D(L-1)^2/L^4. Exact values at L=2: D=1e3 -> 252.9, D=1e4 -> 2502.9.
  The earlier sampled grid (r186_second_derivative.py) missed this because it used few small-L points and a threshold of 50 at D up to 1e4.
- Replacement in main.tex: the factor-window paragraph now uses the **conditional** bound L^2 |d2 Phi0/d abar^2| <= 4D for 1<=L<=D/2 (numerically true to four digits up to D=1000, no closed-form proof), giving n^2|d_K^2 Phi0| <= 16D/L^2 and remainder O(omega/(L sqrt(nD)) + omega^2/n) -> 0. This is conditional; it does not use D^3=o(n) for that step.
- r186_second_derivative.py is left as-is (its grid check is not a proof and its O(1) conclusion is wrong). Do not cite it for the bound.
- Still open: a closed-form proof of L^2 |d2| <= 4D on 1<=L<=D/2 (equivalently D^3|N| <= 8 L^2 (D-2)^2 (D-1)^2 (D-L)^4); the factor-window claim (thm:growing-degree-factor, window step) and anything citing it remain conditional on it.

## Checks
- `python -I v2/scripts/r216_d2.py`: exit 0 (sympy derivative = closed form, d1 formula, growth at L=2, symmetry L<->D-L).
- pdflatex main.tex twice: 0 errors, 0 undefined or multiply-defined references, 137 pages.

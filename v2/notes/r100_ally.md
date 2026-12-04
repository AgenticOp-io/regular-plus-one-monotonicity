# r100: (R2*) for y in [1/2, Y], every fixed Y >= 3
(Later: Lemma Psi at x>3 PROVED in r105, so the NUMERICS label below is stale. A0(Y) <= 1.2 Y^5 for all Y>=3 is now interval-certified in r139 (closes r133b F1). Refereed: r101, r133b.)

Script: `scripts/r100_ally.py` (`python -I`, all asserts pass, ~2 s). main.tex and other rounds' notes untouched.
Labels: **PROVED** = hand proof, conditional on the cited inputs (r63, r88, r89 s1, r94, r95). **NUMERICS** = grid/float evaluation
of an explicit bound. **OPEN** = not proved. r97 was not merged here; proceeded without it.

## Verdict
1. **y < 1/2 is not needed.** main.tex's (R2*) has y = lambda^{-1}(1+O(L/n)), lambda = D/(n-1) in [c,1-c] < 1, so y >= 1-o(1)
   and y <= (1+o(1))/c. Taking Y = 2/c covers it. (R2*) on [1/2,Y] therefore covers the Prop for every fixed c.
2. **The chain extends to every fixed Y >= 3 with constants polynomial in Y** (C(Y) <= ~1.3 Y^7 + O(Y^3) on the grid; C(3) = 8.8e4,
   C(10) = 1.4e7), with two changes: the range becomes n >= n0(Y) = max(1e6, 6e4 w^2, 4000 Y^3), w = max(Y-1,1), and
   **L <= sqrt(n)/(3w)** (instead of sqrt(n)/3). Since w is fixed, this still contains every sequence L = o(sqrt n),
   which is all main.tex needs. At Y = 3 the new constant (8.8e4) is much smaller than r95's 2.3e7, because of item 3.
3. **The e^{2w^2} in r63's K(w) is an artefact of allowing Lam up to sqrt(n); it disappears for Lam <= sqrt(n)/w** (PROVED, below).
   Nothing fails for large y. No step has a genuine obstruction; all dependence on Y is polynomial.

## Input by input
**r88 (Theorem R).** y enters only through the weight ratios y^{a'}, a' in [-2,2] (crude), and |y-1|. Replace 9 -> kap = Y^2 (lower bound
y^{a'} >= Y^{-2}), 81 -> Y^4, 16 L1 -> 2(Y^2-1)L1 (pairs with f(ua) or f(vb) = 1, y^{a'} <= Y^2), and |y-1| <= Y-1 in
|ln(1+(y-1)p) - (y-1)/(n-1)|. The identity and steps 1-5 are unchanged. Result (script `A0`): Theorem R holds with A0(Y), L <= sqrt(n)/(3w).
 Y=3: 266.0 (reproduces r88's 266); Y=5: 3100; Y=10: 9.5e4; Y=100: 9.9e9. Worst case is L = 1, n -> infinity, and A0(Y) <= 1.2 Y^5
 on the grid; the Y^5 is (Y-1)*Y^4, from the crude delta term delta(1-p) <= Y^4 nL/(...). NUMERICS-on-explicit-rational-bound,
 same status as r88 (grid n in {n0, 4n0, 1e8, 1e10, 1e14, 1e18}, L in {1,2,10,Lmax/100,Lmax/10,Lmax}; not a symbolic monotonicity proof).
 Needs p_cr = Y^2/(n-2-2L) < 1/2 and a p_U < 1/2 (asserted); true for n >= n0(Y).

**r63 (Prop, per factor).** Already valid for every w with n >= 6e4 w^2, but K(w) = 125w^3 + 50w^2 e^{2w^2} is astronomical (K(9) ~ 1e74).
 *Where e^{2w^2} comes from:* step (C), E e^{A0 Y^2} <= 1 + A0 e^{A0 ell^2} M2 with A0 ell^2 = g0 Lam^2/(4n) <= 1.95 w^2 Lam^2/n,
 which r63 bounds by 1.95 w^2 using Lam <= sqrt n. **Lemma K'.** If in addition Lam <= sqrt(n)/w, then A0 ell^2 <= 1.95 and
 |ln Z - F2| <= K_p(w) Lam^3/n^2, K_p(w) = 125 w^3 + 294 w^2. (PROVED from r63's displayed step (C) and combine-lines: 107.5+1.6+4.8+8.4 <= 125 and
 40.6 e^{1.95} + 7.8 <= 294; script P2.) Not re-derived beyond that arithmetic; unrefereed.
 All hosts in the chain have max degree <= 3L <= sqrt(n)/w. Use K_p throughout (also K_p(1) = 419 <= K(1)).

**r87.** Not an input of the r95 chain (replaced by r94 Lemma I). Nothing to do.

**r89 s1 (exposure identity).** Exact for every y; no change. (Lemma P / Theorem G3 are not used.)

**r94 Lemma Ref / Lemma I / Theorem.**
 - Lemma Ref: |D_j| <= alpha L^3/n^2 + 7 a^2 q2 |Delta S|, alpha = 35 K_p(w) + 2 K_p(1); a_max = Y-1, so 28.0001 L m -> 7.000028 (Y-1)^2 L m
   (since |Delta S| <= 14 L m). So A' = A0(Y) + 7.000028 (Y-1)^2. Host degrees 2L+j-1 < 3L <= sqrt(n)/w. PROVED modulo Lemma K'.
 - Lemma I: kappa = max(y,1/y)^2 = Y^2 in place of 9. Coefficient of L^4/n^2 in ln E_Q e^{cT} is Y^2 (h/c) n/(n-8L) A'. Needs 4h < 1/3000 (h = e^c - 1,
   c = A' L^2/n^2), which with L <= sqrt(n)/(3w) holds iff n >~ 3800 Y^3: this is where the 4000 Y^3 in n0 comes from. The
   tail (4h)^{n/4} <= e^{-n} then follows as before. The k-matching count and switching are y-independent. PROVED.
 - Theorem: C_R(Y) = 35 K_p(w) + 2 K_p(1) + ceil(lemI). Y=3: 7.97e4 (was 2.1e7 with e^{2w^2}); Y=10: 1.4e7; Y=100: 9.9e13.
 - r95's slip about "c <= 1/n" is not used: the 4h condition is checked directly (script P4).

**r95.**
 - Lemma Link: independent of y (uses only omega = 1 hosts). Cost K_p(1) L^4/n^2... (2 Delta_L <= K(1) L^4/n^2 with K(1) -> K_p(1)).
 - Step 0 (y0_j lies between 1 and x): the smallness x e^{sbar} eps (L-1) <= 1.0009e-3 used at x = 3, L = sqrt(n)/3 is now
   x eps L <= Y/(3 w sqrt n) <= 5e-4 (since Y/w <= 3/2 for Y >= 3). So the proof goes through verbatim. CHECKED (P3 asserts y0_j in [min(x,1),max(x,1)], and the 5e-4 bound).
 - Lemma F: same with K_p; (15 K_p(w) + K_p(1)) L^4/(4n^2).
 - Lemma Psi: C_Psi(x) unchanged as a formula (polynomial in x, |u|). NUMERICS (P3): |Psi - P2| <= C_Psi(x) L^4/n^2 and the E_Psi part bound hold
   for x in {0.5, 1.2, 2, 3, Y/2, Y}, Y in {3,5,10,30,100}, n in {n0(Y), 1e8}, L in {2,3,10,100,Lmax}; worst ratio 0.95 (tight, so the
   hand constants of r95 s3 are essentially sharp at large x; it is a float check of a proved-form bound, not a re-derivation for x > 3).
   Reason it should hold: every step-2 estimate in r95 used only x eps L <= 1.0009e-3 and n >= 1e6, both now weaker.

## Restated theorem
**Theorem (R2*, y in [1/2,Y]).** Fix Y >= 3, w = max(Y-1,1). Let n >= n0(Y) = max(1e6, 6e4 w^2, 4000 Y^3) be even, 2 <= L <= sqrt(n)/(3w),
y in [1/2,Y], T = |F1 ∩ F2| with F1,F2 i.i.d. nu_L. Then
 |ln E[y^T] - (y-1)kappa1 - (y-1)^2 kappa2/2| <= C(Y) L^4/n^2 + L e^{-n},
 C(Y) = C_R + K_p(1) + (15 K_p(w)+K_p(1))/4 + C_Psi(Y); C(3) = 8.8e4, C(5) = 5.7e5, C(10) = 1.4e7, C(Y) <= 1.3 Y^7 + O(Y^3) (grid 3..100).
 Hence o(1) uniformly for L = o(sqrt n), and with Y = 2/c this gives (R2*) for the Prop with any fixed c in (0,1/2].
Status: PROVED modulo (i) r63's quoted Penrose/Mayer and Lemma K' arithmetic, (ii) r88's grid evaluation (extended to Y), (iii) r89 s1, r94, r95 as
cited; Lemma Psi at x > 3 is NUMERICS on the proved-form bound.

## Still open / precise
- L = 1 (and the regime L < 2 of r89/r95): not covered here (r90/r99 treat L = 1 separately). main.tex's "throughout L = o(sqrt n)" needs it.
- Small L is not a problem for A0(Y): the worst case is L = 1 inside r88's one-edge bound, which is fine.
- Not re-audited: r63 beyond step (C), r88 grid (monotonicity in n and L not symbolic), r94 Lemma Ref (iii)-(v).

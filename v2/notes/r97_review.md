# r97: adversarial referee check of r95 ((R2*) on y in [1/2,3] without gap 4)

Script: `scripts/r97_review.py` (`python -I`, ~15 s, all asserts pass). main.tex and other notes untouched.
Labels: PROVED (re-derived by hand here) / NUMERICS / OPEN / NOT RE-DERIVED (taken from cited note).

## Verdict
**The r95 claim is right as far as I can check, and it is weaker than main.tex's (R2*). Three gaps in scope, no error found.**
- Logic (why gap 4 is not needed): CORRECT.
- Lemma Link: CORRECT (PROVED re-derivation, identity checked exactly at (8,3)).
- Lemma Psi: CORRECT (independently recomputed, reproduces 0.58 and 3.98).
- Everything routed through r63 / r88 / r94: NOT RE-DERIVED here; hypotheses match the use (below). r63 is the single
  load-bearing, unrefereed input (quoted Penrose/Mayer, hand constants).
- SCOPE GAP A: y in (3, 1/c] not covered (main.tex's (R2*) is for all lambda in [c,1-c]; r95 only y <= 3, i.e. lambda > 1/3).
- SCOPE GAP B: L = 1 not covered by the chain (r89 needs L >= 2). Numerically trivial (D below); r90 has the exact law.
- SCOPE GAP C (cosmetic): r95's bound is C(y) L^4/n^2 with n >= 1e6 and C up to 2.3e7 on [1/2,3]. That is o(1) only along
  L = o(sqrt n), which is exactly the range (R2*) needs; for fixed-c asymptotics it is fine, it is not a numerical statement.

## 1. What (R2*) says vs what r95 proves
main.tex (Prop. peel-cubic-cancels, l. ~2700): log E[y^T] - (y-1)k1 - (y-1)^2 k2/2 = o(1) under nu_L x nu_L, uniformly for
y = lambda^{-1}(1+O(L/n)), lambda in [c,1-c], used on L = o(sqrt n). r95's theorem: same quantity, F1,F2 iid nu_L (checked
r95 conditions on F1, L-regular, then uses a bound uniform in F1), kappas the exact factorial cumulants (checked
exactly vs enumeration in A), error C(y)L^4/n^2 + L e^{-n}, y in [1/2,3], 2 <= L <= sqrt n/3, n >= 1e6.
Uniformity in y: y>=1 in the Prop (lambda<=1... y >= 1/(1-c)); r95 covers y in [1/2,3] so y in [1/(1-c), 3] only. Match
holds for c > 1/3 (as r95 says). **PROVED-consequence limited to c > 1/3 until r88 is redone for y <= 1/c.** The o(1) is
uniform because C(y) is bounded on the range.

## 2. Why gap 4 is not needed (answer to the pointed question)
Yes: r89 Sec.1 is an exact identity ln E_Seq[x^T] = sum_j g_j(y_j) + ln E_Q[e^{sum eps_j}] for deterministic slopes. It is
evaluated at the single real y = x; nothing expands ln E x^T in cumulants of T. The only truncation is in r63, and it is
of **ln Z_j for one perfect-matching factor** (a per-host 2-cumulant F2, error K Lambda^3/n^2, Lambda <= 2L), not of
ln E y^T. Summing L factors gives L^4/n^2. Gap 4 asked for |kappa_k(T)| (k>=3) individually or zero-freeness of E x^T in a
disc; that is a strictly stronger statement (it controls ln E y^T for complex y / all orders), whereas (R2*) only needs the
pointwise sum sum_{k>=3} kappa_k (y-1)^k/k! = O(L^4/n^2) = o(1). Consistency check, NUMERICS A: the exact
Delta(y) = ln E y^T - quad satisfies n^2 Delta/L^4 = 0.2-0.3 (y=2), 1.5-1.9 (y=3), -0.02..-0.1 (y=1/2) at
(n,L) = (6,2),(8,2),(6,3),(8,3): same order as r95's claimed C_Psi and as r96's kappa3 ~ 5L^4/n^2. So the error is the same
size as the cubic cumulant term, never smaller; nothing hides. The reason it is not circular: the third cumulant of T is
only needed to *size* the remainder, while the remainder is bounded directly. **Hidden replacement of log f by a 2-cumulant
truncation: only inside r63 (per-factor), which is flagged in r95.** Verdict CORRECT.
Caveat on sign: Delta>0 for y>1 at all small cases, so the quadratic is a one-sided-wrong approximation at O(L^4/n^2),
which is fine for o(1).

## 3. Input hypotheses vs use
- r63: host max degree Lambda in [1, sqrt n], n >= 6e4 w^2, real weights |w|<=omega. Uses: hosts F u U#_j (degree <= 2L-1),
  U#_j, U_j (degree <= L). Weights a on F, -1 on U: omega = max(|y-1|,1) <= 2. Range ok for L <= sqrt n/3 (2L <= sqrt n).
  **Not re-derived**; the point worth a referee's eye is the tail t > 2/n of the mixture E[Xi(tw)] for weights -1 (Xi is a
  signed polynomial; r63 bounds it by W only, quoting Penrose). NUMERICS C: (lnZ - F2) n^2/Lambda^3 for circulant hosts at
  n=8..14 is O(1) and not growing (|.| <= 0.8, three of four cases <0.15). Consistent, not a test of the constant.
- r88 Theorem R: Delta(F1) <= 2L, Delta(U) <= L, y in [1/2,3], n>=1e6, L <= sqrt n/2. Used with F0 and (j-1)-regular U_j;
  y_j^0 between 1 and x so in [1/2,3] (PROVED by r95 Step 0; I re-derived the sign/monotonicity: b_k keeps sign of u since
  delta_k = x(1-e^{-sigma_k}) is O(eps (L-k) b) << |u|; E independently reproduces the recursion).
- r94 Lemma Ref: needs a Dirac-greedy U#_j avoiding F: min degree >= n-1-L-(j-2) >= n/2 holds. F-regularity enters only
  in Lemma F (A_j, B F-free); F in supp nu_L is L-regular. OK. r94's "c <= 1/n" slip: r95's correction (c <= 33.1/n)
  is right; the proof needs only 4h < 1/3000. Harmless.
- r87-r94 ν_L vs Seq: r87/r89/r88/r94 are all stated for Seq and say so explicitly; none claims ν_L. The conflation was
  only in r41 Sec.2 / r36 Sec.3 and r95 correctly isolates it. I found no second instance. r89's "link not re-derived"
  caveat is discharged by Lemma Link.

## 4. Lemma Link re-derived (PROVED + exact check)
Phi(U) = # PMs of K_n - U = Phi(0) zeta(U). P_Seq(M_1..M_L) = prod_j 1{M_j disjoint U_j}/Phi(U_j); nu_L is uniform on
disjoint tuples. So d nu/d Seq = prod_{j>=2} zeta(U_j) / E_Seq[.] exactly. (b): U_j and any (j-1)-regular U#_j have equal
c1,c2 hence equal F2 (c2 = -n(j-1)^2/2 + n(j-1)/4 checked by hand); r63 with omega=1, Lambda = j-1 gives
|ln zeta(U_j) - ln zeta(U#_j)| <= 2K(1)(j-1)^3/n^2; sum <= Delta_L, ratio of numerator/denominator gives 2 Delta_L.
Constant arithmetic (K L^2 (L-1)^2/(2 n^2)) fine. NUMERICS B (Fractions, (8,3), 197 820 tuples): identity
E_nu[x^T] = E_Seq[x^T W]/E_Seq[W] holds exactly, and nu != Seq: for fixed F, x=2, E_Seq=62.4267 vs E_nu=62.4539 (so the
r36 "cancel exactly" statement is indeed false, effect relative 4e-4 at n=8). At L=2 nu_L = Seq exactly (U_2 is a PM, zeta
constant); the discrepancy first appears at L=3.

## 5. Numerics summary (script)
A. exact nu_L x nu_L enumeration, (n,L) = (6,2),(8,2),(6,3),(8,3): factorial cumulants kappa1, kappa2 equal r95's
closed forms to 1e-9 (assert). n^2 Delta/L^4 in [-0.1, 1.9] over y in {1/2,2,3}.
B. above. C. above (r63 shape). D. L=1, exact big integers n = 20,40,80: n^2 Delta -> 0 (y=3: 0.149, 0.048, 0.020) so
L=1 is true with room; not covered by the proof chain.
E. own float recomputation of Psi at n=1e6: n^2(Psi - quad)/L^4 at L=333: 0.581 (x=2), 3.975 (x=3), -0.011 (x=1/2),
matching r95's 0.58 / 3.98. Orders and sign as claimed; no missing term (the L^3/n and L^2/n parts of kappa2 are
reproduced: ratio is flat from L=10 to 333).
Not tested: n >= 1e6 for the exact law (enumeration impossible), constants of r63/r88/r94, and the tail of Lemma I.

## 6. Step verdicts
| step | verdict |
|---|---|
| (R2*) statement match | CORRECT on y in [1/2,3]; GAP A (y>3), GAP B (L=1) |
| gap 4 not needed | CORRECT |
| r89 exposure identity | CORRECT (exact; r89's brute force) |
| r88 Thm R / r94 Lemma Ref, Lemma I hypotheses | CORRECT as used (not re-derived) |
| r63 per-factor bound | NOT RE-DERIVED; sole unrefereed pillar (quoted Penrose/Mayer, hand constants) |
| Lemma Link | CORRECT |
| Lemma F | CORRECT (algebra checked by r95; F2 additivity standard) |
| Lemma Psi | CORRECT (independent numerics) |
| error bookkeeping (r94 c<=1/n) | slip harmless, r95 fix right |

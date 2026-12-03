# r101: adversarial referee of r100 (extension of (R2*) chain to y in [1/2,Y])

Script: `v2/scripts/r101_check.py` (`python -I`, ~1 min, all asserts pass). Also re-ran `scripts/r100_ally.py`: "ALL r100 CHECKS PASSED", output identical to what r100 states
(A0(3)=266.0, A0(10)=95445, C(3)=8.834e4, C(10)=1.406e7, Psi worst ratio 0.949). Only this note and r101 script written.

## Verdict: ACCEPT WITH FIXES (no failing step found; fixes are wording/scope, listed below)
Labels: PROVED (checked by hand here) / NUMERICS / NOT RE-DERIVED.

## 1. Step-by-step
- **y<1/2 not needed** (PROVED): main.tex (R2*) has y = lambda^{-1}(1+O(L/n)), lambda in [c,1-c], so y in [1-o(1), (1+o(1))/c]; Y=2/c covers it. Correct.
- **r88 with kappa=Y^2** (checked against r88 steps 2-5): lower bound y^{a'} >= 1/Y^2 holds (true min is min(1/4,1/Y)), upper Y^2, pair count 2(Y^2-1)L1, |y-1|<=Y-1.
  Matches. NUMERICS (A0 explicit rational bound). I rescanned A0(n,L,Y) densely (~120 L values per n, n in {n0..1e30}, Y=3,5,10,20): max 266.0 / 3100 / 95445 / 3085885,
  attained at L=1, n -> infinity, i.e. exactly r100's grid values. No larger value off-grid. Still not a symbolic monotonicity proof (same status as r88).
- **r63 Lemma K'** (checked against r63 step (C) lines): A0 ell^2 = g0 Lam^2/(4n), g0 <= 7.77 w^2, so <= 1.94 w^2 Lam^2/n <= 1.95 when Lam <= sqrt(n)/w. Correct.
  Arithmetic 107.5+1.6+4.8+8.4=122.3 <= 125; 40.6 e^{1.95}+7.8 = 293.2 <= 294 (the Lam^2 terms are promoted to Lam^3 using Lam >= 1). Correct.
  Window term e^{7.8w^2 - 0.0067n} is negligible for n >= 6e4 w^2. Hosts have degree < 3L <= sqrt(n)/w, so the hypothesis is met. **r63 itself (quoted Penrose/Mayer, hand constants) is still unrefereed**: unchanged from r97.
- **r94 Lemma Ref / Lemma I**: only changes are kappa 9 -> Y^2, a_max = Y-1, K -> K_p. Lemma I side condition 4h<1/3000 and tail (4h)^{n/4}<=e^{-n}: I checked with the TRUE A0(n,L) (not the grid max) for ALL L in 1..Lmax,
  n in {n0, 3 n0, 1e8, 1e10}, Y in {3,5,10,20,100}: max 4h/(1/3000) = 0.095, 0.261, 0.317, 0.352, 0.333. Passes with margin >=2.8x.
- **r95 Step 0 / Lemma Link / Lemma F**: y-independent or monotone weaker; nothing to re-derive. Step 0 smallness x eps L <= 5e-4 holds (script P3).
- **Lemma Psi for x>3**: r100 labels it NUMERICS on a proved-form bound. Off-grid re-check (my C3: Y=5,10,20; n in {n0, 7e7}; L in {2,5,37,Lmax/3,Lmax}; x in {0.5,0.77,1.9,4.3,7.1,0.93Y,Y}):
  max ratio |Psi-P2|/(C_Psi L^4/n^2) = 0.903 <= 1. Margin is only ~10% and Psi is a finite float evaluation, not a proof for all (n,L,x). This is the weakest link (see fix 1).
- **No circularity, no use of gap 4 / (Z_R) / (T3).** The chain is r89 s1 exact identity at the single real y + r63 per-factor + r88/r94 + r95 Psi; none of these needs kappa_k (k>=3) or zero-freeness.

## 2. Fixes
1. Wording: r100's headline "PROVED" for y>3 should read "PROVED modulo (a) r63, (b) A0 grid, (c) Lemma Psi at x>3 verified numerically (worst ratio 0.95 on r100's grid, 0.90 off-grid)". r100's own Status line already says this; the Verdict item 2 does not. Small; made here.
2. Lemma Psi for x>3 should be proved symbolically (the 10% margin makes "should hold" unsafe if someone changes n0 or L-range). Not done here.
3. The `a = w if Y>=2 else 1` line in P4 is unused: harmless.

## 3. Does main.tex need gap 4 (kappa_k, k>=3)?
**No**, once r95+r100 hold. Uses in v2/paper/main.tex:
- l.2723 (R2*) in Prop `peel-cubic-cancels` (conclusion Var P_L/(E P_L)^2 -> 0 for L=o(n^{1/2})). Needs y in [1,~1/c] (lambda in [c,1-c]), 1<=L<=o(sqrt n), n->infty. Covered by r100 theorem (Y=2/c) for 2<=L<=sqrt(n)/(3w) and n>=n0(Y); n->infty and L=o(sqrt n) land inside that range eventually. L=1 below.
- l.2762-2790 (k=3 term of (R2*), "bounds on kappa_k for k>=4 and summing the tail remain open"): these remarks describe the *route via cumulants*; (R2*) itself is proved without them, so the remark should be rewritten, not the proof.
- l.2902, 2942 (r36 chain "kappa_k, k>=3" gap and r41 "Gaps 2-4"): historical; superseded for (R2*). Gap 4 is not discharged as a theorem about kappa_k, it is bypassed.
- Residual conditions: (R2*) in main.tex is stated "uniformly for y = lambda^{-1}(1+O(L/n))" for fixed c; r100 covers fixed c only (Y=2/c, n0(Y) depends on c). If main.tex claims lambda -> 0 or 1 with n, that is NOT covered. Also n must be even (r89/r94) -- matches perfect-matching setting.
- STATUS.md does not exist in this checkout; PLAN.md step 3 (r90: "bound kappa_k for k>=3") is obsolete for (R2*) and can be marked "bypassed by r95+r100".

## 4. L = 1
Covered by a short exact argument (PROVED; the chain needs L>=2 only because of r89). For L=1, nu_1 is uniform on perfect matchings, F1 fixed, T = |M1 cap M2|.
E C(T,k) = C(n/2,k) (n-2k-1)!!/(n-1)!! = (2^k k!)^{-1} prod_{i<=k}(1+1/(n-2i+1)) for k <= n/2 (else 0). Hence E y^T = e^{(y-1)/2}(1+O_y(1/n)) with explicit factorial cumulants kappa1 = n/(2(n-1)), kappa2 = m2 - m1^2 (m_k = k! E C(T,k)); the quadratic then matches to O(1/n), indeed numerically much better.
Exact check (C4, mpmath 80 digits, k<=200): n^2 * Delta(y), Delta = ln E y^T - (y-1)k1 - (y-1)^2 k2/2:
n=1e3: y=.5:-0.0000, 2:+0.0002, 5:+0.0108, 20:+1.1739; n=1e4: ...,+0.0011, +0.1146; n=1e5: +0.0001, +0.0114 (y=5, 20). So Delta ~ 1/n^3, -> 0 for every fixed y. (Truncation at k=200 is exact to the digits shown for y<=20, n>=1e3.) Hence L=1 is closed for y in [1/2,Y]. Note r89's claim sizes relative to (L^4/n^2) trivial at L=1.

## 5. Open after r101
- Lemma Psi at x>3 symbolic proof; r88 A0 monotonicity; r63 refereeing; main.tex text update (not touched here).
- Not checked: the n -> infty tail of the Psi claim beyond n=7e7/1e8 (only the grid).

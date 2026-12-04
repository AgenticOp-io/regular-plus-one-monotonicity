# r133b: referee of r100 (all-y (R2*) chain) and r129 (kappa_3, kappa_4)

Scripts re-run (all pass): `scripts/r100_ally.py` (output identical to r100/r101: A0(3)=266.0, C(3)=8.834e4, C(10)=1.406e7),
`v2/scripts/r105_psi.py`, `v2/scripts/r129b_switch.py` (parts A-D, D1-D3 certified). New: `v2/scripts/r133b_check.py` (box check, part 2).
Note: r100's note is `v2/notes/r100_ally.md` (not scripts/); its script is `scripts/r100_ally.py` (repo root).

## Part 1: r100
Verdict: SOUND WITH FIXES (one main.tex scope fix made; one input for Y > 3 is still numerics, flagged)

Read against: r63 s4 (lines 15-95), r88 constants via r100 P1/r110, r94 Lemma Ref/I, r95 ss1-4, r101, r105, main.tex Prop peel-cubic-cancels,
Remark r2star-status and Thm peel-second-moment-sqrt (l.2749-2880).

Line by line (r100_ally.md):
- l.8 (y < 1/2 not needed): y = lambda^{-1}(1+O(L/n)), lambda in [c,1-c]. Correct. main.tex's Theorem only uses y* in [1,Y].
- l.18-24 (r88 with Y): min y^{a'} over y in [1/2,Y], a' in [-2,2] is min(1/4, Y^{-2}) = Y^{-2} for Y >= 2. Max is max(4, Y^2) = Y^2. |y-1| <= Y-1 and the
  pair count 2(Y^2-1)L1 reduce to r88's 9, 81, 16 L1 at Y=3. Correct.
  **Polynomial in Y, checked analytically here.** From the script's formula, with xbar ~ Y^2 L, sU-(n-2) ~ (6Y^2-4)L and dmax ~ Y^4 L/n:
  pb - pL ~ (Y^4+6Y^2-4)L/n^2, so A0(Y) -> (Y-1)(Y^4+6Y^2-4) + (Y-1)^2 at L=1, n -> inf. At Y=3 this is 2*131+4 = 266, matching r110's
  "2*131+4". All corrections are relative O(Y^2 L/n) <= O(Y/sqrt n0). So A0 has degree 5 in Y, and the grid claim A0 <= 1.2 Y^5 is the right shape.
  **FLAG F1 (open, not local):** for Y > 3, A0(Y) is still only a grid evaluation (r100 P1 plus r101's dense rescan). r110's interval proof covers
  Y = 3 only. The grid also slightly undershoots the sup: at Y=3 the grid gives 266.0, r110 gives the sharp 266.11. That is harmless here, because
  Lemma I's 4h margin is >= 2.8x and C(Y) is asserted with slack. To discharge F1, rerun r110's u=1/n, a=L/n interval box with v=1/Y as a third
  variable, bounding A0/Y^5.
- l.26-31 (Lemma K'): checked against r63 l.70-81. A0 ell^2 = g0 Lam^2/(4n) <= 1.9425 w^2 Lam^2/n <= 1.95 when Lam <= sqrt(n)/w. Then
  40.6 w^2 e^{1.95} + 7.8 w^2 = 293.2 w^2 <= 294 w^2, and 107.5+1.6+4.8+8.4 = 122.3 <= 125.
  I scanned r63 for any other dependence on omega that is super-polynomial. There are three such terms: e^{7.8 w^2 - 0.0067n} (l.69),
  e^{2 w Lam/3 - 0.0271 n} and e^{1.04 w Lam} (l.62-65). All three are killed by n >= 6e4 w^2 and w Lam <= n/245, giving e^{-cn}.
  So K_p(w) = 125w^3 + 294w^2 is the whole w-dependence. Correct.
- Host degrees: Lemma F hosts have degree 2L-1 and Lemma Ref hosts have degree 2L+j-1 <= 3L-1. Both are <= sqrt(n)/w when L <= sqrt(n)/(3w).
  Link and U# hosts have omega = 1 and Lam <= L <= sqrt n. Correct.
- l.38 (Lemma Ref): a^2 <= max((Y-1)^2, 1/4) = (Y-1)^2. So 28.0001 -> 7.000028 (Y-1)^2 is correct.
- l.40-42 (Lemma I): c = A'L^2/n^2 <= A'/(9w^2 n) ~ Y^3/(9n) for large Y, so 4h < 1/3000 needs n >~ 1333 Y^3. 4000 Y^3 is safe.
  c decreases in n and increases in L, so P4's check at (n0, Lmax) is the worst corner. Correct.
- l.48-54 (Step 0, Lemma Psi): superseded by r105, which proves Psi for x in (3,Y] (re-run passes). **r100's "NUMERICS" label on Psi is stale.**
  The label is fixed in main.tex already (Remark r2star-status (i)). I added one line to r100's note pointing to r105/r133b.
- l.57-63 (restated theorem): every summand of C(Y) is polynomial. K_p has degree 3, C_Psi degree 4, and Lemma I's Y^2 A' degree 7. Each is
  increasing in Y, so the bound at Y covers all y in [1/2,Y]. Correct.
- **No silent use of gap 4.** r63 (cluster expansion, per factor), r88 (switching), r89 s1 (exact identity), r94 Lemma Ref/I (k-matching count
  plus switching), r95 Link/F/Psi and r105 never use kappa_k for k >= 3, (T3) or (Z_R). A grep finds gap 4 only in the "not touched" lines of
  r89 l.112 and r94 l.89. The k >= 3 content sits inside r63's per-factor remainder. Confirmed.
- L = 1: main.tex's Theorem uses the exact factorial moments, giving E y^T = e^{(y-1)/2}(1+O_Y(1/n)). That is enough for its exp(C L^2/n) claim.
  r101's O(n^-3) is numerics only and is not needed.

Fix made (local, certain): main.tex Remark r2star-status (ii) said A0 is "proved by interval arithmetic (r110)" without saying that this
covers Y = 3 only. It now says that A0(Y) for Y > 3 is a grid evaluation (F1).

## Part 2: r129 (kappa_3, kappa_4)
Verdict: SOUND (two wording points; no mathematical gap found)

- Identity (1): C(T,k) counts the k-sets in F1 ∩ F2, so E C(T,k) = sum_S P(S ⊂ F)^2. S_n-invariance makes P(S ⊂ F) = E N_tau/N_tau(K_n). Correct.
  The cumulant formulas k3 = 6a3 - 6a1a2 + 2a1^3 and k4 = 24(a4 - a1a3 - a2^2/2 + a1^2a2 - a1^4/4) are the u^3 and u^4 coefficients of
  log(1+sum a_k u^k). Correct, and also matched exactly by part B (7 cases, 3 of them with E#K3 or E#C4 nonzero).
- Linearity for k <= 4: I re-derived P4 = m(L-1)^2 - 3D and P3+K2 = P m0 + 3D by hand. Both are right, including the [uw] term. The other
  types are confirmed by brute force (part A, 4 random regular graphs with D, q > 0) and by the exact law (part B). These are identities on
  every L-regular F, so they hold in expectation. Correct.
- Switching lemma (l.42-47), every step checked:
  - Moves: x ∈ N_G(u)\{v} and M(x) ∈ N_G(v). The two conditions exclude at most h vertices each, so f >= N-2h-2.
  - Injectivity: x = M'(u) and y = M'(v).
  - Exact double count: the reverse move needs xy = M'(u)M'(v) ∈ G. So the image is exactly {uv ∉ M', M'(u)M'(v) ∈ G}.
  - eta: the bad event has at most (N-2)h pairs (x,y) with xy ∉ G. Each pair has P(ux, vy ∈ M) <= (1/(N-2h-1)) (1/(N-2h-3)), the second
    factor by the upper bound in G-u-x, whose complement still has degree <= h.
  - Implicitly needs N-2h-3 > 0, which holds in the range. Correct.
- Application to nu_L:
  - Conditional on the other matchings, M_a is uniform on the PMs of K_n minus an (L-1)-regular graph. Correct.
  - Upper bound: the index i on l.52 is 0-based (wording). Peeling classes one at a time is valid because each conditional bound is uniform.
  - Lower bound by induction: a class has at most 2 edges for C4, so N >= n-2 and eta(N) <= eta* = nL/(n-2L-3)^2. Then
    ell <= each per-step lower bound and ell <= u. That gives ell^{|S_a|}[ell^{k-|S_a|} - (k-|S_a|)(L-1)u^{k-|S_a|+1}] -
    ell^{|S_a|}|S_a|(L-1)u^{k-|S_a|+1} >= ell^k - k(L-1)u^{k+1}. Correct.
  - delta_max uses that M_1 is uniform: the M_1-marginal is S_n-invariant and S_n is transitive on PMs. Correct.
  - Q: the number of proper colourings is chi = (L-1)^4 + (L-1) = L(L-1)(L^2-3L+3), and chi >= L^4 - 4L^3. Correct.
  - D2: the upper side needs L((n/(n-2L-1))^4 - 1) <= 6, and the lower side needs L(1-X) + 4X <= 6 with X ∈ [0,1].
    Sympy checks each at L = s/3 only. **Wording:** both left sides increase in L (X decreases in L), so L = s/3 is the worst case. r129 does not
    say this; it is true by inspection.
- Section 3 certificate: I read `termwise`. The kappa denominators depend only on n (the K_n type counts), so sp.fraction gives den(n).
  The certificate's passing also confirms den > 0. j0 >= the maximal delta-degree (2). The bounds used are L^a <= L^{k+1}(s/3)^{a-k-1},
  0 <= delta <= L^3 n^2/(6(n-2s/3)^2) (valid since n-2L+1 >= n-2s/3), and |sigma| <= 6L^3. Shifting by s0 with nonnegative coefficients in t
  proves nonnegativity for s >= s0. Exact rationals throughout. Correct.
- **Numerics at moderate n** (`r133b_check.py`, exact Fractions, about 15 min). For even n in {400, 900, 2500, 1e4} and every integer
  L <= sqrt(n)/3, I took the sup over a 41-point grid of delta in [0, dmax] for kappa_3, and a 41x41 grid of (delta, |8Q-L^4| <= 6L^3) for kappa_4.
  The running sups were 3.23, 3.91, 4.33, 4.72 (bound 30) for |kappa_3| n^2/L^4, and 27.7 (n=900), 33.2, 38.8 (bound 600) for |kappa_4| n^3/L^5.
  The sups grow slowly with n, consistent with r129's termwise limits 220/9 and 1652/3. There is no sign of a sympy or certificate error.
  The margins are 6x and 15x at n=1e4.
- Not checked (and not used by the proof): the leading-order remarks on l.37-38 (5L^4/n^2; 3(L^4-8Q)^2/n^4).
- Scope reminders (all r129's own): (Z_R) is untouched, k >= 5 is not attempted, and (I_j) is bypassed rather than proved.

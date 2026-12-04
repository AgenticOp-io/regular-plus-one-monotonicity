# r117: config-split made well posed. Outcome: PARTIAL (exact reduction; no proof in the Chernoff range, no refutation)

STATUS (2026-12-03): PARTIAL. CS-can is the version the paper needs. Prop R reduces it exactly to (iii'_D) + (Z2) + (A2), all open.
The fixed-(1,1) version is refuted for every coupling (support obstruction). Bounded-degree TV grows with n (n=6,8,10), as expected.

Script: `scripts/r117_config_split.py`. It runs exact Fractions at n=6 with asserts, then Monte Carlo at n=8 and n=10. Run it as
`python -I scripts/r117_config_split.py [hosts] [ns]`, which prints PASS. ns is a comma-separated list of n values; the default is 8,10.
The default is 600 hosts per cell, about 3 minutes; the table below used 6000 (the n=10 part alone takes about 40 minutes).

Notation. X = G*_0 ~ G(n,p). Omega_k(Y) is the set of k-factors of Y, and N_k = |Omega_k|.
Z_d(F) = N_d(F). nu_k is the uniform k-factor of X conditioned on N_k(X) >= 1, as in thm:selection-reduces.
Omega_d^+(X) = {G in Omega_d(X) : N_m(X\G) >= 1}, N_d^+ = |Omega_d^+|.

## 1. Two well-posed statements

**(CS-pi)**, any coupling. Let pi be a law of (G, X) with X ~ G(n,p) and G ~ mu_d. On the event {G subset X, N_m(X\G) >= 1},
draw H uniform in Omega_m(X\G), and let L^pi be the law of F = G u H. Claim: dTV(L^pi, mu_D) -> 0.
This is the old wording with the BIM25 sandwich left as a black box. L^pi depends on pi.

**(CS-can)**, canonical peel. Draw G uniform in Omega_d^+(X) on {N_d^+ >= 1}, then H uniform in Omega_m(X\G).
Let L^can be the law of F. Claim: dTV(L^can, mu_D) -> 0 for d -> inf, m = Theta(sqrt(d log n)), p = (1+eps0)d/n.
main.tex conj:config-split now states this version.

The r113 variant draws G uniform in Omega_d(X) and drops failed pairs. That reweights each host by N_d^+/N_d. It agrees with CS-can
whenever P(Omega_d^+ != Omega_d) -> 0, but it differs at n=6. The script reproduces r113's numbers for that variant
(1/7, 0.0302, 0.0546, and G-marginal 0.040).

## 2. Which version the paper needs (PROVED, short arguments)

- Item (iv) of thm:selection-reduces is the triangle inequality TV(L, mu_D) <= TV(L, nu_D) + TV(nu_D, mu_D), and it holds for any L.
  The only route to its hypothesis in the paper is the three peel-weight flatnesses of sec:peel-gaps. Flatness 1 is the canonical
  posterior, so the paper's program is CS-can.
- **Lemma 1** (a posterior close to canonical forces (iii') at degree d). Suppose pi has G ~ mu_d and
  E_X dTV(pi(G in . | X), Unif Omega_d(X)) -> 0. Then dTV(mu_d, nu_d) -> 0.
  Proof: the G-marginals are mu_d and nu_d, the marginal TV is at most the averaged conditional TV, and the failure events are o(1).
  So the flatness route for CS-pi already contains item (iii') at degree d. It is not weaker than CS-can.
- **Lemma 2** (gluing). The canonical G-marginal is lambda := the host average of Unif Omega_d^+(X).
  If CS-can holds and dTV(lambda, mu_d) -> 0, then there is a coupling with G ~ mu_d, F ~ mu_D and P(G subset F) -> 1.
  Proof: compose (G', F') = canonical peel with the maximal-coupling kernels G' -> G and F' -> F.
  Then P(G not subset F) <= dTV(lambda, mu_d) + dTV(L^can, mu_D).
  That inclusion coupling is the object the conjecture exists for.
- The canonical G-marginal really differs from mu_d. Exact values at K_6, d=2: dTV(lambda, mu_2) = 0.0557, 0.0400, 0.0212 at
  p = 1/2, 2/3, 4/5. For comparison dTV(nu_2, mu_2) = 0.0164, 0.0128, 0.0054.

## 3. Exact structure of CS-can (PROVED; checked exactly at n=6)

- **(a) Host law.** L^can(F | X) = W_X(F) / N_d^+(X), where W_X(F) = sum over G in Omega_d(F) of 1/N_m(X\G).
  Also sum_F W_X(F) = N_d^+(X).
  Proof: any G in Omega_d(F) lies in Omega_d^+(X), because F\G is an m-factor of X\G. Each G in Omega_d^+ has exactly
  N_m(X\G) extensions. The script checks the identity on every one of the 2^15 hosts for each (d,m).
- **(b) RN form**, the analogue of prop:iii-averaged. Define b(F) = E[W_X(F)/N_d^+(X) | F subset X]. Then
  dL^can/dmu_D = b / b_bar, so CS-can is equivalent to b(F)/b_bar -> 1 in L^1(mu_D).
  b depends only on the isomorphism type of F. So L^can is S_n-invariant, and it equals mu_D exactly when S_n is transitive on Omega_D.
  The same holds for any S_n-equivariant pi. TV can therefore be computed over isomorphism types, and that is how the script computes it.
- **(c) Support obstruction**, valid for every coupling. F\G is an m-factor, so Z_d(F) >= 1, and hence
  dTV(L^pi, mu_D) >= mu_D(Z_d = 0).
  At fixed (d,m) = (1,1) this lower bound tends to 1. The short odd-cycle counts of a uniform 2-regular graph are asymptotically
  independent Poisson(1/(2k)), and the sum of 1/(2k) over odd k diverges.
  So **the fixed-degree (1,1) statement is false for every coupling**, and the hypothesis d -> inf cannot be dropped.
  In the Chernoff range this bound is harmless: thm:factor-moment gives relvar(Z_d) -> 0 under mu_D, hence mu_D(Z_d = 0) -> 0.
- **(d) Reduction to three named inputs (Proposition R).** Let c(X) be any host constant and U = W_X(F)/c(X) with F ~ Unif Omega_D(X).
  If delta_X = E[|U - 1| given X], then the per-host TV(L(.|X), Unif Omega_D(X)) is at most delta_X/(1 - delta_X).
  Averaging over hosts, with the event {N_D >= 1, N_d^+ = 0} absorbed because U = 0 there, gives this:
  if E_{nu_D}|W/c - 1| -> 0, then dTV(L^can, nu_D) -> 0.
  Write W = Z_d(F) * A(F), where A(F) is the mean of 1/N_m(X\G) over G in Omega_d(F). Take c = z * alpha(X). Then
  E|W/c - 1| <= ||Z_d/z - 1||_2 * ||A/alpha||_2 + ||A/alpha - 1||_1. Therefore CS-can follows from three inputs:
  1. **(iii'_D)** dTV(nu_D, mu_D) -> 0. This is the paper's open item (iii'), the lower tail of N.
  2. **(Z2)** E_{nu_D}(Z_d/z - 1)^2 -> 0 for some constant z. This is thm:factor-moment, but under nu_D instead of mu_D.
     TV closeness transfers convergence in probability, not L^2, so (iii'_D) together with factor-moment gives (Z2)
     only in probability.
  3. **(A2)** E_{nu_D}(A/alpha(X) - 1)^2 -> 0. This is residual inverse-count flatness on reverse-peel pairs
     (F uniform in Omega_D(X), G uniform in Omega_d(F)). It is the paper's flatness 2 under that law.

  Flatness 1 is no longer an input, because CS-can builds it in. Flatnesses 2 and 3 become (A2) and (Z2).
  In this form all three are inputs; none is proved here.

## 4. Numbers: does the TV go to 0 as n grows?

Fixed (d,m), bounded degrees. Two p-series: rho = D/(p(n-1)) = 3/4 (constant host surplus, as in rem:iii-uniform-vs-averaged), and p = 1/2.
- L = dTV(L^can, mu_D) and nuD = dTV(nu_D, mu_D).
- LnuD = dTV(L^can, nu_D).
- LZt = dTV(L^can, Zt), where Zt is the per-host Z_d-tilt of Unif Omega_D(X). Zt is what L^can would be if 1/N_m(X\G) were flat, so LZt measures (A2).
- tilt_mu = (1/2) E_mu |Z_d/E Z_d - 1|, computed exactly. It is the fixed-degree size of the Z_d effect.
- The Monte Carlo has 6000 hosts per cell and Rao-Blackwellises each host: it computes the exact conditional law per host.
- floor = TV(half A, half B)/2 estimates the noise in each MC TV. The n=10 D=3 cells count unseen types at their mu mass.

n=6 is exact (p in {1/2, 2/3, 4/5}, range shown). n=8 and n=10 are MC, 6000 hosts per cell; floor in brackets.

| (d,m) | n | series | L | nuD | LnuD | LZt | tilt_mu | floor [L] |
|---|---|---|---|---|---|---|---|---|
| (1,1) | 6 | exact | 0.1429 | 0.005-0.016 | 0.126-0.137 | 0 | 1/7 = 0.1429 | - |
| (1,1) | 8 | rho=3/4 / p=1/2 | 0.1916 / 0.1916 | 0.0228 / 0.0112 | 0.169 / 0.180 | 0.0017 / 0.0002 | 0.1916 | 0.0055 / 0.0049 |
| (1,1) | 10 | rho=3/4 / p=1/2 | 0.2358 / 0.2358 | 0.0160 / 0.0047 | 0.220 / 0.232 | 0.0062 / 0.0009 | - | 0.0110 / 0.0012 |
| (1,2) | 6 | exact | 0.008-0.032 | 0.002-0.005 | 0.013-0.034 | 0.004-0.009 | 2/35 = 0.0571 | - |
| (1,2) | 8 | rho=3/4 / p=1/2 | 0.0668 / 0.0454 | 0.0163 / 0.0101 | 0.051 / 0.043 | 0.0047 / 0.0048 | 0.0713 | 0.0054 / 0.0196 |
| (1,2) | 10 | rho=3/4 / p=1/2 | 0.0743 / 0.0726 | 0.0250 / 0.0186 | 0.054 / 0.061 | 0.0061 / 0.0060 | - | 0.0117 / 0.0082 |
| (2,1) | 6 | exact | 0.008-0.026 | 0.002-0.005 | 0.013-0.028 | 0.003-0.015 | 2/35 = 0.0571 | - |
| (2,1) | 8 | rho=3/4 / p=1/2 | 0.0499 / 0.0420 | 0.0113 / 0.0106 | 0.040 / 0.033 | 0.0087 / 0.0075 | 0.0713 | 0.0103 / 0.0196 |
| (2,1) | 10 | rho=3/4 / p=1/2 | 0.0699 / 0.0671 | 0.0244 / 0.0163 | 0.050 / 0.057 | 0.0044 / 0.0055 | - | 0.0214 / 0.0120 |

(tilt_mu at n=10 was not computed: exact enumeration of mu_3 at n=10 is out of reach here.)

Reading:
- In every (d,m), L grows with n (n=6 -> 8 -> 10). At (1,1), L equals tilt_mu exactly. This is the support obstruction: a 2-regular F has exactly 2^{#even cycles} perfect matchings when all its cycles are even, and 0 otherwise.
- LnuD (Z_d plus inverse-count effect) is most of L. nuD is small and inside a few floors.
- LZt is below the MC floor at n=8 and n=10, so (A2) is not visible at these sizes. At n=6 (exact), it is nonzero but at most 0.015.

## 5. Verdict

- PROVED: the precise statements; which one the paper needs (CS-can, plus (iii') at degree d for the final inclusion coupling,
  Lemmas 1 and 2); the exact host law, RN form, S_n-invariance and the single-orbit case; the support obstruction. The support
  obstruction refutes the fixed (1,1) version for every coupling. Proposition R reduces CS-can to (iii'_D) + (Z2) + (A2).
- NOT PROVED: CS-can on any Chernoff-scale range. Each of (iii'_D), (Z2) and (A2) is open. (Z2) under mu_D is thm:factor-moment;
  moving it to nu_D needs L^2 control that TV closeness does not give.
- NOT REFUTED: at bounded degree the TV does not decay in n. That is expected: Z_d is not concentrated at fixed D
  (small-subgraph conditioning). The numbers cannot see d -> inf, which is what the conjecture is about.
- Numerically, (A2) looks like the easy part: LZt is at the noise floor, so most of the gap comes from Z_d.
- Blocked routes (PROGRAM.md) were not retried.

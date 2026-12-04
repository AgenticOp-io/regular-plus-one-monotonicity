Outcome: AUDIT. Verdict: conj:config-split is PLAUSIBLY TRUE as a host-averaged statement in its regime, but the per-host
inputs every reduction so far relies on ((A2), (N1), Lemma T's second term, probably H1) are heuristically FALSE in that regime.
No existing data point tests d -> infinity. Not proved, not refuted.

# r146: is conj:config-split true in its regime?

Script `scripts/r146_truth.py` (`python -I r146_truth.py [nmaxA=40] [S_B=300]`, about 5 min, asserts, prints PASS). Raw output: `scripts/r146_out.txt`.
Regime (main.tex:225): d -> inf, m = Theta(sqrt(d log n)), D = d+m, host X ~ G(n,p), p = (1+eps0)d/n, eps0 = C3 (log n/d)^{1/3}.
Notation: host degree Delta ~ (1+eps0)d. Surplus over the factor: Delta - D ~ eps0 d - m ~ eps0 d (because m/d << eps0).
Degree of the residual X\G: s := Delta - d ~ eps0 d. Host degree spread: sigma ~ sqrt(d). In the regime, 1 << sigma << s << D.

## 1. Evidence table (every number in the listed notes)

"bdd" means d is bounded, so the point CANNOT test the conjecture. main.tex and r117 3(c) say the distance does not decay at bounded d
(the Z_d = 0 support obstruction, the Z_d tilt).

| source | quantity | (n, d, m) or D | p / host | exact/MC | value | trend the note claimed | bdd? |
|---|---|---|---|---|---|---|---|
| r113 | TV(L r113-variant, mu_D) | 6, (1,1) | 1/2, 2/3 | exact | 1/7 | - | bdd |
| r113 | same | 6, (1,2) | 1/2, 2/3 | exact | .030 / .034 | - | bdd |
| r113 | same | 6, (2,1) | 1/2, 2/3 | exact | .055 / .050 | - | bdd |
| r117 s4 | TV(L^can, mu_D) | 6 / 8 / 10, (1,1) | rho=3/4 and 1/2 | exact / MC 6000 hosts | .143 / .192 / .236 (= tilt_mu) | GROWS with n | bdd |
| r117 s4 | same | 6 / 8 / 10, (1,2) | same | exact / MC | .008-.032 / .045-.067 / .073-.074 | grows | bdd |
| r117 s4 | same | 6 / 8 / 10, (2,1) | same | exact / MC | .008-.026 / .042-.050 / .067-.070 | grows | bdd |
| r117 s4 | TV(nu_D, mu_D) | 6 / 8 / 10, D=2,3 | same | exact / MC | .002-.016 / .010-.023 / .005-.025 | "small, inside a few floors" (MC floor .005-.02) | bdd |
| r117 s4 | LZt (the A2 part) | 8, 10 | same | MC | .0002-.0087 | below MC floor | bdd |
| r117 s2 | TV(lambda, mu_2) (G-marginal) | 6, d=2 | 1/2, 2/3, 4/5 | exact | .0557, .0400, .0212 | - | bdd |
| r117 s2 | TV(nu_2, mu_2) | 6 | 1/2, 2/3, 4/5 | exact | .0164, .0128, .0054 | - | bdd |
| r122 | E Z^2/(EZ)^2 under mu_3, nu_3 | 6, 8, D=3 | 1/2, 2/3 | exact / MC 400 | 1.026-1.035 vs exp(S)=1.0347 | nu ~ mu | bdd |
| r130 | chi2(nu_3, mu_3); sup abs(g-1) | 6 | 1/2, 2/3, 4/5 | exact | 2.3e-4, 1.4e-4, 3.1e-5; .037, .029, .014 | falls with p | bdd |
| r131 | TV of (T), (T,C4,C5) stats, nu vs mu | 12, 14, D=3 | 1/2 | MC 400 | at null (res. ~.05) | no detectable gap | bdd |
| r132 | R = E_nu(A/alpha-1)^2 | 6 / 8 / 10, (1,1) | 1/2 (10: 2/5) | exact / MC 25 hosts | 7.4e-3 / 1.18e-2 / 1.7e-2 | GROWS with n (STATUS: "like the TV") | bdd |
| r132 | same | 6 / 8 / 10, (1,2) | same | same | 4.0e-4 / 7.4e-3 / 9.7e-3 | grows (x1.5 to x20 per +2) | bdd |
| r132 | same | 7 / 8, (2,2) | 1/2 | exact | 7.4e-4 / 2.8e-3 | grows | bdd |
| r135 | chi2(nu_D, mu_D); TV | 8, D=3,4 | 1/2, 2/3 | exact | 1.2e-3-2.2e-3; .013-.018 | "says nothing about asymptotics" | bdd |
| r137 | chi2_M (fixed edge count) | 6-8, D=2,3 | dens. 1/2, 3/4 | exact | 1e-8..4e-3 | falls with density, flat in n at D=2 | bdd |
| r137 | chi2_M paired MC | 10, 12, D=2,3 | dens. 1/2 | MC | all consistent with 0 and with 1e-2 | unresolved | bdd |
| r140 | true TV(nu_D, mu_D) | 6 (D=2,3), 7 (D=2) | 1/2, G(n,M) | exact | .0164, .0053, .0106 | chain loose (.16-.67) | bdd |
| r138, r145 | - | - | - | - | no numerics | - | - |

Every data point has D <= 4 and n <= 14. Not one point has d growing, let alone m ~ sqrt(d log n) with eps0 d >> m.
The STATUS r132 remark is right: R grows with n at fixed (d,m), just as the TV does. Sec. 2(c) gives a mechanism by which
R keeps growing even when d -> inf. Nobody had separated "bounded-d saturation" from "extensive growth" before.

## 2. Heuristic (SSC plus Bethe; not proved)

(a) nu_D vs mu_D. Per host, nu_D(.|X) is exactly uniform on Omega_D(X), so the only F-dependence is h(F) = E[1/N_D(F u R)], with
R ~ G(n,p) off F. By Lemma H (r135), the edge count cancels exactly. The degree sequence of X given F is D + deg R, and its law
depends on F only through the forbidden pairs (weakly). So F enters through its cycles. N_D(X) ∝ prod_k (1+delta_k)^{C_k(X)}, with
delta_k = (-1/(Delta-1))^k (r122's transfer-matrix value: correlation -1/(Delta-1) at each host vertex, independent of the target D).
Hence h(F) ∝ prod_k (1+delta_k)^{-C_k(F)}. For F ~ mu_D with C_k(F) ~ Po((D-1)^k/(2k)):
  chi2(nu_D, mu_D) ~ sum_{k>=3} (D-1)^k / (2k (Delta-1)^{2k}) ~ 1/(6 D^3)  (Delta ~ D),  dTV ~ (1/2) sqrt(2/pi) sqrt(chi2) ~ 0.16 D^{-3/2}.
This tends to 0, at the polynomial rate D^{-3/2}. At bounded D with Delta ~ D it is a nonzero constant (about .07 at D=3 for n -> inf).
That is consistent with the small, noisy values at n <= 14 (those had Delta >> D).
The mixed X-cycles (some F-edges, some R-edges) contribute O(1/n) relative to this. Any lower-tail (N small) effect is host-only and cancels in the ratio.

(b) Z_d tilt. L^can(F|X) ∝ Z_d(F) A(F). Z_d(F) ∝ prod (1+delta'_k)^{C_k(F)} with delta'_k = (-1/(D-1))^k (r122, relvar ~ 1/(6D^3)).
The nu tilt (1+delta_k)^{-C_k} and the Z_d tilt nearly cancel. The combined per-cycle factor is (1+delta'_k)/(1+delta_k), with
coefficient ~ (-1)^k k (Delta-D) / D^{k+1}. So the cycle part of TV(L, mu_D) is O(eps0 D^{-3/2}), even smaller than (a).
Both pieces -> 0.

(c) The A part, and what is NEW: an extensive per-host term. At a FIXED irregular degree sequence, a factor count is not a
function of degrees plus cycles. Bethe / max-entropy (x_u sum_{v~u} x_v = m, log N ~ -m sum log x_u) gives a degree-correlation term
  log N_m(Y) ∋ (2m / s^3) * sum_{uv in Y} t_u t_v,   t_v = deg_Y(v) - s,
whose fluctuation over graphs Y with the same degree sequence is sqrt(n s) sigma^2. Hence Var log N_m = Theta(n m^2 sigma^4 / s^5).
- Within a host, G -> X\G keeps the degree sequence deg_X - d (spread sigma ~ sqrt d, mean s ~ eps0 d), but changes which edges remain.
  So Var_G(log N_m(X\G) | X) ~ n m^2 d^2/(eps0 d)^5 ~ n (log n)^{-2/3} d^{-1/3}, which tends to infinity unless d >~ n^3. That covers the whole regime.
  The same holds for A(F) across F in Omega_D(X): log A(F) ~ -(2m/s^3) sum_{uv in X\F} t_u t_v + host constant, with sd ~ sqrt(n) d^{-1/6} (log n)^{-1/3}.
- Consequences: (A2) (R -> inf, not 0), (N1) and r138 M2, and the second term of r140 Lemma T (E|N_m/nbar - 1| -> 2) all FAIL in the regime.
  Prop R and Lemma T cannot close CS-can there. This is the same type of lognormal non-concentration as Gao 2013, but driven by
  degree correlations instead of the edge count, and it does not cancel within a host.
- r140's H1 (relvar of N_D over hosts with a fixed degree sequence) has the same structure, with varying targets. The rough order is
  n eps0^2/d, so it probably fails for d << n^{3/5}. This is lower confidence and should be checked.
- Host-averaged: L^can(F) = E_X[W_X(F)/N_d^+(X)]. The tilt is a functional of R = X\F and its own degrees, and R's law depends on F
  only through forbidden pairs. After averaging, F enters through the non-top spectrum of A_F (the top eigenvector, 1, is host-only).
  The expansion parameter is (2m sigma^2/s^3) * 2 sqrt(D) ~ (c/C3^3) (log n)^{-1/2}. Perturbatively that leaves an F-tilt with
  chi2 ~ (log n)^{-3}: it tends to 0, but only polylogarithmically. Whether the expansion survives a per-host tilt of size
  exp(+-sqrt n) is NOT clear. That is the one place where the conjecture could fail with d -> inf.

(d) Gao 2013 and (iii'_D). In G(n,p), N_D is lognormal (edge-count fluctuation); in G(n,M) it is concentrated over a range.
TV(nu_D, mu_D) does not need N concentrated. It needs only that h(F) = E[1/N | F subset X] be flat in F (Lemma H removes the edge
count exactly), so the lognormality is irrelevant to (iii'_D). By the same token, (iii'_D) does not need H1: H1 asks for host
concentration, which (c) suggests is false.
r140 Lemma S, with its rv_s = relvar under Q_s, is then the wrong tool. A proof of (iii'_D) should compare 1/N across F at the same host
noise (coupling R), not bound N's spread.

Predicted orders: dTV(nu_D, mu_D) ~ 0.16 D^{-3/2} (+ O(1/n)).
dTV(L_{d,m}, mu_D) ~ O(eps0 D^{-3/2}) + (averaged-A term, perturbatively ~ (log n)^{-3/2}) + TV(nu_D, mu_D). All tend to 0 if (c) is perturbative.

## 3. Experiments

### A. Exact family with d -> inf (D = n-3, complement 2-regular), dTV(nu_D, mu_D)
F subset X iff Y0 = K_n\X subset C = K_n\F (2-regular), and N_D(X) = #{2-regular C' containing Y0} = N(a0,a1,a2), where (a0,a1,a2)
are the counts of Y0's isolated vertices, single edges and longer paths. This uses a 3-term recursion (Nrec), brute-force checked for n <= 8.
nu_D(C) ∝ sum_{y subset C} q^|y| p^{n-|y|}/N(y) is a product over the cycles of C (arc generating functions), evaluated over all cycle types.
Checked against the definition (all 2^15 hosts, n=6, p=1/2 and 2/3, exact Fractions), and float == exact at n=7, 9, 11. No MC, so no error bars.
Limitation: the surplus Delta - D <= 2 is bounded and the host is near-complete, so this is NOT the Chernoff regime. It is the only exact
d -> inf data in the repo.

dTV(nu_D, mu_D), exact (all cycle types of the 2-regular complement). Full table in `scripts/r146_out.txt`.

| n (D=n-3) | p=1/2 TV | chi2 | n*TV | p=2/3 TV | chi2 | n*TV | p=1/3 TV | chi2 | n*TV |
|---|---|---|---|---|---|---|---|---|---|
| 6  | 5.31e-3 | 2.30e-4 | .032 | 4.17e-3 | 1.42e-4 | .025 | 4.32e-3 | 1.52e-4 | .026 |
| 10 | 9.49e-4 | 8.49e-6 | .009 | 1.75e-3 | 1.86e-5 | .017 | 1.57e-3 | 1.51e-5 | .016 |
| 16 | 7.88e-4 | 5.29e-6 | .013 | 1.73e-3 | 2.39e-5 | .028 | 3.63e-4 | 1.26e-6 | .006 |
| 20 | 8.29e-4 | 5.57e-6 | .017 | 1.49e-3 | 1.79e-5 | .030 | 2.10e-4 | 6.06e-7 | .004 |
| 28 | 7.10e-4 | 4.09e-6 | .020 | 1.08e-3 | 9.44e-6 | .030 | 2.71e-4 | 6.54e-7 | .008 |
| 36 | 5.68e-4 | 2.65e-6 | .020 | 8.07e-4 | 5.35e-6 | .029 | 2.76e-4 | 6.31e-7 | .010 |
| 40 | 5.09e-4 | 2.13e-6 | .020 | 7.11e-4 | 4.16e-6 | .028 | 2.66e-4 | 5.82e-7 | .011 |

Reading: n*TV has settled at p=1/2 (.020 for n=28..40) and p=2/3 (.030 -> .028), so there dTV(nu_D, mu_D) = Theta(1/n) = Theta(1/D) -> 0
and chi2 ~ 1/n^2. At p=1/3 it has NOT settled: TV fell to 2.1e-4 at n=20, rose to 2.8e-4 at n=32 and is falling again by n=40 (n*TV still
climbing .004 -> .011). So TV -> 0 at p=1/3 is supported but the rate is not identified. Every curve is non-monotone for n <= 24, which is pre-asymptotic.
All values are 1e-3 or smaller, far below the bounded-d values of section 1.
Here the tilt is a composition effect of the complement's short cycles, which moves log N by O(1/n). (a)'s D^{-3/2} cycle term is
far smaller at this density. So (iii'_D) holds along the only exact d -> inf sequence available, at rate 1/D.

### B. Mechanism test for 2(c): log N_1 at a fixed degree sequence
Random simple bipartite graphs, exactly uniform given both degree sequences; exact permanents via an int64 subset DP.
Comparison: regular (all 4) against irregular (half 3, half 5, same mean). "Bethe" is the Sinkhorn scaling estimate
-sum log x - sum log y + sum (1-b) log(1-b). It sees only scaling, i.e. degree correlations, not cycles.

MC: S=300 graphs per row; the +- is the s.e. of the variance. corr = corr(log perm, Bethe).

| n per side | regular 4: Var log perm | Var/n | irregular 3/5: Var log perm | Var/n | Var(log perm - Bethe) | corr |
|---|---|---|---|---|---|---|
| 8  | 0.0002 | 3e-5 | 0.0149 +- .0012 | 1.9e-3 | 0.0028 | 0.93 |
| 10 | 0.0006 | 6e-5 | 0.0178 +- .0015 | 1.8e-3 | 0.0023 | 0.93 |
| 12 | 0.0008 | 6e-5 | 0.0257 +- .0021 | 2.1e-3 | 0.0034 | 0.93 |
| 14 | 0.0009 | 6e-5 | 0.0354 +- .0029 | 2.5e-3 | 0.0034 | 0.95 |
| 16 | 0.0014 | 9e-5 | 0.0451 +- .0037 | 2.8e-3 | 0.0045 | 0.95 |
| 18 | 0.0015 | 8e-5 | 0.0433 +- .0035 | 2.4e-3 | 0.0038 | 0.96 |
| 20 | 0.0015 | 7e-5 | 0.0594 +- .0049 | 3.0e-3 | 0.0051 | 0.96 |

(Regular corr is undefined: the Bethe estimate is constant on a regular degree sequence.)

Reading: at a fixed irregular degree sequence, Var log perm grows at least linearly (Var/n rises from 1.9e-3 to 3.0e-3 over n=8..20),
and 90% or more of it is the Bethe/scaling term (corr .93-.96, residual about 1/10 of the total). The regular control is 20-40x smaller and
Var/n is flat there. This is the mechanism 2(c) proposes: an extensive, degree-correlation-driven fluctuation of the count at a fixed degree
sequence, absent in the regular case. It is a bipartite proxy at bounded degree. It supports 2(c) qualitatively, not its constant.

## 4. Verdict (6 lines)
1. Likely TRUE as stated (host-averaged), for d -> inf. The cycle tilts of nu_D and L are O(D^{-3/2}) and partly cancel. The exact D = n-3 family gives TV(nu_D, mu_D) ~ 0.02/D.
2. The proof programme is aimed wrong. (A2), (N1), Lemma T term 2 (and probably H1) are per-host flatness claims, and they FAIL in the regime: log N_m(X\G) has an extensive Theta(n m^2 sigma^4/s^5) variance at a fixed degree sequence (heuristic 2(c), supported by B).
3. The only plausible failure mode with d -> inf is that the host-averaged degree-correlation tilt (parameter ~ (log n)^{-1/2}) is non-perturbative against a per-host tilt of size exp(+-sqrt n). If it is perturbative, TV -> 0 only polylogarithmically in n.
4. No data point in r113-r140 has d growing. "TV and R grow with n" at bounded (d,m) is the expected bounded-d saturation plus, for R, the extensive term in 2(c).
5. Do not spend more rounds on (A2)/(N1)/Lemma T. Any proof must average over R (couple 1/N across F at the same host noise) before using flatness.
6. Most informative next computation: Var_G(log N_m(X\G) | X) for G uniform in Omega_d(X), at fixed (rho = D/Delta, m/s), for n = 10..20 and at least two degree spreads (compiled counter). It decides whether 2(c) is real in the actual model: linear in n means the per-host inputs are dead.

## Not done
- No proof of anything. 2(a)-(c) are heuristics (SSC transfer matrix, Bethe linearisation). The constant in 2(c) and the H1 order are unchecked.
- L_{d,m} was not computed in the d -> inf family. The c=2, m=1 case needs 3-regular complements containing Y0 (no cheap recursion). The c=1, m=1 case gives L = mu_D exactly (single orbit), which is trivial.
- No data in the Chernoff regime (surplus -> inf, << D). Experiment A has bounded surplus. Experiment B is a bipartite proxy for N_m(X\G), not the model itself.
- main.tex not edited.

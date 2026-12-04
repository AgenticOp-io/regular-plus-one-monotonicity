Outcome: PARTIAL, but the wall moves. The inverse-moment lemma itself (L^2 form: J -> 1, chi^2 -> 0) is NOT proved. Two elementary lemmas
(S and T below, PROVED, exact checks pass) show that neither (iii'_D) nor the M3 part of (A2) needs it: both reduce to SECOND moments of
counts under null laws (no 1/N, no lower tail). What is still missing is stated in sec 5 as (H1), (H2), (N1).

Script: `v2/scripts/r140_inv_moment.py` (`python -I`, ~11 s, asserts, PASS). Output: `v2/notes/r140_out.txt`.

# r140: inverse moments of factor counts

## 0. The object and what was asked
Null host law Q (any finite law on graphs), N(X) = number of structures (D-factors) in X, Y = N/E_Q N, P = Q(N>=1), rv = Var_Q N/(E_Q N)^2.
- conditioned law nu: X ~ Q given N>=1, F uniform in Omega(X).   nu(X,F) = Q(X) 1{F in X} / (P N(X)).
- planted law pl: pl(X,F) = Q(X) 1{F in X} / E_Q N. Its X-marginal is the N-size-biased Q; given X, F is uniform in Omega(X).
The "inverse moment" of r137/r138 is J := E_Q[E_Q N / N; N>=1] (r138's J(X) is this with Q = Unif Omega_d(X), N = N_m(X\G)).
The paper's prop:target-cn already has the first identity below; prop:target-cn also shows that for Q = G(n,p) at p=(1+eps)D/n,
rv = E[p^{-K}] - 1 = exp(Theta(Dn)), so nothing Chebyshev-like about Q = G(n,p) can work. Everything below uses a finer Q.

## 1. Lemma S (size bias; PROVED)
(a) E_pl[E_Q N / N] = P.   (b) E_pl[(E_Q N / N)^2] = J.   (c) dTV(nu, pl) = (1/2) E_Q[|1/P - Y|; N>=1] <= (1/2)(Q(N=0) + E_Q|Y-1|) <= (1/2)(rv + sqrt rv).
Proof. E_pl f(X) = E_Q[Y f(X)]; take f = 1/Y and f = 1/Y^2 on {N>=1}. For (c), sum |nu - pl| over F in Omega(X) gives Q(X) N |1/(PN) - 1/E_Q N|
= Q(X)|1/P - Y|; then |1/P - Y| <= (1/P - 1) + |Y - 1|, and Q(N>=1)(1/P - 1) = Q(N=0) <= rv/(1+rv) (Cauchy-Schwarz: (EN)^2 <= P E N^2),
E|Y-1| <= sqrt rv.  QED
Reading: the inverse moment J is exactly the planted SECOND moment of E_Q N/N, while TV (an L^1 statement) only needs the planted FIRST
moment, which is exact (a) and costs only the null second moment (c). Any bounded functional of (X,F) transfers between nu and pl at cost 2 dTV.

Exact checks (integer arithmetic, all hosts; class weights w = nu-mass; "boundS" is the middle term of (c)):

| n, D | Q = | E_w rv | E_w dTV(nu,pl) | E_w boundS | E_w dTV(pl_F, mu_D) | chain | true dTV(nu_D,mu_D) |
|---|---|---|---|---|---|---|---|
| 6, 2 | G(n,1/2) | 6.56 | 0.373 | 1.03 | 0 | 0.373 | 0.0164 |
| 6, 2 | G(n,M) | 1.93 | 0.162 | 0.588 | 0 | 0.162 | |
| 6, 2 | degree seq | 0.096 | 0.061 | 0.129 | 0.510 | 0.571 | |
| 6, 3 | degree seq | 0.033 | 0.015 | 0.051 | 0.657 | 0.672 | 0.0053 |
| 7, 2 | G(n,M) | 1.57 | 0.207 | 0.554 | 0 | 0.207 | 0.0106 |
| 7, 2 | degree seq | 0.138 | 0.093 | 0.153 | 0.407 | 0.499 | |
(full table in r140_out.txt). Asserted per class: (a), (b), (c), J >= P^2; the F-marginal TV <= joint TV; and the chain of sec 2.
Finer conditioning trades the two terms: rv drops (6.5 -> 0.1) but pl's F-marginal is no longer mu_D. At n <= 7 the chain is loose
(0.16-0.67 against a true 0.005-0.016); small n says nothing about the regime.

## 2. (iii'_D) without inverse moments (PROVED reduction)
Condition the paper's host G(n,p) on its degree sequence s. Given s it is uniform (Q_s), so nu_D = sum_s w_s nu_s with w_s = P(deg = s | N_D >= 1),
and pl_s has F-marginal pl_{s,F}(F) = Q_s(F in X)/E_{Q_s} N proportional to N_g(K_n \ F), g := s - D (a g-factor of the complement of F completes F).
Since mu_D is common to all s,
  dTV(nu_D, mu_D) <= sum_s w_s [ (1/2)(rv_s + sqrt rv_s) + (1/2) E_{mu_D}| N_g(K_n\F) / E_mu N_g(K_n\F) - 1 | ].
So (iii'_D) <= (H1) + (H2) of sec 5. The same works for any statistic s(X) (M only: second term is 0 but rv_M is exponentially large at
p=(1+eps)D/n by the prop:target-cn computation; full degree sequence: rv_s is the exact-degree second moment). Neither term has a 1/N.

## 3. (A2)/M3 without inverse moments: Lemma T (PROVED)
Fix a host X with N_D(X) >= 1. U = Unif Omega_D(X), Zbar = E_U Z_d, Omega_d^+(X) = d-factors G of X with N_m(X\G) >= 1, nbar its mean of N_m(X\G).
  dTV(L^can(.|X), U) <= (1/2) [ E_U|Z_d(F)/Zbar - 1| + E_{G ~ Unif Omega_d^+(X)} |N_m(X\G)/nbar - 1| ]      (t1 := 2 if Zbar = 0).
Proof. Put three laws on the pairs (G,H), G in Omega_d^+(X), H in Omega_m(X\G) (equivalently G subset F in Omega_D(X)):
law1 = 1/(N_d^+ N_m(X\G)) (this is L^can: G uniform in Omega_d^+, H uniform), law2 = 1/(N_D Z_d(G u H)) (F uniform, G uniform in Omega_d(F)),
law3 = 1/#pairs, #pairs = N_D Zbar = N_d^+ nbar. Then sum |law1 - law3| = E_{Unif Omega_d^+}|1 - N_m/nbar|, and
sum |law3 - law2| + U(Z_d = 0) = E_U|Z_d/Zbar - 1|. The F-marginals of law1, law2 are L^can(.|X) and U on {Z_d >= 1}; triangle inequality.  QED
This replaces Prop R's split W = Z_d * A and its Cauchy-Schwarz step, which is what forced the L^2 statement (A2) and hence r138's
(M1) B-flatness and (M3) inverse tail. Averaging over X ~ nu_D:
  dTV(L^can, mu_D) <= dTV(nu_D, mu_D) + (1/2) E_{nu_D}[ t1(X) + t2(X) ].
Exact check, n=6, all hosts with N_D >= 1 (p=1/2): (d,m)=(1,1): host-avg TV 0.104 <= 0.149; (1,2): 0.0133 <= 0.0642; equality is attained
on some hosts (max ratio 1.000), so the bound is sharp as a per-host inequality. r138's J(X) reaches 1.13 there and is not used.

## 4. t1 needs no nu-transfer of (Z2) (PROVED reduction)
t1(X) is in [0,2] and depends on X only, so by Lemma S (c) E_{nu_s} t1 <= E_{pl_s} t1 + rv_s + sqrt rv_s. Under pl_s, F | X is uniform, so
E_{pl_s} t1 = E_{pl_s}|Z_d(F)/Zbar_X - 1|, and with e_X := E[|Z_d/z - 1| | X], z = E_mu Z_d: t1 <= 2 e_X/(1 - e_X) if e_X < 1/2 (Zbar_X/z >= 1 - e_X),
t1 <= 2 always, so E t1 <= 8 E e_X. Finally E_{pl_s} e_X = E_mu[w_s |Z_d/z - 1|] <= sqrt(1 + chi2(pl_{s,F} | mu_D)) sqrt(relvar_mu Z_d),
w_s = d pl_{s,F}/d mu_D. relvar_mu Z_d -> 0 is thm:factor-moment / thm:growing-degree-factor / -gao in their ranges; chi2(pl_{s,F}|mu_D) is (H2) in L^2.
So r135's (R1) chi2(nu|mu) = o(1/relvar) and (R2) nu-tail of Y^2 are also bypassed: only the L^1 host-normalised (Z1) is needed and it follows.

## 5. What is missing (exactly), with s ~ nu_D-typical degree sequence, g = s - D (g_v ~ delta' := eps0 d - m, spread O(sqrt d) = o(delta'))
(H1) host second moment at exact degrees: E_w[rv_s] -> 0, rv_s = relvar of the number of D-factors (equivalently g-factors) of a uniform graph
     with degree sequence s. Exact-degree analogue of thm:residual-moment (proved there only for perfect matchings); conj:residual-factor-sharp is
     the regular-host version. Not in main.tex.
(H2) complement-avoidance flatness: E_w E_{mu_D}|N_g(K_n\F)/E_mu N_g(K_n\F) - 1| -> 0 (L^2 form, chi2 = O(1) or o(1), wanted for sec 4).
     Its second moment is a double sum of probabilities that a uniform D-regular F avoids R1 u R2 (two g-factors): a first-moment McKay/Gao
     estimate with forbidden edges, the input r136 found missing from LW/Isaev-McKay. Heuristically the F-dependence is the triangle tilt of
     rem:iii-uniform-vs-averaged; no bound proved here.
(N1) E_{nu_D} t2 -> 0: host-conditional L^1 concentration of N_m(X\G) over G uniform in Omega_d^+(X). By Cauchy-Schwarz this is implied by r138's
     (M2) (= the conditional version of conj:residual-factor-sharp); it can be moved to the planted law by sec 4's transfer at cost rv_s.
Not needed any more: the inverse-moment lemma (J -> 1 / chi2 -> 0), r138 (M1) and (M3), r135 (R1) and (R2).

## 6. The inverse moment itself (for the record; not proved)
By Lemma S (b), J -> 1 iff E_Q N/N -> 1 in L^2(pl). If N/E_Q N -> W = prod_k (1+delta_k)^{Z_k} e^{-lambda_k delta_k} (small subgraph conditioning,
Z_k ~ Po(lambda_k) independent) and (E_Q N/N) is UI, then J -> E[1/W] = exp(sum_k lambda_k delta_k^2/(1+delta_k)) (one line: E(1+delta)^{-Z} =
exp(lambda((1+delta)^{-1} - 1))). So in the limit J - 1 is the same size as rv; the extra content is the UI, i.e. a lower tail of N at every
scale down to E N/N = exp(Theta(n log n)), which edge-exposure Azuma does not give (main.tex prop at "Edge-exposure Azuma misses the bulk lower
tail"). No route to that UI was found; sec 2-4 show it is not needed.

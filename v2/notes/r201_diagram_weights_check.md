# r201: referee of lem:diagram-weights and Step 6 of thm:mllt-sparse (r197)

Own derivation first (r197 note not read before the verdict). Script: `v2/scripts/r201_whitened_checks.py`
(exact matrices n=4..400 for the whitening and covariance identities; threshold bookkeeping at n up to 1e24).

| Item | Verdict |
|---|---|
| x = T^{-1}Theta~ gives exact product regions U_S | sound. x is a linear bijection, U_S are boxes in x. U inside R needs a^{-1/2}beta -> 0 and beta <= r a^{1/2}; both hold ((na^2)^{-1}+n^{2eps}(na)^{-1}). |
| Q_n^{+-1/2} = (n-2)^{+-1/2}(I+beta J/n), |beta|<=1; x_j / Theta~_j formulas | sound (beta_+ = -1+sqrt(1+n/(n-2)) ~ 0.414, beta_- ~ -0.29, beta_+ + beta_- + beta_+beta_- = 0; checked). |
| Gaussian cross term | sound. |x|^2 = |x_S|^2+|x'|^2 exactly, so no cross term; x_S enters only through g_S. |
| (a) R minus U, (b) many bad vertices | sound. Dichotomy "mean large or vertex large" is correct (Y/(2m sqrt n) uses sqrt n >= sqrt(n-2), weaker, fine); volume (2pi)^m <= C n^{m/2} G_1 uses a<1; constants K, y_max consistent with e^{C_1/a} and e^{c_m} >= e^{-C'/a}. |
| IM25 with S pinned, (c1) | sound. Chain rule count (delta + beta/n) gives sum_{P ni k1} M + (2/n) sum_P M <= n M^in + y M^S; added Delta_1, Delta_2 are o(alpha) uniformly (ratios ~ y Y^2 n^{-1-2eps}, n^{-1-eps} y Y; checked numerically). IM25 Thm 2.6/Lem 2.7 taken as quoted (not re-read). |
| lem:diagram-weights | sound. Tree argument, W' = max_{v in V_0} sum_{P ni v} B + W/n, self-links and non-tree links by C_0/n, eta-clause: all correct. Constants depend only on r, l_i, m, C_0. |
| (c2) per-vertex weights | sound. Covariance hypotheses hold (bulk 1/n; every entry touching S is O(n^{-2}); pinned-vs-full difference is exactly -beta_-^2 y n^{-2}(n-2)^{-1} in every V'xV' entry, so eta = y/n). Groups E_l, F_l, D_{l,i}: nu, nu' as printed; all nu' <= 1 using y Y <= n^{3/4}. Degree-0 terms are o(1)(sigma_2 + y). |
| (d) union over S | sound. 2 e^{n^-10} e^{y/12} (C e^{-n^{2eps}/3})^y, times n^y, gives e^{-n^{2eps}/4}. |
| thresholds y_max ~ 1/(a n^{2eps}), Y | consistent: y_max <= n^{1/2}; (b) inequality holds; Case II of r196 (outer radius beyond Y) is exactly (a). |
| thm:mllt-sqrt | sound. omega replaced by C_0: only the monomials (na^2)^{-1/2} survive, absorbed by C_0 >= C(c)K; K independent of C_0; far-vertex condition c_4C_0^2 > 2(C+C'). Box equality by the pi-shift invariance. |
| cor:factor-moment-sqrt, thm:long-step L >= C0 sqrt n | sound. Lemma sparse-second-diff uses Step 5 only; with a >= C_0 n^{-1/2} the remainders are O(n^{-1/2}). Hypotheses at host degrees d+L and n-1-d check. |

## Fixes made in main.tex (only these)
1. Notation clash: the IM25 error `K` in Steps 5/6 ((1+K)^{mn}, K_S) collided with the constant K in Y = K(a^{-1}+n^{2eps})^{1/2}. Renamed to varkappa, varkappa_S.
2. Bullet "even cumulants of total degree at least 8": omitted E Phi_6 (degree 6, weight -2, same order). Now "total degree at least 6 other than kappa_2(Phi_3,Phi_3)".
3. Added the one-line reason the 2^m box integrals are equal (shift by pi, parity of degree sum), so "phases sum to a positive real" is justified rather than only asserted.

## Not checked
IM25 Theorem 2.6 / Lemma 2.7 themselves (taken as quoted); the Step 5 cumulant constants c_m, d_m (r195/r198/r199 scope); r197's own script not run.

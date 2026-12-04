# r175: M1 (beyond one loop) and M3 (level F2) of r163 (2026-12-04)

Verdict: **PARTIAL.** M1 and M3 are not closed. What is new is an exact statement of what F2 is, and an exact small-n check. No (CV) was assumed anywhere below.
Script: `python -I v2/scripts/r175_level.py` (10 s, all asserts pass).

Notation as in r163 sec 1: R(G) = sum_{Y<=G} P(Y)/P_mu(Y<=G'), f = R/E_mu R, E_mu R = P(N^+>=1) =: 1-o(1).

## 1. Level is the TV distance (proved)
**Prop 1.** Suppose (F1) in the form R/c_n -> 1 in mu-probability for a deterministic c_n (c_n = median R). Then
(a) limsup c_n <= 1 and E_mu R -> 1 forces nothing more; (b) TV(nu,mu) = 1 - c_n + o(1) when c_n has a limit c <= 1.
Proof. E f = 1, f >= 0, f/(c_n/E R) -> 1 in probability, so f -> c in probability. Fatou gives c <= liminf E f = 1. (1-f)^+ is bounded by 1, so
TV = E(1-f)^+ -> (1-c)^+ = 1-c. QED.
So F1 alone gives "TV -> 1-c", and (F) <=> c = 1 <=> nu(typical hosts) -> 1. The missing mass is exactly the mu-mass-weighted R carried by
atypical hosts: E_mu[R; |R/c_n - 1| > delta] -> 1-c. This is the precise content of (M3). It cannot be derived from F1, from the one-loop
expansion, or from E_mu R = 1: all of those are consistent with c < 1.

## 2. Why the usual ways to get F2 fail here (honest, partly checked)
- **Cauchy-Schwarz on the bad event.** nu(B^c) <= sqrt(E_mu R^2 * mu(B^c))/E R needs E R^2 polynomially bounded and mu(B^c) tiny. But
  E_mu R^2 = E_{Y,Y' iid G(n,p)}[ P_mu(Y u Y' <= G)/(P_mu(Y<=G) P_mu(Y'<=G)) ] and the Dirichlet form of r163 sec 2 shows R(G) varies by
  exp(Theta(G-dependent global modes)) over hosts: a host with alpha_2 near d (two near-components) makes the Ihara-Bass factor 1-u*alpha_2+q u^2
  leave the convergent region. So sup_G R/typical is not controlled by a deterministic bound, and mu(S^c) (spectral failure) is not
  small enough to compensate. This is a failure of a method, not a counterexample.
- **Truncating Y.** R_Y-set(G) = sum over typical Y only has E = P(Y typical) -> 1, but truncating Y does not remove atypical hosts, so
  it does not give uniform integrability. The truncation has to be on G (spectrum, cycle counts under nu), which is the same as nu(B) -> 1.
- **Transfer from mu to nu.** nu(B^c) = E_mu[R; B^c]/E R; any bound of that needs R on B^c, i.e. the expansion of M1 outside the typical set.
  Under nu, G = Y u (uniform completion of Y). Its spectral bound would need the completion to behave like G(n, eps d/n)-ish; I found no
  argument that does not already use TV(nu,mu) -> 0.
So (M3) is a statement about nu with no route in the toolbox of this repo. Retired routes (KP slot graph, Rouche, S-gas, config-split) not reused.

## 3. M1: what the Gamma-decoupling says (partial, no proof)
r168 gives H(G;lam) = sum_Z lam^|Z| prod g_v! = E_t prod_{uv in G} (1 + lam t_u t_v), t iid Exp(1). Writing t_v = tbar(1+x_v) the exponent is
Q_G(x) + C_G(x) + ..., where the quadratic part's G-dependence is exactly det(I - u A_G + q u^2)^{-1/2} (= the one-loop Ihara-Bass term), and the
cubic/quartic terms depend on G through sums like sum_{uv in G} x_u^a x_v^b, which at typical x are G-independent to leading order and
their G-fluctuation is smaller by (d)^{-1/2} per extra vertex (r163 sec 3). That is the heuristic that beyond-one-loop terms are o(1);
the rigorous version needs the Laplace analysis G1 of r168 under the unstable global mode (q rho > 1), which is not done here. **M1 stays open.**

## 4. Exact numerics (n <= 8; asymptotics not tested)
Enumerated all labelled d-regular graphs for (n,d) = (6,2),(6,3),(7,2),(8,3) (70, 70, 465, 19355 graphs), computed N(Y) exactly for all
Y <= G, R(G) per isomorphism class, eps in {.2,.35,.5}. Asserted: E_mu R = P(N^+>=1) to 1e-9 (the identity of r163 sec 1), TV = E(1-f)^+ = E|f-1|/2,
class-constancy of R. Findings:
- TV(nu,mu) is 0.0002-0.015 and decreases in eps (more slack): e.g. (8,3): .0121,.0095,.0062. R spreads 0.387..0.463 at eps=.2.
- At (8,3) the disconnected host 2K4 (share .0018) has the **largest** R at every eps (0.463 vs typical 0.410 at eps=.2; 0.899 vs 0.821 at eps=.5).
  That is the direction M3 worries about: atypical (near-disconnected) hosts carry more R than typical ones, so the mass sits above the median.
  Here the effect is tiny because the host is rare; whether the mass E_mu[R; atypical] vanishes for growing n is exactly M3.
- E_mu R^2 is far from E_mu R^2 ~ 1 only because P(N^+>=1) < 1 at these n; the ratio E R^2/(E R)^2 = 1.00-1.03 at (8,3), 1.0-1.04 elsewhere.
Not done: MC at moderate n. R(G) is not computable there (needs P_mu(Y<=G') exactly); r162's proxy is noise-limited by 6-8x (r163 sec 8).
No new MC was run, so M1's beyond-one-loop correction was not measured beyond r163's n <= 12 exact table.

## 5. Proved / open
Proved: Prop 1 (F1 => TV -> 1-c, so F2 is exactly nu(typical)->1); exact identities verified at n <= 8; negative statements of sec 2 (methods fail).
Open: M1 (convergent beyond-one-loop expansion at fixed |Z| incl. unstable mode), M3 (nu does not escape; no route). (CV) not used.

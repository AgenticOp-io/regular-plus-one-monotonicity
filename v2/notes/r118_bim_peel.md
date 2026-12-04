# r118: residual-moment-bim for the true peel law

**Verdict: PARTIAL. Bernoulli reading refuted (r115); peel-law reading NOT decided.** The requested lower bound on Var(k|G) is not proved.

## Setup
P(R | G=F) ∝ p^k (1-p)^(|C|-k) / N(F∪R), N = #d-factors. Single-edge resampling: P(e∈R | rest) = p/(p+(1-p)ρ_e), ρ_e = N(H+e)/N(H) ≥ 1. So the tilt only lowers inclusion probabilities (asserted in script); typically ρ_e ≈ (d+δ)/δ, which just rescales p to ≈ δ/n.

## What was checked (exact Fractions, scripts/r118_bim_peel.py, n=6,7,8)
- Var(k|G) under the tilt is positive and smaller than Bernoulli's (6: 2.25→1.72; n=8,d=3: 4.0→2.86), same order as |C|p'(1-p'). No collapse.
- r115's identity E[Z|k]=F(C)(k)_j/(N)_j is exact for Bernoulli (asserted) but NOT under the tilt: relative deviation 0.34–0.79 here, because R is no longer uniform given k (weight 1/N(F∪R) depends on R's structure).
- relvar Z and Var(E[Z|k])/E^2 are larger under the tilt than Bernoulli in all cases (e.g. n=8,m=2: 26→915). Small n, so this is consistency, not asymptotics.

## Why no proof
Refuting needs (a) Var(k|G) ≳ N p'(1-p'), and (b) E_tilt[Z|G,k] still ∝ k^j(1+o(1)) in the relevant window. Both need control of ρ_e and its variation across R (a Dobrushin-type influence sum <1 would give (a) via Poincaré/spectral bound Var(k) ≥ Σ_e E Var(x_e|rest)/(1+α)), i.e. the sparse-host ratio estimates the paper does not have. (b) fails exactly at small n; at large n it is the "w flat given k" statement, unproved.

## Repair
- Conditioning on k alone is insufficient (heuristic, not proved): given k, Σ_v(g_v-δ)^2 still fluctuates with so log E[Z|k,g] ≈ -m^2 Σ y_v^2/(2δ^2) moves by ≈ m^2√n/δ → ∞ on the BIM scale.
- True statement: condition on (G, deg R = g). m=1: thm:residual-matching-constrained (proved). m>1: conj:residual-factor-sharp (open at rate m^2/δ^3; thm:growing-degree-gao covers part). Regular hosts, unconstrained: thm:growing-degree-factor.
- main.tex: remark rem:residual-moment-bim-status after the conjecture; conjecture statement itself kept (still literally unresolved for the peel law).

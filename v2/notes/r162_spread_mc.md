# r162: Monte Carlo spread of the McKay main term over d-regular hosts (2026-12-04)

Verdict: **PARTIAL, inconclusive.** Real sampling, no support found for or against the (eps^2 d)^{-3/2} law: at n<=200 the G-to-G spread is below the Y-sampling noise in every configuration.
Script: `v2/scripts/r162_spread_mc.py` (`python -I`; runs `python -I ... ` default, or `... NG M` for the long run). Raw output below.

## What was computed
Hosts G: `networkx.random_regular_graph` (Steger-Wormald; only asymptotically uniform, fine for these d). Y: uniform subset of E(G) of fixed size round((1-eps) nd/2)
(fixed size removes the G-independent m-factor; r161 piece 1). With g = d - deg_Y, m = nd/2 - |Y|:
log W(Y) = -sum log g_i! - lam - lam^2 - mu_Y, lam = sum g_i(g_i-1)/(4m), mu_Y = sum_{ij in Y} g_i g_j/(2m).
**This is my simplified reading of McKay's main term; the exact form (Gao21 Thm 14, McKay85) was not checked**, so the test is of this proxy.
Statistics per G: H(G)=E_Y W (relative variance over G) and A(G)=E_Y log W (variance over G, the log-H first-order term, much lower noise).
Y-sampling noise variance (within-G variance / M) is estimated and subtracted; a spread is reported only if it exceeds noise by 2 SE, else an upper bound.

## Results
Run 1 (NG=40 hosts, M=1500 Y each; 9 configs n=100,200, d=6..40, eps=.3,.5): H is noise-limited everywhere (relvar of W across Y is 0.5-18, noise relvar equal to the observed).
A: only one config resolved (n=200,d=24,eps=.5: sd(A)=0.083 vs prediction 0.068, one cell, within noise of 2 SE; not evidence). Others: sd(A) < 0.05-0.16.
Run 2 (NG=20, M=12000):
```
n d eps eps2d | H: obs_relvar noise_relvar net | A: obs_var noise_var net_sd | (eps2d)^-1.5
200 16 .5 4.0  | 1.40e-01 1.53e-01 <3.7e-01 | 1.32e-03 1.82e-03 <3.6e-02 | 1.25e-01
200 40 .5 10.0 | 1.64e-01 1.57e-01 <4.0e-01 | 1.13e-03 1.65e-03 <3.4e-02 | 3.16e-02
200 40 .3 3.6  | 1.20e+00 1.43e+00 <1.1e+00 | 2.94e-03 3.44e-03 <5.4e-02 | 1.46e-01
```
(Observed variance below noise estimate = chance; both are estimates from 20 hosts.)

## Reading
- Upper bounds on sd_G(A): 0.036 (eps^2 d=4, prediction 0.125), 0.034 (10, prediction 0.032), 0.054 (3.6, prediction 0.146). So the spread is at most the predicted size: consistent with (eps^2 d)^{-3/2}, and for eps^2 d=4 below it. It is **not** a measurement of the exponent: no config has a resolved nonzero spread, and the d range 16-40 at n=200 spans too small a range of eps^2 d.
- H(G) relative spread is not resolved at all (W varies by factors of order 1 across Y, since sum log g_i! has sd ~ sqrt(n)).
- Caveat on what A measures: E_Y log W omits Var_Y(log W)/2 and higher cumulants, which are also G-dependent. A small spread of A does not by itself give flatness of H.
- To resolve 0.03 spreads one needs Y-noise sd < 0.01, i.e. M ~ 1e6 per host (variance of log W per Y is ~ 20-40), or an exact/transfer or control-variate estimator of E_Y on a host. Not done.

## Consequence for (F) (r161)
No refutation of the heuristic, no confirmation of its rate. (F) status unchanged: reduced, unproved. Next step is r163 (the analytic estimate), not more brute-force MC unless a control variate for sum log g_i! is built.

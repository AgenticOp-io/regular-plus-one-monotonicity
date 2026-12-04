# r124: residual-moment-bim for the true peel law, MCMC

**Verdict: PARTIAL (numerical evidence for "not pinned", no proof).** Not proved, not rigorously refuted.

## What was run (scripts/r124_bim_mc.py)
Single-edge Metropolis on R given a fixed host G (circulant, d=3), target p^k(1-p)^(|C|-k)/N(G u R), N = exact # d-factors by DP (cached). Sanity: n=6,d=2,p=1/2 gives Var k = 1.726 vs exact 1.72 (r118 enumeration).

p=0.3, d=3, 6000 steps (500 burn-in), one chain per n:

| n | \|C\| | E k | Var k | Var k /(\|C\|q(1-q)) |
|---|---|---|---|---|
| 8 | 16 | 3.19 | 1.86 | 0.73 |
| 10 | 30 | 5.50 | 3.28 | 0.73 |
| 12 | 48 | 8.98 | 5.58 | 0.77 |
| 14 | 70 | 12.55 | 9.04 | 0.88 |
| 16 | 96 | 16.97 | 15.05 | 1.08 |

## Reading
Var(k|G) grows linearly in |C|, with ratio to the binomial variance about 0.7-1 and no downward trend: the 1/N tilt shifts the mean of k (E k/|C| ~ 0.18 < p) but does not pin it. This matches r118's heuristic (tilt curvature ~1/(nd) << 1/Var k). The conjecture would need m*sd(k)/delta -> 0; the data give sd(k) ~ sqrt(n delta), so for the peel law too the literal statement looks false, as for Bernoulli (r115).

## Caveats (why not "refuted")
- n <= 16 (exact N by DP limits n; the plan's n~40 is out of reach), fixed p=0.3, not the BIM regime m=Theta(sqrt(d log n)), delta ~ d^{2/3}(log n)^{1/3}.
- One short chain per n, no autocorrelation/ESS analysis; the n=16 ratio >1 is within noise of that.
- Only k was measured, not relvar Z itself; the lower bound on Var(k|G) is still unproved (needs Dobrushin-type control of rho_e).
Repair unchanged from r118: condition on exact degrees g of R.

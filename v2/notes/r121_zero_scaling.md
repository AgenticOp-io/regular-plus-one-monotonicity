# r121: zero scaling of E x^T, n/L vs n/L^2

**Status: PARTIAL (numerical, on the configuration-model proxy f_CM; the exact f and MC of T were not usable beyond n<=10).**
Script `scripts/r121_zero_scaling.py` (`python -I`, asserts pass ~1 min; `full` arg = the table below, ~15 min).

## Why not MC of T at n~200
The zero sits at radius ~0.4 n/L, so seeing it from cumulants needs kappa_k/k! ~ (L/n)^k, k>=3 (the non-Poisson part is
(L/n)^{k-1} below the Poisson part kappa_k ~ L^2/2). At n=200 that is ~1e-3 (k=3, L=2) and shrinking geometrically, while the sampling
error of a k-th cumulant at 1e7 samples is ~1e-3 already at k=3 (sd of T ~ L/sqrt2). So low cumulants cannot determine a radius, and
any estimate of f(x) near the zero has variance E|x|^T, exponentially large. I did not run MC; stating this rather than showing a noisy fit.
Importance sampling (tilting by x^T) is the same switching/tilt computation as the retired (T3) route.

## What I did instead
Exact nearest zero of f_CM(1+u)=sum_k u^k c_k^2 W_k (r98; W_k by the exact vertex DP, asserted equal to brute force; L=1 n=8 gives 2.753, the exact
r90 value) for n up to 64 (L=1,2), 32 (L=3), 24 (L=4,5), 18 (L=6). r98/r103: f_CM and exact f agree on rho*L/n to <=20% for n<=10.

| L | n | rho | rho L/n | rho L^2/n |
|---|---|---|---|---|
| 1 | 8/16/32/64 | 2.75/4.93/9.37/18.26 | .344/.308/.293/.285 | same |
| 2 | 8/16/24/32/48 | 2.08/3.73/5.45/7.16/10.59 | .519/.466/.454/.447/.441 | .88-1.04 |
| 3 | 8/16/24/32 | 1.19/2.40/3.61/4.82 | .446/.450/.451/.452 | 1.34-1.36 |
| 4 | 8/16/24 | .785/1.61/2.43 | .392/.401/.404 | 1.57-1.62 |
| 5 | 10/16/24 | .716/1.17/1.79 | .358/.367/.372 | 1.79-1.86 |
| 6 | 12/18 | .668/1.03 | .334/.343 | 2.00-2.06 |

## Reading
- At fixed L, rho is close to linear in n, not sqrt n (rho L/n: L=1 .344->.285 over n=8..64, still falling ~7% from n=16 to 64; L=2 .466->.441 from n=16 to 48 (5%); L=3 flat to 0.5%). [r133c: corrected from 'flat to ~2%'.] A slow residual decline at L=1,2 is not excluded.
- In L: rho L/n goes .45 (L=2,3) -> .40 -> .37 -> .34 (L=4,5,6) while rho L^2/n *rises* 0.9 -> 2.0. n/L^2 would make rho L^2/n flat and rho L/n fall like 1/L
  (.45 -> .15 by L=6); the data fall ~L^{-0.3} at most, and L=5,6 at n<=24 have L^2/n~1-1.5, i.e. outside the regime, where finite-size depression is expected.
- Nearest zero is complex (arg 2.6-3.1), not on the negative axis, for L>=2.
**Verdict: for f_CM the radius is c n/L with c in ~[0.3,0.45]; no sign of n/L^2.** This says r103's Rouche ratio growth with L is a defect of the
comparison (|f-f_CM| vs |f_CM| on the circle), not of the zero radius, if f tracks f_CM. Not shown: that f tracks f_CM for L>=3, n>10 (only the <=20% agreement at n<=10);
nothing proved about (Z_R); L up to sqrt n untested (L=6 needs n>>36). Caveat: slow decline of rho L/n in L (.45 -> .34) could still hide a (log L) or L^{-1/3} loss; it would not
break o(1) in r90 §3 (needs only R = omega(L + (L^2 log n)^{1/3})), so even R = n/L^{4/3} would suffice for L = o(n^{1/4}).

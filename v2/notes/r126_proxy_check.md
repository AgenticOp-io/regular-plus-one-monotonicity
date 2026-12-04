# r126: does f_CM track exact E x^T beyond n=10?

**Status: PARTIAL.** Proved/checked exactly for L=2 up to n=48 (L=1 is exact already: f_CM is the exact pgf there, r121). L>=3 NOT done (no exact method beyond brute force n<=8).
Script `scripts/r126_proxy_check.py` (`python -I`, asserts pass, ~5 s; `full` arg = table below, ~1 min).

## Method (exact, Fractions)
f(1+u)=sum_S u^|S| p(S)^2 over S subset K_n with max degree <=2. Ordered pairs of disjoint PMs = 2-factors with even cycles x 2 colourings per cycle.
For S with m path components (isolated vertices included) and c cycles, N(S) = #ordered pairs with S in M1 u M2 = 2^c 2^{#non-trivial paths} H,
H = #permutations of the m path components in which every cycle has even total vertex count and >=4 vertices (components strung end to end;
the only forbidden short cycles are a single edge closed on itself and two isolated vertices). |S|=n-m. S counted by the exponential formula in (i,e,a,b,c).
Asserted equal to brute force (all coefficients, and Ntot) at n=4,6,8.

## Results (L=2; "relerr c_k" = |c_k^exact/c_k^CM - 1|, u=x-1)
| n | relerr c1 | relerr c2 | rho exact | rho CM | exact/CM | rho_exact L/n |
|---|---|---|---|---|---|---|
| 8 | .148 | .347 | 1.754 | 2.076 | .845 | .438 |
| 16 | .068 | .145 | 3.085 | 3.730 | .827 | .386 |
| 24 | .044 | .092 | 4.517 | 5.445 | .830 | .376 |
| 32 | .033 | .067 | 5.963 | 7.160 | .833 | .373 |
| 48 | .021 | .044 | 8.868 | 10.592 | .837 | .369 |

## Reading
- Low coefficients: relerr c1 ~ 1.0/n, c2 ~ 2.1/n (so f_CM is the right leading term, error O(1/n) relative per coefficient). Higher coefficients (c1..c6 max) also decay (3.1 at n=8 -> 0.14 at n=48).
- Nearest zero of the exact f is near the negative axis (arg 2.8-3.14), as for f_CM. rho_exact/rho_CM ~ 0.83-0.84, flat to +-1% for n>=10 (slow upward drift .825->.837), i.e. the proxy
  overestimates the radius by a constant factor ~1.2, not a growing one. rho_exact L/n = .438 -> .369, decreasing slowly, still bounded away from 0 (n/L scaling at L=2 holds for the exact f too; r121's
  f_CM numbers are therefore trustworthy to ~20% at L=2, n<=48).
- NOT shown: L>=3 (where the L-dependence, the question that matters, lives), L ~ sqrt n, any proof that |f - f_CM| is small on a disc of radius c n/L. The L=2 coefficient error O(1/n) is
  consistent with Rouche on |x-1| <= c n/L but is not a bound.

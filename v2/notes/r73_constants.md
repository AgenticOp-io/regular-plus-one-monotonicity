# r73: machine check of the sec-5 constants of thm:kcycle-r68

Script: `v2/scripts/r73_constants_check.py` (run `python -I`), exact rationals for the algebra, floats for the numeric bounds.

## Checked by machine (PASS)
1. b_j sum = k(2D+k-4) for k=3..59, D=3..199; f1 = k(2D+k-4)/D - k(k-1)/2 equals the closed form k(D(5-k)+2k-8)/(2D).
2. Constant collection in sec 5 (k-only and theta terms, with c_D = 1270 + 8.6*66.4 + 84*129.6 = 12727): the total is <= 0.36k^4+9.6k^3+365k^2+1.4e4 kD, as claimed.
3. Algebraic remainder eps_alg = prod(1+beta_j)(n)_k/n^k - 1 - f1/n, over k in {3,4,5,8,12}, D in {3..500}, n in {1e5,1e6,1e8}: |n^2 eps_alg| is at most 0.044 of the bracket. The bound holds with a wide margin.
4. Tail constants of r69: 1.0368*125 = 129.6, 1.0368*64 = 66.355, h(3) = 39.8 < 40, ratio h(j+1)/h(j) < 0.34 for j < 200.

## Error found (sec 5 of r68_verified)
The product expansion in sec 5 omits the cross term -Sigma * k(k-1)/(2n), where Sigma <= (2k+k^2/3)/n. Bounded by (k^4/6 + 0.83k^3 - k^2)/n^2, it is not absorbed by the stated bracket: its k^4 part is about k^4/6 at D=3, where Sigma is about k^2/(3n). The stated bracket therefore has to be corrected to

  |eps| <= (0.53 k^4 + 10.5 k^3 + 365 k^2 + 1.4e4 kD) / n^2.

With this constant the theorem holds, but the k^4 coefficient in `main.tex` (thm:kcycle-r68, sec 4 of r68_verified) is 0.36 and is not supported by the written derivation. **Not yet changed in main.tex**: the numerical slack is large (ratio <= 0.05), so the statement stays true, but the printed constant should be updated.

## Still not rigorous
- The theta-part constants (7.1k^2, 327k, c_D = 1270, 8.6, 84) are still hand arithmetic. Only their final collection is machine-checked. Coverage of the O(D/n^2) per-step error is not re-derived.
- Lemma A' and the sec-3 identity: unchanged from r69 (brute-forced at n=8,9).
- The corrected constant has not been checked against exact enumeration beyond the algebra; the exact counts of r68 (n^2 eps ~ 4..8) are far below the bound.

## Not attempted this round (suggestions 2-5 of r72)
Only suggestion 1 was done. (B*) for k=4, the low-degree extension of r67b, the cycle-count TV argument and the Laplace estimate for the residual container are research steps and were not started.

# r204: numerical check of the r=1..4 cumulant terms of lem:matching-cumulant (T=0)

Outcome: **partial**. No mismatch with the claimed O((1+T)/n^2) at T=0, but this is numerical evidence only; it proves nothing. The proof stays as refereed in r202.

## What was computed
K(X) = sum_{r=1}^4 (1/r!) kappa_r(R_6) at the four hosts G_X = K_n - X (X = empty, F1, F2, U=F1+F2, F1,F2 disjoint so T=0),
D=n/2, lambda_X=(nD-2m)/(n(n-1)-2m), all l=3..6 and c_l = i^l kappa_l^{Bern}/l!. Sigma=W^-1 is exact (Fractions, own Gauss-Jordan).
Every Wick diagram (all connected pairings incl. self-pairings; 2, 14, 90, 1049 classes for r=1..4) is enumerated by link multiplicities
m_ij with its exact pairing count, and contracted over edge tuples by einsum in float64.
Engine check: at n=4 (host K4 minus an edge) r=1..4 agree with an independent brute-force Isserlis computation (sympy, exact moments) to 1e-9.

## Result: max over 2 random (F1,F2) of n^2 |Delta^2 K_r|
| n | r=1 | r=2 | r=3 | r=4 |
|---|---|---|---|---|
| 8 | 7.67 | 40.4 | 144 | 682 |
| 12 | 3.37 | 13.1 | 19.5 | 35.5 |
| 16 | 2.38 | 8.35 | 7.56 | 8.00 |
| 24 | 1.75 | 5.56 | 2.73 | - |
| 32 | 1.51 | 4.59 | 1.53 | - |
| 40 | 1.39 | 4.11 | 1.03 | - |
All four columns decrease (r=1,2 look like a constant limit, r=3 falls below it). Nothing grows, so no sign of a failure of the
n^-2 bound; the large small-n values are pre-asymptotic.

## Limits (honest)
- float64 contractions, not exact; only Sigma and the pairing counts are exact. Exact contraction at N=780 is not feasible here.
- r=4 only to n=16 (cost N^4); r=3 to n=40. So r=4 evidence is for n<=16, where it is still falling.
- T=0 only, one D/n ratio, 2 samples per n. The T-dependence (1+T) is not tested.
- Not a proof. It does not replace the counting argument of Claims B-C.

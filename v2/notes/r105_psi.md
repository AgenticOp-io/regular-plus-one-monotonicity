# r105: Lemma Psi for x in (3, Y] — PROVED

**Status: PROVED** (hand proof below; arithmetic by exact Fractions, identities by sympy; script `v2/scripts/r105_psi.py`, `python -I`, asserts pass).
Replaces r100's grid check. Only this note and the script written.

## Statement
Fix Y > 3, w = Y-1 (> 2), n >= n0(Y) >= 1e6, 2 <= L <= sqrt(n)/(3w) (so L <= sqrt(n)/6), 3 < x <= Y, u = x-1. Then
|Psi(x) - (x-1)k1 - (x-1)^2 k2/2| <= C_Psi(x) L^4/n^2, with r95's formula
C_Psi = 0.0836x^2u + 0.3343xu^2 + 1e-4 x^2u^2 + 0.0834u + 0.3334u^2 (polynomial in x; the E_Psi part bound is the first three terms).
Setting and definitions as r95 s3 (A_j, B, beta, eps, y0_j). The proof is r95 s3 with step 0 redone, since it only ever needed *smallness of x*eps*L*.

## Proof
**H.** x eps L <= Y/(3w) * sqrt(n)/(n-1) <= (1/2)(1.000002e-3) = 5.00001e-4 =: s, using Y/w <= 3/2 (Y >= 3), n >= 1e6.
**Step 0 (cleaner than r95).** b_j = y0_j - 1 = x e^{-sigma_j} - 1, sigma_j = eps sum_{k>j} b_k. Downward induction: if b_k in [0,u] for k>j then
0 <= sigma_j <= eps L u <= s < ln 3 <= ln x, so b_j in [0,u]. Put delta_j = u - b_j = x(1-e^{-sigma_j}) in [0, x sigma_j], hence
**0 <= delta_j <= x eps (L-j) u** and sigma_j <= s. (No 1.0018 factors needed.)
**Step 1** exact decomposition, identical to r95: Psi = u c_lin + u^2 c_quad + E_Psi, E_Psi = T1+T2+T3+T4 (T1 = x eps sum A_j sum_{k>j} delta_k,
T2 = x sum A_j rho_j, T3 = -2uB sum delta_j, T4 = B sum delta_j^2; rho_j in [0, sigma_j^2 e^{sigma_j}/2]). I re-derived it from sigma_j = eps(L-j)u - eps sum_{k>j}delta_k.
**Step 2** bounds. A_j <= Abar = L(n/(2(n-1)) + beta L) <= 0.50018 L; beta n <= 0.50001; eps^2 n^2 <= 1.000002; |B| <= beta L^2/2 for L >= 2
(since n q2/2 <= beta L iff (n-1)/(n-2) <= L); sum_j sum_{k>j}(L-k) <= L^3/6, sum (L-j)^2 <= L^3/3, sum (L-j) <= L^2/2. Then, coefficients of L^4/n^2:
T1 <= x^2 u Abar eps^2/6 <= 0.0834 x^2u (<=0.0836); T2 <= 0.0835 x u^2 (e^s <= 1.00051; <=0.0837); T3 <= x u^2 beta eps/2 <= 0.2501 xu^2 (<=0.2506);
T4 <= x^2u^2 beta eps^2 L/6 <= 1.5e-5 x^2u^2 (<=1e-4, using L/n <= 1/(6 sqrt n)). Exactly the r95 constants.
**Step 3** (x-free, exact). D1 = c_lin - k1 = -L^2 n (L-1)(Ln-2L-5n+7)/(12(n-3)(n-1)^3), D2 = c_quad - k2/2 = -L^2 n (L-1)(L-2)(4n-5)/(12(n-3)(n-1)^3)
(sympy, symbolic in n,L: verified exactly). With (L-1)|L-5| <= L^2, (L-1)(L-2) <= L^2, (L-1)(2L+7)/n <= 4.5L^2/n: |D1| <= 1.0001 L^4/(12n^2), |D2| <= 1.0001 L^4/(3n^2).
Ψ - P2 = D1 u + D2 u^2 + E_Psi gives the claim. ∎
For x > 3 all terms are nonnegative-signed in u, but absolute values are used throughout, so no sign argument is needed.

## What the script checks
1. D1, D2 closed forms exactly (sympy). 2. Hypothesis H and every Step 2/3 constant, in exact Fractions at the worst case n = 1e6 (every ratio is monotone in n).
3. Sanity only (50-digit mpmath, NOT part of the proof): direct recursion for Y in {4,10,50}, n = n0(Y), several L and x: b_j in [0,u], delta_j bound, and the final bound.

## Caveats
- n-monotonicity of the quantities in step 2/3 is by inspection (all are of form 1+O(1/n) with positive coefficients), checked at n = 1e6 only.
- L = 1 excluded (need L >= 2 for |B| bound). Y = 3 itself (x <= 3) is r95's. r100's hypotheses n0, L <= sqrt n/(3w) suffice; nothing else changes, so r100's "NUMERICS" label on Lemma Psi can become PROVED.

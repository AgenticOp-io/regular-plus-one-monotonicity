# r120: kappa_3, kappa_4 of T via an exchangeable pair (no (Z_R)) -- PARTIAL

Script: `v2/scripts/r120_kappa_stein.py` (`python -I`, asserts pass, ~10 min; Fractions for everything except the numpy popcounts).
kappa_k = k![u^k] log E(1+u)^T (factorial cumulants), T=|F1 cap F2|, F1,F2 iid nu_L.

## Pair and identity (PROVED, exact check)
Pair (A,B)->(A,B'): B' = heat-bath step on F2 (pick i uniform in [L], resample M_i uniformly among PMs disjoint from the other L-1).
Reversible for nu_L, so (T,T') is exchangeable and E[(T'-T)(phi(T)+phi(T'))]=0 for all phi. Checked exactly: (T,T') joint law symmetric,
and the identity for phi=x^t at x=2,3,-1/2, for (n,L)=(6,1),(8,1),(6,2),(6,3). (n=8 L=2 and n=10 pair checks were too slow in pure Python; only the cumulants were computed there.)

## Cumulant data (exact, Fractions)
kappa_3 / (L^4/n^2): (6,1) 4.03, (8,1) .90, (10,1) .43, (6,2) 1.55, (8,2) 1.23, (6,3) 3.03, (8,3) 2.64.
kappa_4 / (L^5/n^3): (6,1) -106, (8,1) 29, (10,1) 5.6, (6,2) 1.6, (8,2) 2.7, (6,3) -16, (8,3) -12.
Consistent with |kappa_k|<=C L^{k+1}/n^{k-1} with C of order 1-30, but n<=10 is far too small to see the scaling in n (L=1 ratios fall with n; L>=2 only n=6,8).
Note kappa_2<0 for L>=2 (-0.65 at (8,2)): T is under-dispersed relative to Poisson, as r90 expects.

## Stein step: what is and is not obtained
Exchangeability gives lambda = E(T'-T)^2/(2 Var T) = .52-1.0 here (O(1/L) for a heat-bath step), and
E[T'-T | T] is exactly linear in T for L=1 and (6,2), remainder E[R^2]=6e-4 at (6,3). This is NOT evidence: it conditions on T only
(for L=1, T' is independent of B so linearity is trivial). A cumulant bound needs the remainder conditional on the full state (A,B),
R = E[T'-T|A,B] + lambda(T-ET), with |R| controlled to relative O(L/n) in the sense of Chatterjee/Dobler (E|R| and E(T'-T)^2|T'-T| moments);
I did not compute or bound that. Also, the Stein/Dobler identities control cumulants of the normalised T (or of T up to sd scale), i.e. ordinary
cumulants of order ~ L^2; the target is the FACTORIAL cumulants kappa_k of order (L/n)^{k-1} L^2, which are exponentially small relative to
the ordinary ones (Poisson has all zero). A Stein bound on ordinary cumulants of size O(L^2) cannot give them: converting needs cancellation to
relative precision (L/n)^{k-1}. So the route as stated does not look able to reach the target; only an identity in the generating function
x^T itself (the x^{T'}+x^T identity above, i.e. a differential equation for f(x)=E x^T with coefficients E[x^T (T'-T)^j]) has the right precision,
and closing that ODE needs E[x^T E(T'-T|A,B)], which is the (Z_R)-type information again.

## Outcome
PARTIAL. Proved/checked: the pair is exact-exchangeable and the x^T pair identity holds (exact, n<=8). Missing: any bound on the full-state regression
remainder R; and a mechanism that gives factorial (not ordinary) cumulant precision. Frank assessment: not promising as a way around (Z_R).
Nothing new is proved about kappa_3, kappa_4.

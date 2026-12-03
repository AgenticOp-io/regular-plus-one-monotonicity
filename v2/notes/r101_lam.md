# r101: (Lam) NOT proved. Exact structure of Lambda(S) found; (Lam) as stated in r96 is the wrong target; (T3) not assembled
Script: `scripts/r101_lam.py` (`python -I`, imports r96 so it also reruns r96's checks; asserts pass). Setting as r96: mu_u(S) ~ u^|S| p(S)^2, N=|S|, m=E N,
Lambda(S)=u sum_{e notin S} rho_e^2, rho_e=p(S+e)/p(S), h=(N-m)^2-N, kappa_[3](N)=Cov(Lambda,h). Mp:=nL/2, E:=C(n,2).

## 1. Exact, PROVED (checked on tables (6,2),(8,2),(6,3), u=.3,1,2)
**(a) Cauchy-Schwarz split.** Every F in supp(nu_L) has exactly Mp edges, so sum_{e notin S} p(S+e) = (Mp-|S|) p(S) EXACTLY, i.e. sum_e rho_e = Mp-s.
Hence  Lambda(S)/u = (Mp-s)^2/(E-s) + V(S),  V(S) = sum_e (rho_e - rhobar)^2 >= 0,  rhobar=(Mp-s)/(E-s).
The first term g(N)=u(Mp-N)^2/(E-N) is a DETERMINISTIC rational function of N (g' ~ -2uL/n = the pair-level c, g'' ~ 4u/n^2).
**(b) Only E[Lambda|N] matters.** h is a function of N, so kappa_[3] = Cov(Lambda,h) = Cov(phi(N),h), phi(s):=E_mu[Lambda|N=s]. Fluctuations of Lambda at fixed N
(e.g. of the number of adjacent pairs in S, sd ~ L^2/sqrt n) are irrelevant.
**(c) r96's sufficient condition "(Lam): sd(R) <= C c^2" is too strong and not the right target.** R contains the quadratic piece d*N^2, d=2u/n^2 (from g):
its sd is ~ d*2m*sd(N) ~ u^{2.5}L^3/n^2, larger than c^2 ~ 4u^2L^2/n^2 by a factor ~ sqrt(u) L. (Heuristic size count, not an asserted bound.) But Cov(d N^2,h) ~ d m^2 ~ u^3 L^4/n^2
is the correct order, so the Cauchy-Schwarz step Cov(R,h) <= sd(R) sd(h) is what loses. Correct target:
**(Lam') second finite difference: |phi(s+1)-2phi(s)+phi(s-1)| <= C u/n^2 for |s-m| <~ sqrt(m)(log n), with phi(s)=phi0-c s+O(.)** and bounds on Cov(N,h)=O(c m)
(NOT O(m): O(m) would give c*m ~ L^3/n >> L^4/n^2; this needs the closure kappa_[2],kappa_3 of N self-consistently, using phi).
**(d) Pointwise upper bound on Lambda would follow from one-sided switching:** Lambda <= u max_e rho_e * (Mp-s); r99-style switching gives rho_e <= C L/n, so Lambda <= C u L^2 and
Poisson(C u L^2) domination of the moments of N (E(N)_k=E[Lambda (N)_{k-1}] <= (C u L^2)^k) -- sketched, NOT written out/checked.

## 2. What blocks a proof
phi''(s) ~ u/n^2 is the SAME order as the pair interactions (g'' = 4u/n^2 and the adjacency part of V give 4/n^2 each). So (Lam') needs rho_e = p(S+e)/p(S) two-sided to
relative accuracy ~ 1/n^2 on typical S (|S|~L^2) -- including that triple interactions (e,f,f') contribute o(1/n^2) to the s-dependence of E[V|N=s].
Edge-switching gives only one-sided multiplicity bounds (r99 s2); there is no closed form for p(S) when L>=2 (L=1: p(S)=1/((n-1)(n-3)..)). This is r92b's Lemma K,
which was not proved there and which I did not prove here. I found no shortcut: the exact identity (a) removes the first-order (CS) part but V's conditional mean is the
whole difficulty. NOT attempted: a cluster-expansion proof of the 2nd-order expansion of ln p(S+e)-ln p(S).

## 3. Numerics (tiny n; pre-asymptotic, n-dependence untestable)
Asserted exactly: identity (a), V>=0, sum_e p(S+e)=(Mp-s)p(S), Cov(Lambda,h)=Cov(phi(N),h). Observed, n<=8: Cov(g,h)>kappa_[3] and Cov(uV,h)<0 in all 9 cases
(e.g. (8,2,u=1): kappa_[3]=.209, Cov(g,h)=.306, Cov(uV,h)=-.097), so the CS part alone overshoots and the V part (adjacent repulsion) corrects it by O(1) factor;
sd(R)/c^2 = 0.75..30 (large at small u), uninformative about n-scaling.

## 4. Status
PROVED here: (a),(b) and the reformulation (c) (Lam'). NOT PROVED: (Lam), (Lam'), hence (T3) is NOT assembled; gap 4 (kappa_k, k>=3) stays OPEN beyond r99's x=1 case.
Next step if someone continues: prove two-sided p(S+e)/p(S) = p(e)(1+sum_{f in S} phi_ef)(1+O((sL/n)^2)) for forced S (Lemma K), or find a route to (Lam') avoiding it.

# r96: (T3) as a third-cumulant bound for the positive gas mu_u(S) ~ u^|S| p(S)^2 -- reduction + x=1 closed form; (T3) still OPEN

Script: `scripts/r96_sgas.py` (`python -I`, ~10 s, all asserts pass; exact tables (n,L)=(6,2),(6,3),(8,2)). main.tex untouched.
Labels: PROVED / NUMERICS / OPEN. Setting: f(1+u)=Xi(u)=sum_S u^|S| p(S)^2 (r92b), N=|S| under mu_u, u in (0,y-1].

## 1. Exact relation (PROVED; asserted exactly on the tables for u=.3,1,2)
(u d/du)^j log Xi = cumulants of N, so with g=log f(1+u): kappa_1=u g', kappa_2=u g'+u^2 g'', kappa_3=u g'+3u^2 g''+u^3 g''', hence
  **(log f)'''(1+u) = kappa_[3](N)/u^3,  kappa_[3]=kappa_3-3kappa_2+2kappa_1 = E(N)_3-3E(N)_2 EN+2(EN)^3** (third FACTORIAL cumulant of |S|
under the gas at fugacity u, not under the x-tilt of T; same number as r91's kappa_[3]^{(x)}/x^3 at x=1+u). Poisson gas: kappa_[3]=0, so
(T3) <=> kappa_[3](N) <= C L^4/n^2 uniformly for u in [u0, y-1] (u<u0 is covered by the series in section 3).

## 2. Built-in cancellation: Stein/Papangelou form (PROVED, new)
Support of mu_u is hereditary (S in F => subsets in F). Put r_e(S)=p(S+e)^2/p(S)^2 and Lambda(S)=u sum_{e not in S} r_e(S).
GNZ (detailed balance, w(S+e)=w(S) u r_e(S)): E[N g(N-1)] = E[Lambda g(N)] for all g. With m=EN=E Lambda, Ntilde=N-m, Lambdatilde=Lambda-m:
  kappa_[2](N)=Cov(Lambda,N),   **kappa_[3](N)=Cov(Lambda,(N-m)^2-N)**.
(Derivation: E(N)_3=E[Lambda (N)_2], E(N)_2=E[Lambda N]; collect.) Exact check on all tables (identity + GNZ for 4 test g). So N is "Poisson
with random intensity Lambda(S)" and the third cumulant is the covariance of the intensity with a quadratic: it vanishes to FIRST order in the
interaction. If Lambda = lam0 - c N exactly, the same identities give kappa_[3] = 2 delta^2 m, delta=c/(1+c), i.e. **2c^2 N-bar**: second order in c.
With c ~ u L/n (below) and m ~ u L^2/2 this is the target u^2 L^4/n^2-order: the right size, and it explains the n^{-2}.
Decomposition used for a proof: Lambda = lam0 - cN + R (R = LSQ residual, mean 0 and uncorrelated with N):
  kappa_[3] = -c Cov(N,h) + Cov(R,h),  h=(N-m)^2-N,  |Cov(R,h)| <= sd(R) sd(h)  (asserted).
Hence (T3) follows from  **(Lam) sd_mu(R) <= C c^2 together with Var(h) <= C m^2 and Cov(N,h)=O(m)** (Cov(N,h)=kappa_3-kappa_2 type, O(m) for
a gas dominated by Poisson). All three are statements about the Papangelou ratio p(S+e)/p(S) for typical S (|S|~L^2), i.e. Lemma K of r92b at
the level: p(S+e)/p(S)=p(e)(1+ sum_{f in S} phi_ef + O((|S|L/n)^2... )), with phi_ef depending only on the pair type adj/disj. (Lam) is OPEN.

## 3. Exact pair-level data (PROVED; asserted)
p(e)=L/(n-1); p_adj=L(L-1)/((n-1)(n-2)); disjoint pairs: sum_f 1[f in F]=nL/2 plus S_n-invariance gives exactly
  p_dis/p(e)^2 = 1 + (2(n-1)/L - 2)/((n-2)(n-3))   (~ 1+2/(nL); L=1: 1+2/(n-3) as in r92b). Adjacent: p_adj/p^2=(1-1/L)(n-1)/(n-2).
(r91b wrote (n-1)(n-3) for p_adj; the (n-1)(n-2) form is exact and is what r90 `kappa2_closed` uses.) Pair-level c := Lambda(empty)-Lambda({f}):
  **c_pair = u [2(L-1)(n-1) - L^2] / ((n-1)(n-3))  ~ 2u(L-1)/n**   (PROVED closed form, asserted to 1e-12).
Both interaction channels are weak in total mass: adjacent edges (2n of them per edge, relative repulsion ~ -2/L, activity u L^2/n^2 each) and
disjoint edges (n^2/2 of them, relative attraction 2/(nL)) each contribute O(uL/n) to c. This is why the soft pair interaction is harmless once
(Lam) holds; it is NOT FKG/negative-association: the sign of p(S)p(S+e+f)-p(S+e)p(S+f) takes both values (NUMERICS, all three tables; adjacent
repel, disjoint attract), so no lattice route.
## 4. NUMERICS for (Lam) (tiny n: pre-asymptotic)
c(LSQ) vs c_pair: (6,2,u=.3) .1185/.1200; (8,2,.3) .0865/.0857; (6,3,.3) .204/.220 (agree at small u, drift at u>=1 as higher orders enter).
kappa_[3] vs 2c^2 m: (6,2,.3) 1.71e-2/1.81e-2; (8,2,.3) 8.4e-3/9.5e-3; (8,2,1) .209/.254; (6,3,1) 1.03/2.14. sd(R)/c^2 = 2.1-2.6 for L=2
(n=6,8) and 0.7-0.9 for L=3 (n=6): bounded, but n<=8 cannot test the n-dependence. Larger n needs p(S) tables (not done).

## 5. x=1 (u=0) closed form (PROVED up to one input; asserted vs tables)
Every F in supp(nu_L) is L-regular, so all pattern counts of 3-edge subgraphs are determined by m=nL/2 and t=#triangles(F):
 N_star=nC(L,3), N_P4=m(L-1)^2-3t, N_P3K2=nC(L,2)(m-3L+2)+3t, N_tri=t, N_disj3=C(m,3)-rest (and adj/disj pairs as above). By S_n-invariance
p(S)=E N_pat/M_pat, so ell_3 = a_3 - a_1 a_2 + a_1^3/3 (a_k=sum_{|S|=k}p^2, kappa_3(1)=6 ell_3) is an explicit rational function of (n,L,tau=E t).
Checked exactly against enumeration: (6,2): tau=0, (6,3): tau=1.5, (8,2): tau=0 (agreement 1e-10). sympy expansion in h=1/n:
  **kappa_3(1) = 6 ell_3 = L^2(5L^2-12L+7)/n^2 + O(L^6/n^3)  [tau=0 part] = L^2(L-1)(5L-7)/n^2 + ...**
(vanishes for L=1 at order n^-2, consistent with r91b(d) Theta(n^-3); reproduces r90's "5L^4/n^2"; L=2 n=1600: 0.752 vs exact-limit .75.)
Dependence on tau: ell_3 gets +6 tau^2/n^3 (triangle term) and  -(2L^3-6L^2+6L) tau/n^3. So the x=1 bound kappa_3(1)=O(L^4/n^2) holds iff
  **(Tri, OPEN) E_{nu_L}[#triangles] <= C L^2 sqrt(n)**   (true size ~(L-1)^3/6; weaker than the true size by sqrt(n)/L; trivial bound nL^2/6 FAILS
by sqrt(n); for L=O(1) it holds trivially). NUMERICS: 6 ell_3 n^2/L^4 with tau=0 vs tau=(L-1)^3/6: .776/.774 (n=100,L=2), 2.904/2.887 (400,5),
4.56/4.37 (1600,20), 4.96/4.74 (10^4,50), 5.58/4.82 (10^4,90): bounded by ~5.6 for L<=sqrt(n); with tau=nL^2/6 it is ~n (so (Tri) is needed).

## 6. What is and is not proved
PROVED: (log f)'''=kappa_[3](N)/u^3; GNZ/Papangelou identities and kappa_[3]=Cov(Lambda,(N-m)^2-N); the 2c^2 m second-order mechanism; exact
p_adj, p_dis, c_pair; x=1 closed form kappa_3(1)=L^2(5L^2-12L+7)/n^2+O(L^6/n^3) modulo (Tri). Not FKG.
OPEN: (Lam) [sd of the non-linear part of the Papangelou intensity <= C c^2 on typical S, with Poisson-type moment bounds] for u in [u0,y-1];
(Tri); small u<u0 (series needs ell_k, k>=4, same difficulty one order up). (Lam) is Lemma K of r92b in the form needed for ONE specific
functional (Lambda(S) for |S|~L^2), a much weaker input than the full cluster expansion/zero-free disc: only first and second order Papangelou
ratios, needed in L2. Candidate proof: r62/r67c-style switching for p(S+e)/p(S) with S forced, giving log-ratio = sum_{f in S} phi_ef +
O(|S|^2 L^2/n^2) with phi depending only on adj/disj type.

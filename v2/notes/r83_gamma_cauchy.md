# r83: Gamma-cumulant step by Cauchy/Schwarz (all orders, L=o(sqrt n)) -- independent of r63

**Premise check.** The task text says the Gamma step is open; STATUS/r63 already close it (sharp |kappa3|<=4205 n^-5 by integration by parts on J). r83 gives a second, different proof (complex analysis, no log-concavity), explicit constants, and exact numerics. Script: `v2/scripts/r83_gamma_cumulant.py` (mpmath 30 digits, n=400,1600,6400, asserts pass).

## Setting
N=n+1, a=N/2, G~Gamma(a), t=1/(2G)=1/(N(1+X)), X=G/a-1. Window V={|X|<=1/2} (t<=2/N<2/n). h(z)=E[e^{zt};V], K=ln h.
lam=z/N, u=lam/a. t=(1-X+rho)/N with rho=X^2/(1+X)<=2X^2 on V.

## Theorem (PROVED, hand constants), n>=400, |z|<=R_z:=N sqrt(n)/4 (so |lam|<=sqrt(n)/4), z complex
(i) h(z)=e^{lam}H0(lam)(1+delta(z)), H0=E e^{-lam X}=e^{lam}(1+u)^{-a} (exact Gamma mgf), |delta|<=5/sqrt n.
(ii) K=A+ln(1+delta) analytic on the disc, A=2lam-a ln(1+u)=lam+lam^2/(2a)+A3, |A3|<=|lam|^3/(3a^2(1-|u|)).
(iii) R(z):=K(z)-K(0)-K'(0)z-K''(0)z^2/2 satisfies |R|<=26.9/sqrt n on |z|=R_z, hence by Schwarz (R/z^3 analytic)
     |R(z)| <= 1750 |z|^3 / n^5   for all |z|<=R_z.
K'(0), K''(0) are the windowed mean/variance of t; they differ from q1, q2-q1^2 by <=e^{-cn} (numerics: 3e-13 at n=400; tail P(V^c) <= 2e^{-0.06a}).
Consequence (pure case, real s=a_coef): |ln E[e^{s(t-q1)};V] - s^2 kappa2/2| <= 1750 s^3/n^5 + e^{-cn}s, valid up to s<=N sqrt(n)/4, i.e. s=nL/2 with L<=sqrt(n)/2.
With s=nL/2 the remainder is <=219 L^3/n^2 -> over L factors L^4/n^2 = o(1) for L=o(sqrt n). No 4th-order Taylor, no n^{5/12} cap.

## Proof
1. delta = [-E(e^{-lam X};V^c) + E(e^{-lam X}(e^{lam rho}-1);V)]/H0.
2. |H0|^{-1}<=exp(|lam|^2/(2a)+|lam|^3/(3a^2(1-|u|)))<=1.067 (|lam|<=sqrt n/4, n>=400).
3. On V, 2X^2<=|X| so |e^{lam rho}-1|<=|lam|rho e^{|lam|rho}<=2|lam|X^2 e^{|lam||X|}; Cauchy-Schwarz with E X^4=3/a^2+6/a^3<=3.06/a^2 and
   E e^{4|lam||X|}<=2exp(beta^2/(2a(1-beta/a))), beta=4|lam|<=sqrt n (from ln E e^{beta X}=a sum_{j>=2}v^j/j<=beta^2/(2a(1-|v|))) gives window term <=18.5|lam|/N.
4. V^c term: Chernoff with theta=a/4: <=2exp(-theta/2+b0^2/(2a(1-b0/a))), b0=theta+sqrt n/4; <=1.2e-5 at n=400, decays like e^{-0.06a}.
5. So |delta|<=1.067(18.5 Lam/N)+... <=5/sqrt n <=1/4, ln(1+delta) analytic, |ln(1+delta)|<=1.34|delta|<=6.7/sqrt n=:B1.
6. Taylor coefficients of ln(1+delta) up to order 2 are <=B1/R_z^j (Cauchy), so its Taylor-2 remainder <=4B1 on the circle; A3<=0.021/sqrt n. Total 26.9/sqrt n. Schwarz gives (iii): 26.9*64/(N^3 n^{3/2}n^{1/2})... =1750/n^5 (N>=n).

## Numerics (exact quadrature, script)
n=400/1600/6400: max|delta| on circle 0.030/0.0145/0.0071 (bound 5/sqrt n: 0.25/0.125/0.0625); max|R| on circle 2.3e-3/1.1e-3/5.3e-4 (bound 1.3/0.67/0.34); real-axis |R(s)|/(1750 s^3/n^5)=0.0016 (bound loose ~600x), and |R(s)| = (1.00-1.08) * kappa3 s^3/6 with kappa3=16/n^5, i.e. the true remainder is the third cumulant, as expected. K1-q1 and K2-var(t) <=3e-13, 2e-16.

## Not done
- Non-linear part Theta(t)=Phi-Phi(q1)-Phi'(q1)(t-q1) (|Theta|<=beta tau^2, beta~nL^2): treat by |F-F0|<=E[e^{s tau}|Theta|e^{|Theta|};V] with the same Cauchy-Schwarz (tau<=2|X|/N+2/N^2); expected L^2/n^2 relative; r63 section 4 already does this assembly. Not re-derived here; r63 stays the assembly of record.
- Gaps 1/3/4, Penrose quoted: untouched. Constants hand-derived, not refereed.

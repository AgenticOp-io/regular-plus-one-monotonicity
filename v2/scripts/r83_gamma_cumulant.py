"""r83: all-order Gamma-cumulant bound via Cauchy/Schwarz.  mpmath, 30 digits.
t=1/(2G), G~Gamma(a), a=(n+1)/2, X=G/a-1, window V={|X|<=1/2}, h(z)=E[e^{zt};V].
Claims checked: (1) |delta|<=5/sqrt n on |lam|=sqrt(n)/4 (lam=z/N), (2) |R|<=26.9/sqrt n on circle,
(3) |R(s)|<=1750 s^3/n^5 for real s<=R_z, (4) K1,K2 vs q1,q2-q1^2, (5) tail bound P1."""
from mpmath import mp, mpf, mpc, quad, exp, log, loggamma, sqrt, pi, cos, sin, fabs
mp.dps = 30
def run(n):
    N = n+1; a = mpf(N)/2
    lg = loggamma(a)
    pts = [a/2, a-10*sqrt(a), a, a+10*sqrt(a), 3*a/2]
    def mom(z, k=0):
        f = lambda g: exp((a-1)*log(g)-g-lg + z/(2*g))*(1/(2*g))**k
        return quad(f, pts)
    m0, m1, m2 = mom(0), mom(0,1), mom(0,2)
    K0 = log(m0); K1 = m1/m0; K2 = m2/m0-K1**2
    q1 = mpf(1)/(n-1); q2 = mpf(1)/((n-1)*(n-3)); V = q2-q1**2
    Rz = N*sqrt(n)/4
    def K(z):
        lam = z/N; h = mom(z)
        H0 = exp(lam)*(1+lam/a)**(-a)
        d = h/(exp(lam)*H0)-1
        return 2*lam-a*log(1+lam/a)+log(1+d), d
    def R(z):
        k, d = K(z); return k-K0-K1*z-K2*z**2/2, d
    mx_d = mx_R = 0
    for j in range(12):
        z = Rz*mpc(cos(2*pi*j/12), sin(2*pi*j/12))
        r, d = R(z); mx_d = max(mx_d, abs(d)); mx_R = max(mx_R, abs(r))
    ratio_real = []
    for fr in (mpf(1)/16, mpf(1)/4, mpf(1)/2, 1):
        s = fr*Rz; r, _ = R(mpc(s, 0))
        ratio_real.append((float(fr), float(abs(r)/(1750*s**3/mpf(n)**5)), float(abs(r)/(V*0+ (16/mpf(n)**5)*s**3/6))))
    # tail P1 bound: 2 exp(-theta/2 + b0^2/(2a(1-b0/a))), theta=a/4, b0=theta+sqrt(n)/4
    th = a/4; b0 = th+sqrt(n)/4
    P1b = 2*exp(-th/2+b0**2/(2*a*(1-b0/a)))
    print(f"n={n} |d|max={float(mx_d):.4g} (<=5/sqrt n={5/n**.5:.4g}) |R|circ={float(mx_R):.4g} (<={26.9/n**.5:.4g}) "
          f"K1-q1={float(K1-q1):.2e} K2-var={float(K2-V):.2e} P1bound={float(P1b):.2e}")
    print("   real s=f*Rz: (f, |R|/bound1750, |R|/(kappa3 s^3/6 with kappa3=16/n^5))", ratio_real)
    assert mx_d <= 5/mpf(n)**.5 and mx_R <= 26.9/mpf(n)**.5
    assert all(r[1] <= 1 for r in ratio_real)
for n in (400, 1600, 6400): run(n)
print("OK")

"""r106: (Lam#) is a tautology for the law of N (exact, L=1 rationals).   python -I v2/scripts/r106_lamsharp.py
For the S-gas, GNZ gives (k+1)mu_{k+1} = mu_k Lam_k with Lam_k = E[Lam|N=k] = u E(T)_{k+1}/E(T)_k, so the law of N IS the
birth-death chain with rates Lam_k.  Check, in exact Fractions at L=1 (Lam_k = (u/2)(1+1/(n-2k-1))):
 (i) kappa_[3] = (2c^2 m/(1+c) + Cov(E[R|N],h))/(1+c) exactly  [r102 (c)];
 (ii) E[R|N=k] = Lam_k - lam0 + c k, i.e. (Lam#) <=> Lam_k affine in k near m up to O(L^2/n^2) <=> kappa_[3]=O(L^4/n^2);
 (iii) numbers: the second difference of Lam_k and Cov(R,h)n^2 at L=1."""
from fractions import Fraction as Fr
import math
def run(n, u):
    K = n//2; a = []; pN = Fr(1); mN = 1
    for k in range(K+1):
        a.append(mN*pN*pN); mN = mN*math.comb(n-2*k, 2)//(k+1); pN = pN/(n-2*k-1) if k < K else pN
    w = [a[k]*u**k for k in range(K+1)]; Z = sum(w); w = [x/Z for x in w]
    lam = [u*Fr(n-2*k, 2*(n-2*k-1)) if n-2*k >= 2 else Fr(0) for k in range(K+1)]
    for k in range(6): assert w[k+1]*(k+1) == w[k]*lam[k]            # GNZ, exact
    E = lambda f: sum(wi*f(k) for k, wi in enumerate(w))
    m = E(lambda k: k); vN = E(lambda k: (k-m)**2); el = E(lambda k: lam[k])
    c = -E(lambda k: (lam[k]-el)*(k-m))/vN; lam0 = el+c*m
    R = [lam[k]-lam0+c*k for k in range(K+1)]
    h = lambda k: (k-m)**2-k; hb = E(h)
    covRh = E(lambda k: R[k]*(h(k)-hb))
    assert E(lambda k: R[k]) == 0 and E(lambda k: R[k]*k) == 0
    m2 = E(lambda k: k*(k-1)); m3 = E(lambda k: k*(k-1)*(k-2)); k3 = m3-3*m2*m+2*m**3
    assert k3 == (2*c*c*m/(1+c)+covRh)/(1+c)                         # identity (c), exact
    mi = max(round(float(m)), 1); d2 = lam[mi+1]-2*lam[mi]+lam[mi-1]
    return float(m), float(c), float(covRh), float(k3), float(d2)
for u in (Fr(1, 2), Fr(1), Fr(2)):
    for n in (20, 40, 80, 160):
        m, c, cr, k3, d2 = run(n, u)
        print(f'L=1 u={float(u)} n={n:4d} m={m:.3f} c*n^2={c*n*n:.3f} Cov(R,h)n^2={cr*n*n:.3e} k3*n^2={k3*n*n:.3e} d2Lam*n^3={d2*n**3:.3f}')
        assert n < 40 or abs(k3*n*n) < 1.0
print('ALL ASSERTS PASSED')

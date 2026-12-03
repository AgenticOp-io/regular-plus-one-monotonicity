"""r105: proof of Lemma Psi for all x in [3,Y] (Y>=3), n>=n0(Y), 2<=L<=sqrt(n)/(3w). Run: python -I v2/scripts/r105_psi.py"""
import sympy as sp, mpmath as mp
from fractions import Fraction as Fr
# (1) exact D1, D2 identities (symbolic in n, L)
n, L, r = sp.symbols('n L r', positive=True)
eps = 1/(n-1); q2 = 1/((n-1)*(n-3)); kap = q2-eps**2
a0 = n*L/(2*(n-1)); beta = n*q2-kap*n**2/4; B = -beta*L**2/2+n*q2*L/4
A = a0+beta*L*r
S = lambda f: sp.summation(f, (r, 0, L-1))
SA = S(A); SAL = S(A*(L-1-r))
k1 = n*L**2/(2*(n-1)); E = n*L/2; p_adj = L*(L-1)/((n-1)*(n-2))
Ndis = E*(E-1)-n*L*(L-1); pdis = 4*Ndis/(n*(n-1)*(n-2)*(n-3))
k2 = n*L*(L-1)*p_adj+Ndis*pdis-k1**2
D1 = SA-eps*SAL-k1; D2 = L*B-eps*SAL-k2/2
D1c = -L**2*n*(L-1)*(L*n-2*L-5*n+7)/(12*(n-3)*(n-1)**3)
D2c = -L**2*n*(L-1)*(L-2)*(4*n-5)/(12*(n-3)*(n-1)**3)
assert sp.simplify(D1-D1c) == 0 and sp.simplify(D2-D2c) == 0
# (2) hypotheses, worst case n=1e6 (all quantities monotone in n, and Y/w<=3/2): x*eps*L <= 5.00001e-4
n0 = 10**6; xeL = Fr(1, 2)*Fr(1000, n0-1); s = Fr(500001, 10**9); assert xeL <= s
es = Fr(1) + Fr(51, 10**5)           # e^{s}<=1+5.1e-4 (s<=5.00001e-4), generous
assert es >= Fr(1)+s+s*s            # e^s <= 1+s+s^2 for s<1
Lr = Fr(1, 6)*Fr(1000, n0)          # L/n <= 1/(6 sqrt n) = 1/6000 *... (L<=sqrt n/6 since w>=2 when Y>3)
e2 = Fr(1000002, 10**6)             # eps^2 n^2 <= 1.000002
beta_n = Fr(50001, 10**5)           # beta*n <= 0.50001
Abar = Fr(1, 2)*Fr(n0, n0-1) + beta_n/n0*Fr(1000, 6)   # Abar/L <= n/(2(n-1)) + beta*L
assert Abar <= Fr(50018, 10**5)
# (3) term bounds (coefficients of L^4/n^2): T1=Abar/6, T2=Abar/6*es, T3=beta*eps/2*n^2, T4=beta*eps^2 L/6 * n^3
T1 = Abar*e2/6; T2 = Abar*e2/6*es; T3 = beta_n*e2/2/ Fr(1) * Fr(1)  # beta*eps*n^2 <= .50001*1.000002
T3 = Fr(50001, 10**5)*Fr(1000002, 10**6)/2; T4 = Fr(50001, 10**5)*e2*Lr/6
assert T1 <= Fr(836, 10**4) and T2 <= Fr(837, 10**4) and T3 <= Fr(2506, 10**4) and T4 <= Fr(1, 10**4)
# (4) |D1|,|D2| coefficients, L>=2, n>=1e6:  (L-1)|L-5|<=L^2, (L-1)(2L+7)/n<=4.5L^2/n
den = (1-Fr(3, n0))*(1-Fr(1, n0))**3
assert (1+Fr(9, 2*n0))/den/12 <= Fr(10001, 10**4)/12 and Fr(1)/den/3 <= Fr(10001, 10**4)/3
assert all((l-1)*abs(l-5) <= l*l and (l-1)*(l-2) <= l*l for l in range(1, 2000))
assert Fr(10001, 10**4)/12 <= Fr(834, 10**4) and Fr(10001, 10**4)/3 <= Fr(3334, 10**4)
# |B|<=beta L^2/2 for L>=2: n q2/2 <= beta L  <=> (n-1)/(n-2) <= L
assert Fr(n0-1, n0-2) <= 2
# (5) sanity (not proof): direct recursion in 50 digits vs C_Psi
mp.mp.dps = 50
def check(Y, nn, LL, x):
    nn = mp.mpf(nn); x = mp.mpf(x); u = x-1; e = 1/(nn-1); Q2 = 1/((nn-1)*(nn-3)); K = Q2-e*e
    be = nn*Q2-K*nn**2/4; Bv = -be*LL**2/2+nn*Q2*LL/4; a = nn*LL/(2*(nn-1))
    b = {}; Ssum = mp.mpf(0)
    for j in range(LL, 0, -1):
        b[j] = x*mp.e**(-e*Ssum)-1; Ssum += b[j]; assert 0 <= b[j] <= u and u-b[j] <= x*e*(LL-j)*u*(1+mp.mpf(10)**-30)
    Psi = sum((a+be*LL*(j-1))*b[j]+Bv*b[j]**2 for j in b)
    k1_ = nn*LL**2/(2*(nn-1)); Ee = nn*LL/2; Nd = Ee*(Ee-1)-nn*LL*(LL-1); pd = 4*Nd/(nn*(nn-1)*(nn-2)*(nn-3))
    k2_ = nn*LL*(LL-1)*LL*(LL-1)/((nn-1)*(nn-2))+Nd*pd-k1_**2
    P2 = u*k1_+u*u*k2_/2
    C = 0.0836*x*x*u+0.0837*x*u*u+0.2506*x*u*u+1e-4*x*x*u*u+0.0834*u+0.3334*u*u
    assert abs(Psi-P2) <= C*mp.mpf(LL)**4/nn**2
for Y in [4, 10, 50]:
    w = Y-1; nn = max(10**6, 60000*w*w, 4000*Y**3); lm = int(nn**0.5/(3*w))
    for LL in [2, 5, lm//2, lm]:
        for x in [3.001, 4, Y/2+2, Y]: check(Y, nn, LL, x) if x <= Y and x > 3 else None
print("r105: all asserts passed")

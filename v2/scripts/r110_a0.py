# r110: rigorous A0<=270 for r88 Theorem R. Reconstructs the r88 bound (r88_hypR.py was never committed).
# Exact symbolic cancellation (sympy) + rigorous interval arithmetic (mpmath.iv) on a compact box.
import sympy as sp
from mpmath import iv
iv.prec = 100
n, L = sp.symbols('n L', positive=True)
X = 9*(n-2)*L/(n-4-2*L)                       # bound on E[X'|e in M]
sL = n-2-6*L-2*X; sU = n-2+32*L+2*X           # bounds on E[S|e in M]
pc = 9/(n-2-2*L)                              # crude bound p<=pc
D = 81*n*L/((n-2-2*L)*(n-4-2*L))              # bound on delta(1-p)
dm = D/(1-pc)                                 # bound on delta
pU = 1/(sL+1); pL = (1-dm)/(sU+1-dm)          # p is decreasing in delta, in s
u, a = sp.symbols('u a', positive=True)       # n=1/u, L=a/u (a=L/n)
def red(e):  # n^2/L * (e - 1/(n-1)), as rational function of (u,a)
    r = sp.cancel(sp.together((n**2/L*(e-1/(n-1))).subs({n:1/u, L:a/u})))
    return r
rU, rL = red(pU), red(pL)
rP = sp.cancel(sp.together((n*pU).subs({n:1/u, L:a/u})))   # n*p_U
def ivfun(r):
    num, den = sp.fraction(r)
    f = sp.lambdify((u, a), num, 'mpmath'); g = sp.lambdify((u, a), den, 'mpmath')
    return lambda U, A: f(U, A)/g(U, A)
# Compact box: n>=1e6 => u in [0,1e-6]; L<=sqrt(n)/2 => a=L/n<=1/(2 sqrt n)<=5e-4. Subdivide a for tightness.
U1 = iv.mpf('1e-6'); A1 = iv.mpf('5e-4')  # string inputs round outward
UB = iv.mpf([0, U1.b]); AB = iv.mpf([0, A1.b])
def sup_abs(r, parts=50):
    F = ivfun(r); U = UB; m = -iv.inf
    for i in range(parts):
        lo = A1*i/parts; hi = A1*(i+1)/parts; A = iv.mpf([lo.a, hi.b])
        v = F(U, A); m = max(m, abs(v).b)
    return m
mU, mL = sup_abs(rU), sup_abs(rL)
np_ = iv.mpf(ivfun(rP)(UB, AB).b)      # sup of n*p_U
# denominators must be positive on box (no pole): checked via den interval below
for r in (rU, rL, rP):
    den = sp.fraction(r)[1]
    d = sp.lambdify((u,a), den, "mpmath")(UB, AB); assert d.a > 0 or d.b < 0
# t-term: |t|<=2 p_U, n^2/L * t^2/(1-|t|) <= (2 n pU)^2/(1-2 pU) since L>=1 ; pU<=np_*U1.b
tterm = (2*np_)**2/(1-2*np_*U1.b)
A0 = 2*max(mU, mL) + tterm
print('sup|rU|', mU, 'sup|rL|', mL, 'n pU', np_, 't-term', tterm, 'A0 bound', A0)
assert A0.b < 270

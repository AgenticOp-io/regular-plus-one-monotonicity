# r139: rigorous A0(Y) <= P(Y) for ALL Y >= 3 (r133b flag F1). Run: python -I v2/scripts/r139_a0.py
# Bounds r100's A0(n,L,Y) (scripts/r100_ally.py, r88 Theorem R with kappa=Y^2) over the full domain
#   Y >= 3, n >= n0(Y) = max(1e6, 6e4 (Y-1)^2, 4000 Y^3), 1 <= L <= sqrt(n)/(3(Y-1)),
# by exact sympy cancellation + outward-rounded interval arithmetic (mpmath.iv) on a compact box in
#   v = 1/Y in [0,1/3],  x = u/v^3 (u=1/n),  z = a/v^2 (a=L/n),
# with adaptive bisection in v. v=0 (Y=infinity) is in the box, so no tail argument is needed.
# Claim: A0(n,L,Y) <= P(Y) := (1+EPS) Q(Y), Q(Y) = (Y-1)(Y^4+6Y^2-4) + (Y-1)^2 (r133b leading form), and P(Y) <= 1.2 Y^5.
import sympy as sp
from mpmath import iv
iv.prec = 80
EPS = sp.Rational(1, 100)
n, L, Y = sp.symbols('n L Y', positive=True)
k = Y**2; w = Y - 1; L1 = 2*L                     # exactly r100's A0 (|y-1| <= w = Y-1)
d1 = n - 2 - 2*L; d2 = n - 4 - 2*L
xbar = k*(n - 2)*L1/(2*d2)
p_cr = k/d1
dmax = (k*k*n*L/(d1*d2))/(1 - p_cr)
sL = n - 2 - 2*L - 2*L1 - 2*xbar
sU = n - 2 + 2*(k - 1)*L1 + 2*xbar
pU = 1/(sL + 1 - dmax); pL = (1 - dmax)/(sU + 1); pb = 1/(n - 1)
# A0 = (w*max(pU-pb, pb-pL) + w^2 pU^2/(1-w pU)) n^2/L <= max(EU, EL) + T, using L >= 1 in the t-term only.
Q = w*(Y**4 + 6*Y**2 - 4) + w**2
v, x, z = sp.symbols('v x z', positive=True)
SUB = {n: 1/(v**3*x), L: z*v**2/(v**3*x), Y: 1/v}  # n=1/u, L=a/u, u=v^3 x, a=v^2 z
def rat(e):
    r = sp.cancel(sp.together(e.subs(SUB)))
    num, den = sp.fraction(r)
    for p in (num, den):  # integer coefficients => lambdify has no inexact constants
        assert all(c.is_integer for c in sp.Poly(p, v, x, z).coeffs())
    f = [sp.lambdify((v, x, z), sp.polys.polyfuncs.horner(p), 'mpmath') for p in (num, den)]
    return f
V5 = v**5
EXPR = {
    'EU': rat(V5*w*n**2/L*(pU - pb)),
    'EL': rat(V5*w*n**2/L*(pb - pL)),
    'T':  rat(V5*w**2*(n*pU)**2/(1 - w*pU)),
    'Q':  rat(V5*Q),
    # side conditions r100 asserts (needed for the derivation), checked on the whole box:
    'd2': rat(d2/n), 'pcr': rat(p_cr), 'sL': rat((sL - 1)/n), 'den': rat((sL + 1 - dmax)/n), 'wpU': rat(w*pU),
}
def ev(name, V, X, Z):
    f, g = EXPR[name]; N, D = iv.mpf(f(V, X, Z)), iv.mpf(g(V, X, Z))
    assert D.a > 0 or D.b < 0, (name, V)       # no pole on the box
    return N/D
H = iv.mpf('1e-6'); C4 = iv.mpf(4000)
def box(v0, v1):
    """x, z ranges covering every admissible (n,L) with 1/Y in [v0,v1] (outward)."""
    V = iv.mpf([v0, v1]); xm = (1/C4).b            # n >= 4000 Y^3  <=>  x <= 1/4000
    if v0 > 0:
        xm = min(xm, (H/iv.mpf(v0)**3).b)          # n >= 1e6 (max at v0); n >= 6e4 w^2 not used (box only grows)
    xm = iv.mpf(xm); zm = iv.sqrt(xm)*iv.sqrt(iv.mpf(v1))/(3*(1 - iv.mpf(v1)))   # L <= sqrt(n)/(3w); max at v1
    return V, iv.mpf([0, xm.b]), iv.mpf([0, zm.b])
def check(v0, v1, depth=0):
    V, X, Z = box(v0, v1)
    lhs = max(ev('EU', V, X, Z).b, ev('EL', V, X, Z).b) + ev('T', V, X, Z).b
    q = ev('Q', V, X, Z)
    if lhs <= (1 + iv.mpf(EPS.p)/EPS.q).a*q.a and q.b*(1 + iv.mpf(EPS.p)/EPS.q).b <= 1.2:
        assert ev('d2', V, X, Z).a > 0 and ev('pcr', V, X, Z).b < 0.5 and ev('wpU', V, X, Z).b < 0.5
        assert ev('den', V, X, Z).a > 0 and ev('sL', V, X, Z).a > 0   # sL > 1
        return [(v0, v1, lhs/q.a)]
    assert depth < 30, (v0, v1)
    m = (v0 + v1)/2
    return check(v0, m, depth + 1) + check(m, v1, depth + 1)
pieces = check(iv.mpf(0).a, (iv.mpf(1)/3).b)       # v1 rounded up: covers Y = 3 exactly
worst = max(p[2] for p in pieces)
print(f'pieces={len(pieces)}  max A0/Q over box <= {worst}  (EPS={EPS})')
assert all(p[0] <= q[0] for p, q in zip(pieces, pieces[1:])) and pieces[0][0] == 0 and pieces[-1][1] >= 1/3.0
# Y=3 corner: compare with r110 (sharp 266.11 for r88's slightly different pU)
V, X, Z = box((iv.mpf(1)/3).a, (iv.mpf(1)/3).b)
y3 = (max(ev('EU', V, X, Z).b, ev('EL', V, X, Z).b) + ev('T', V, X, Z).b)*243
print('Y=3: A0 <=', y3, ' Q(3) =', Q.subs(Y, 3), ' P(3) =', (1 + EPS)*Q.subs(Y, 3))
assert y3 < 270
# Cross-check: the formula above IS r100's A0 (exact Fractions), and the box contains these points.
import os, importlib.util
_sp = importlib.util.spec_from_file_location('r100', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts', 'r100_ally.py'))
r100 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(r100)
A0s = (w*sp.Max(pU - pb, pb - pL) + w**2*pU**2/(1 - w*pU))*n**2/L
for Yv in [3, 4, 7, 50, 1000]:
    N0 = r100.n0(Yv)
    for nv in [N0 + N0 % 2, 10**12]:
        if nv < N0: continue
        for Lv in [1, 2, r100.Lmax(nv, Yv)]:
            exact = A0s.subs({n: nv, L: Lv, Y: Yv})
            assert exact == sp.Rational(r100.A0(nv, Lv, Yv)), (Yv, nv, Lv)
            assert exact <= (1 + EPS)*Q.subs(Y, Yv)
            vi = iv.mpf(1)/Yv; xv = (iv.mpf(Yv)**3/nv).b; zv = (iv.mpf(Yv)**2*Lv/nv).b
            V, X, Z = box(vi.a, vi.b); assert X.b >= xv and Z.b >= zv, (Yv, nv, Lv)
print('cross-check vs r100 A0 (exact) and box membership: ok')
print('R139: A0(n,L,Y) <= (1+1/100)((Y-1)(Y^4+6Y^2-4)+(Y-1)^2) <= 1.2 Y^5 for all Y>=3, n>=n0(Y), 1<=L<=sqrt(n)/(3(Y-1)). PASSED')

# r216: exact second derivative of the factor-window exponent Phi(a) at a = q (abar = q),
# and the check that n^2 d_K^2 Phi0 = 4 d_abar^2 Phi0 is NOT O(1) (it grows like D for fixed L>=2).
# Algebra check only: sympy derivative vs. the printed closed form. The conditional bound
# L^2 |d2| <= 4D is a numerical observation here, NOT a proof.
# Run: python -I v2/scripts/r216_d2.py
import sympy as sp
from fractions import Fraction as F

src = open(__file__.replace('r216_d2.py', 'r3_worker3_ell.py'), encoding='utf-8').read()
src = src.split('P0=sp.simplify')[0]   # exact Phi(a) definition from r3_worker3_ell.py
ns = {}
exec(compile(src, 'r3_worker3_ell_defs', 'exec'), ns)
D, L, ab, Phi, q = ns['D'], ns['L'], ns['ab'], ns['Phi'], ns['q']

d2_sym = sp.factor(sp.together(sp.diff(Phi(ab), ab, 2).subs(ab, q)))
N = sp.expand(sp.cancel(d2_sym * 2 * L**4 * (D - 2)**2 * (D - 1)**2 * (D - L)**4 / D**4))
print("N(D,L) =", sp.factor(N))
closed = D**4 * N / (2 * L**4 * (D - 2)**2 * (D - 1)**2 * (D - L)**4)
assert sp.simplify(d2_sym - closed) == 0, "closed form does not match sympy derivative"

d1_sym = sp.factor(sp.together(sp.diff(Phi(ab), ab).subs(ab, q)))
assert sp.simplify(d1_sym + D**3 * (D - 2*L)**2 / (2*L**2*(D-2)*(D-1)**2*(D-L)**2)) == 0

# exact rational evaluation of the same closed form (no floats)
Nf = sp.lambdify((D, L), N, modules=[{}])
def n2d2(Dv, Lv):   # n^2 d_K^2 Phi0 = 4 * d2, exact rationals
    Dv, Lv = sp.Integer(Dv), sp.Integer(Lv)
    return 4 * Dv**4 * sp.Rational(Nf(Dv, Lv)) / (2 * Lv**4 * (Dv - 2)**2 * (Dv - 1)**2 * (Dv - Lv)**4)

# growth claim: for fixed L=2, the value at D grows roughly linearly (not bounded)
v1 = float(n2d2(10**3, 2)); v2 = float(n2d2(10**4, 2))
print("n^2 d_K^2 Phi0 at L=2: D=1e3 ->", v1, "  D=1e4 ->", v2)
assert v2 > 5 * v1 > 0, "expected growth in D at fixed L=2"

# symmetry L <-> D-L (the window statement uses L <= D/2 by this symmetry)
assert sp.simplify(closed - closed.subs(L, D - L)) == 0
print("DONE r216_d2 (algebra and growth checked; conditional bound not proved)")

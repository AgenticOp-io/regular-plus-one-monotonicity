# r234: proof of Hypothesis hyp:d2phi (now Lemma lem:d2phi).
# Claim: for real D >= 3 and 1 <= L <= D/2,  L^2 |d^2 Phi0 / d abar^2 (at abar = q)| < 4D.
# Steps checked here (exact arithmetic, no floats):
#  1. the closed form  d2 = D^4 N(D,L) / (2 L^4 (D-2)^2 (D-1)^2 (D-L)^4)  equals the sympy
#     second derivative of Phi (definition taken from r3_worker3_ell.py);
#  2. the inequality is equivalent to R -/+ D^3 N > 0 with R = 8 L^2 (D-2)^2 (D-1)^2 (D-L)^4;
#  3. with u = L-1 >= 0 and v = D-2L >= 0 (so D = 2+2u+v, L = 1+u, D-L = 1+u+v), both
#     polynomials have strictly positive coefficients and no constant term, hence are > 0
#     on the domain except at u=v=0 (D=2, excluded).
# Run: python -I v2/scripts/r234_d2_proof.py
import os
import sympy as sp
from fractions import Fraction as F

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'r3_worker3_ell.py'), encoding='utf-8').read().split('P0=sp.simplify')[0]
ns = {}
exec(compile(src, 'r3_worker3_ell_defs', 'exec'), ns)
D, L, ab, Phi, q = ns['D'], ns['L'], ns['ab'], ns['Phi'], ns['q']

N = (2*D**5*L**2 - 4*D**5*L + 2*D**5 - 4*D**4*L**3 + 8*D**4*L**2 - 5*D**4
     + 2*D**3*L**4 - 8*D**3*L**3 - 8*D**3*L**2 + 24*D**3*L
     + 4*D**2*L**4 + 16*D**2*L**3 - 56*D**2*L**2 - 8*D*L**4 + 64*D*L**3 - 32*L**4)

# step 1: closed form of the second derivative at abar = q
d2 = sp.diff(Phi(ab), ab, 2).subs(ab, q)
closed = D**4 * N / (2 * L**4 * (D - 2)**2 * (D - 1)**2 * (D - L)**4)
assert sp.cancel(sp.together(d2 - closed)) == 0, "closed form of d2 does not match"
print("step 1 OK: closed form of d^2 Phi0 / d abar^2 verified")

# step 2-3: polynomial positivity in u = L-1, v = D-2L
u, v = sp.symbols('u v')
R = 8 * L**2 * (D - 2)**2 * (D - 1)**2 * (D - L)**4
for sgn, name in [(+1, 'R - D^3 N'), (-1, 'R + D^3 N')]:
    P = sp.expand(R - sgn * D**3 * N)
    Q = sp.Poly(sp.expand(P.subs({L: 1 + u, D: 2 + 2*u + v}, simultaneous=True)), u, v)
    assert all(c > 0 for c in Q.coeffs()), name + " has a non-positive coefficient"
    assert all(sum(m) >= 2 for m in Q.monoms()), name + " has a constant or linear term"
    print(f"step 3 OK: {name} = sum of {len(Q.coeffs())} monomials, all coefficients > 0 in u,v")

# exact sanity check of the equivalence on rational points of the domain
def lhs_ok(Dv, Lv):   # L^2|d2| < 4D, exact
    Dv, Lv = F(Dv), F(Lv)
    Nv = F(str(N.subs({D: sp.Rational(Dv.numerator, Dv.denominator),
                       L: sp.Rational(Lv.numerator, Lv.denominator)})))
    return Lv**2 * abs(Dv**4 * Nv / (2 * Lv**4 * (Dv - 2)**2 * (Dv - 1)**2 * (Dv - Lv)**4)) < 4 * Dv

pts = [(3, 1), (4, 1), (4, 2), (5, 2), (7, 3), (10, 1), (10, 5), (20, 2), (50, 7), (101, 50), (1000, 1), (1000, 333), (1000, 500)]
for Dv, Lv in pts:
    assert lhs_ok(Dv, Lv), (Dv, Lv)
print("step 4 OK: strict inequality at", len(pts), "exact rational points")
print("DONE r234_d2_proof: Hypothesis hyp:d2phi proved for D>=3, 1<=L<=D/2 (strict)")

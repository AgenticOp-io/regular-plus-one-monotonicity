"""r220a: exact check of lem:cumulant-constant: c3 + c1 - 2 c2 = 0 in Q(a, lambda).
Run: python -I v2/scripts/r220a_cumulant_identity.py   (asserts; no floating point)"""
import sympy as sp

a, l = sp.symbols('a lambda')
Lam = l * (1 - l)
c1 = -sp.Rational(1, 6) - 1 / (12 * Lam)
c2 = -(5*a**2*l - 6*a**2 - 5*a*l**2 + 6*a*l - l**2 + l) / (12*a*(a - l)*(l - 1))
c3 = -(8*a**2*l**2 - 10*a**2*l + a**2 - 8*a*l**3 + 10*a*l**2 - a*l - 2*l**3 + 2*l**2) / (12*a*l*(a - l)*(l - 1))
assert sp.cancel(sp.together(c3 + c1 - 2*c2)) == 0
# lemma's formula for c1 is also reproduced: c1 = -1/6 - 1/(12 Lambda)
print("r220a: c3+c1-2c2 = 0 exactly (sympy cancel). OK")

"""r225 G9: exact polynomial identities used in prop:linear-below-sqrt and prop:half-below-sqrt.
Run: python -I v2/scripts/r225_g9_identity.py"""
import sympy as sp
L, a = sp.symbols('L a', positive=True)
lin = (L**3*(a-1)**2/(4*a**2)
       - L*(a-1)*(L**2*(a-1) - 2*L*(a-1) - 2*a)/(4*a**2)
       - L*(a-1)*(L*(a-1) + a)/(2*a**2))
assert sp.simplify(lin) == 0
half = L**3/4 - L*(L**2 - 2*L + 2)/4 - L*(L - 1)/2
assert sp.expand(half) == 0
assert sp.exp(5) < 256 and sp.N(sp.exp(5)) < 149   # (e^4/256) <= e^-1
print("linear-length and half-degree 1/n coefficient identities hold exactly; e^5<256")

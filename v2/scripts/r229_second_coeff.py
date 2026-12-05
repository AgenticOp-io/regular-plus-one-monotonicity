# r229 G37 item: second coefficient of the half-degree package (main.tex ~459).
# Checks the displayed identity: -L(8L^3-24L^2+15L-3)/(6 n^2) has 1/n^2 coefficient
# -4L^4/3+4L^3-5L^2/2+L/2. Checks only the algebra, not the package itself.
import sympy as sp
L = sp.symbols('L')
lhs = -L*(8*L**3 - 24*L**2 + 15*L - 3)/6
rhs = -sp.Rational(4, 3)*L**4 + 4*L**3 - sp.Rational(5, 2)*L**2 + L/2
assert sp.expand(lhs - rhs) == 0
print("second coefficient identity: OK")

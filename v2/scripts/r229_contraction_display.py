# r229 G37 item: display -L^2(2n-1)/(2n(n-1)^2) (main.tex ~8488) and its expansion
# -L^2/n^2 + O(L^2/n^3). Checks the identity -L^2 n/(2(n-1)^2) + L^2/(2n) = display.
import sympy as sp
n, L = sp.symbols('n L', positive=True)
lhs = -L**2*n/(2*(n-1)**2) + L**2/(2*n)
rhs = -L**2*(2*n-1)/(2*n*(n-1)**2)
assert sp.simplify(lhs - rhs) == 0
e = sp.symbols('e', positive=True)
print("expansion:", sp.series(rhs.subs(n, 1/e), e, 0, 4))
lead = sp.limit(rhs*n**2, n, sp.oo)
print("n^2 * display -> ", lead)
assert lead == -L**2
print("display identity and -L^2/n^2 leading term: OK")

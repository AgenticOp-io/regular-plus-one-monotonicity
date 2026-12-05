# r229 G37 item: limit of [L^2 n(n-1-L)/(2(n-1)^2) - (L-2)L^2/(2n)] / (EK)^2 (main.tex ~7653),
# with EK = nL^2/(2(n-1)) (the proposition's identity sp = nL^2/(2(n-1))).
import sympy as sp
n, L = sp.symbols('n L', positive=True)
num = L**2*n*(n-1-L)/(2*(n-1)**2) - (L-2)*L**2/(2*n)
EK = n*L**2/(2*(n-1))
ratio = sp.simplify(num/EK**2)
lim = sp.limit(ratio, n, sp.oo)
print("limit:", sp.simplify(lim))
assert sp.simplify(lim - 2/L**2) == 0
# O(1/n) remainder
print("series in 1/n:", sp.series(ratio.subs(n, 1/sp.symbols('e', positive=True)), sp.symbols('e', positive=True), 0, 2))

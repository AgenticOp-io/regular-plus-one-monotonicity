# r235: symbolic expansion of the exact kappa_[2] and remainder R = kappa2 - (L^2 - L^3)/n
import sympy as sp
n, L = sp.symbols('n L', positive=True)
E = n*L/2
nL = n*L
p_adj = L*(L-1)/((n-1)*(n-2))
N_dis = E*(E-1) - nL*(L-1)
p_dis = 4*N_dis/(n*(n-1)*(n-2)*(n-3))
k1 = n*L**2/(2*(n-1))
k2 = sp.together(nL*(L-1)*p_adj + N_dis*p_dis - k1**2)
R = sp.factor(sp.together(k2 - (L**2 - L**3)/n))
print("R =", R)
# series in u = 1/n with L fixed: check n^2 R is polynomial in L of degree <= 4 at leading order
u = sp.symbols('u', positive=True)
Ru = sp.simplify(R.subs(n, 1/u))
ser = sp.series(Ru/u**2, u, 0, 1).removeO()
print("n^2 R (order u^0 coefficient):", sp.factor(sp.simplify(ser)))

"""r231 (S) diagnostic: formal 1/n expansion of the displayed series in prop:linear-below-sqrt.
FORMAL check only (coefficients of a formal series in x=1/n); it is NOT a proof of the O(L^4/n^2) remainder.
Run: python -I v2/scripts/r231_s_expansion.py"""
import sympy as sp
L, a, x = sp.symbols('L a x', positive=True)   # x = 1/n
n = 1/x
D = a*n
lam = (D-1)/(n-2)
p = L/(n-1)
c = -(2*L-1)*(a-1)/(a*n)
z = sp.exp(c)/lam
u = p*(z-1)
alpha = u/(1+u)
s = L*n/2
m = s*alpha
mu = n*L*(L-1)/2*alpha**2
F = (L*n/2)*sp.log(1+p*(z-1)) - L**2/2*(1/lam-1) + L**2*(a-1)*(L*a+L+a-1)/(2*a**2*n) \
    + m*(m-1)/(L*n) - mu/L
ser = sp.series(F, x, 0, 4).removeO()
c0 = sp.simplify(ser.coeff(x, 0))
c1 = sp.simplify(ser.coeff(x, 1))
target = L*(a-1)*(L*(a-1)+a)/(2*a**2)
assert c0 == 0
assert sp.simplify(c1 - target) == 0
for k in (2, 3):
    ck = sp.together(sp.simplify(ser.coeff(x, k)))
    deg = sp.degree(sp.numer(ck), L) - sp.degree(sp.denom(ck), L)
    assert deg <= k + 2, (k, deg)   # L^j/n^k with j<=k+2, i.e. O(L^4/n^2) after the 1/n term
    print("x^%d coefficient has L-degree %d (<= %d)" % (k, deg, k + 2))
print("formal x^0 = 0, x^1 = claimed 1/n term; higher-order L-degree pattern holds to x^3 (formal only)")

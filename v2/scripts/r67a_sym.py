# r67a: symbolic check that ln F - dG0 = O(1/n^2) on the cycle path, with the 1/n^2 coefficient of degree <= 2 in D (at fixed j,k).
# Case 1 (step j, 2<=j<k): specials v_0 (D-1), v_1..v_{j-2} (D-2), u=v_{j-1} (D-1); v generic.  j=1: regular base.
# Case 2 (closing step): specials v_0, v_{k-1} (D-1), v_1..v_{k-2} (D-2).
import sympy as sp
e, D, j, k = sp.symbols('epsilon D j k', positive=True)  # epsilon = 1/n
n = 1 / e
def G0(s1, s2): lam = s2 / (2 * s1); return -lam - lam**2
def check(name, M, s2, a, b, ng, lnpF):
    dG0 = G0(M - 2, s2 - 2 * (a - 1) - 2 * (b - 1)) - G0(M, s2)
    lnF = sp.log(M - 1) - sp.log(a * b) + lnpF - sp.log(1 - (a - 1) * (b - 1) / (M - 2))
    ser = sp.series(lnF - dG0, e, 0, 3).removeO()
    c1 = sp.simplify(ser.coeff(e, 1)); c2 = sp.factor(sp.simplify(ser.coeff(e, 2)))
    print(name, " coeff 1/n:", c1, "  coeff 1/n^2:", c2)
    assert c1 == 0
    return c2
m = D - 1
# Case 1, j = 1 (regular base): p exact D/(n-1)
check("case1 j=1", n * D, n * D * (D - 1), D, D, n - 1, sp.log(D / (n - 1)))
# Case 1, j >= 2
ng = n - j; M = ng * D + 2 * m + (j - 2) * (D - 2); s2 = ng * D * (D - 1) + 2 * m * (m - 1) + (j - 2) * (D - 2) * (D - 3)
c = check("case1 j>=2", M, s2, m, D, ng, sp.log(m * (m + ng * D) / (M * ng)))
print("   leading D-degree of 1/n^2 coeff:", sp.degree(sp.numer(sp.together(c)), D) - sp.degree(sp.denom(sp.together(c)), D))
# Case 2
ng = n - k; M = ng * D + 2 * m + (k - 2) * (D - 2); s2 = ng * D * (D - 1) + 2 * m * (m - 1) + (k - 2) * (D - 2) * (D - 3)
kap = (m - 1) * D * (M + s2 - 2 * m * (m - 1) - D * (D - 1)) / M**2
rho = 1 + 1 / m + kap / (m * (m - 1)); q = (m - 1) * D / M
c = check("case2", M, s2, m, m, ng, sp.log(m * (2 * m + ng * D) / M / (1 + ng * (rho - q * (rho - 1)))))
print("   leading D-degree of 1/n^2 coeff:", sp.degree(sp.numer(sp.together(c)), D) - sp.degree(sp.denom(sp.together(c)), D))

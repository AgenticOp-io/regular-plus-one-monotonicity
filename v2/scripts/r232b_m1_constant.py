# r232b: partial m=1 constant from the IM25 Thm 1.2 expansion at host K_n, d = L*1, lambda fixed.
# Exact sympy. Computes, exactly in n:
#   E R_4(Y)                     (= kappa_1(R_4), the r=1 term from the quartic part)
#   kappa_2(R_3(Y))/2!           (the r=2 term from the cubic part)
# and asserts their n->oo limits sum to c_1 = -1/6 - 1/(12 Lam).
# NOT computed here (so the m=1 constant is NOT proved): kappa_2 of R_4 and of
# cross terms with R_5, R_6; kappa_3 and kappa_4 of R (only heuristic order n^{-1/2}).
import random
import sympy as sp
from sympy import Rational as Q

n, Lam, lam = sp.symbols('n Lambda lambda', positive=True)

# 1) Gaussian covariance of Y: density ~ exp(-1/2 Lam n y^T A y), n*A = (N-2)I + J.
for N in range(4, 8):
    P = Lam * ((N - 2) * sp.eye(N) + sp.ones(N, N))     # precision = Lam * n * A
    C = P.inv()
    tv = sp.Matrix(sp.symbols('t0:%d' % N))
    quad = sum((tv[j] + tv[k])**2 for j in range(N) for k in range(j + 1, N))
    A = ((N - 2) * sp.eye(N) + sp.ones(N, N)) / N
    assert sp.expand(N * (tv.T * A * tv)[0] - quad) == 0        # n A is the matrix of the quadratic form
    sig2 = sp.simplify(C[0, 0] + C[1, 1] + 2 * C[0, 1])
    assert sp.simplify(sig2 - Q(2) / (Lam * (N - 1))) == 0       # Var(Y_j+Y_k)
    sh = sp.simplify(C[0, 0] + C[0, 2] + C[1, 0] + C[1, 2])      # Cov(Y_0+Y_1, Y_0+Y_2)
    dj = sp.simplify(C[0, 2] + C[0, 3] + C[1, 2] + C[1, 3])      # Cov(Y_0+Y_1, Y_2+Y_3)
    assert sp.simplify(sh - (N - 3) / (Lam * (N - 1) * (N - 2))) == 0
    assert sp.simplify(dj + Q(2) / (Lam * (N - 1) * (N - 2))) == 0
print("Gaussian covariance checks passed (n=4..7)")

# 2) Edge covariances as exact functions of n (the same algebra for all n >= 4).
s = Q(2) / (Lam * (n - 1))
c_sh = (n - 3) / (Lam * (n - 1) * (n - 2))
c_dj = -Q(2) / (Lam * (n - 1) * (n - 2))

# 3) E R_4: R_4 = c_4 * sum_{j<k} Z_{jk}^4, c_4 = (1-6Lam)Lam/24 (IM25 Thm 1.2 text), E Z^4 = 3 s^2.
Ne = n * (n - 1) / 2
ER4 = (1 - 6 * Lam) * Lam / 24 * Ne * 3 * s**2
ER4 = sp.simplify(ER4)
L_ER4 = sp.limit(ER4, n, sp.oo)
assert sp.simplify(L_ER4 - (1 - 6 * Lam) / (4 * Lam)) == 0

# 4) kappa_2(R_3)/2!: R_3 = c_3 * sum Z^3, c_3 = -(i/6)(1-2lam)Lam, so c_3^2 = -(1/36)(1-2lam)^2 Lam^2.
#    Cov(X^3,W^3) = 9 c s t + 6 c^3 (centred Gaussians, variances s,t, covariance c); Var X^3 = 15 s^3.
n_sh = n * (n - 1) * (n - 2)                          # ordered pairs of edges sharing one vertex
n_dj = Ne * (n - 2) * (n - 3) / 2                     # ordered pairs of disjoint edges
VarS = Ne * 15 * s**3 + n_sh * (9 * c_sh * s**2 + 6 * c_sh**3) + n_dj * (9 * c_dj * s**2 + 6 * c_dj**3)
T = sp.Symbol('T')                                    # T = (1-2lam)^2 = 1-4Lam (checked below)
assert sp.expand((1 - 2 * lam)**2 - (1 - 4 * lam + 4 * lam**2)) == 0
k2_half = Q(1, 2) * (-Q(1, 36)) * (1 - 4 * Lam) * Lam**2 * VarS
L_k2 = sp.simplify(sp.limit(sp.simplify(k2_half), n, sp.oo))
print("lim E R_4 =", sp.simplify(L_ER4))
print("lim kappa_2(R_3)/2! =", L_k2)
# Target: c_1 - lim E R_4 must equal lim kappa_2(R_3)/2!
c1 = -Q(1, 6) - 1 / (12 * Lam)
gap = sp.simplify(c1 - L_ER4 - L_k2)
print("c_1 - (lim E R_4 + lim kappa_2(R_3)/2!) =", gap)
assert gap == 0
print("PARTIAL CHECK PASSED: the two computed pieces sum to c_1; other cumulant terms not computed")

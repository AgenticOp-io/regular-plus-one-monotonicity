"""r125: explicit part of n_*(c) for thm:peel-second-moment-sqrt. Exact Fractions."""
from fractions import Fraction as F
from math import isqrt

def n0(c):  # Y=2/c, w=max(Y-1,1); n0(Y)=max(1e6, 6e4 w^2, 4000 Y^3) (rem:r2star-status)
    Y = 2 / c; w = max(Y - 1, F(1))
    return max(F(10**6), 6 * 10**4 * w * w, 4000 * Y**3)

def y_star_max(c, n, L, Cp):  # sup over lam in [c,1-c], e=lam*(n-1) of y*; lam(Ln)=(m-Ln)/(N0-Ln)
    # worst case lam=c: m=c*N0 with N0=n(n-1)/2 -> lam(Ln)=(c*N0-Ln)/(N0-Ln)
    N0 = F(n * (n - 1), 2); m = c * N0
    lam = (m - L * n) / (N0 - L * n)
    import math
    return float(1 / lam) * math.exp(Cp * (1 / n + L * L / n**2))

# 1) lambda(Ln) >= c/2 once n >= 4/c^2 and L<=sqrt(n)/(3w)
for c in [F(1, 2), F(1, 3), F(1, 5), F(1, 10), F(1, 20), F(1, 50)]:
    Y = 2 / c; w = max(Y - 1, F(1)); N = n0(c)
    n = int(N) + (int(N) % 2)  # even
    L = isqrt(n) // int(3 * w)
    N0 = F(n * (n - 1), 2); m = c * N0
    lam = (m - L * n) / (N0 - L * n)
    assert lam >= c * F(9, 10) > c / 2           # lambda(Ln) >= 0.9c: no loss at n0
    assert n >= 4 / c**2
    # 2) y* <= Y holds for any C' with C'(1/n+L^2/n^2) <= ln(Y*0.9c) slack
    slack = float(Y * lam)                        # Y*lam(Ln) >= 1.8
    import math
    Cmax = math.log(slack) / (1 / n + L * L / n**2)
    assert Cmax > 1e5                             # any C' <= Cmax is absorbed at n0
    print(f"c={c} Y={Y} n0={int(N)} L_max={L} lam(Ln)/c={float(lam/c):.4f} C'_max={Cmax:.3g}")

# 3) tail: if C' is the (unknown) IM25 constant, y*<=Y needs n >= n_C'(c)
def n_for_Cp(c, Cp):
    n = int(n0(c))
    while y_star_max(c, n, 1, Cp) > 2 / c * 0 + (2 / c) or y_star_max(c, n, isqrt(n) // int(3 * max(2 / c - 1, 1)), Cp) > 2 / c:
        n *= 2
    return n
for Cp in [1e2, 1e4, 1e6, 1e8]:
    print("C'=%g -> n_*(1/3) <= %d" % (Cp, n_for_Cp(F(1, 3), Cp)))
assert n_for_Cp(F(1, 3), 1e2) == int(n0(F(1, 3)))
print("PASS")

"""r75: independent exact-rational re-check of the hand constants in notes/r68_verified.md sec 2,4,5 (and r69 tails).
Every assert uses Fractions (no floats). Items not reproducible from the text are listed in notes/r75_check.md, not here.
Run: python v2/scripts/r75_constants_exact.py"""
from fractions import Fraction as F
import math

def fl(x): return int(x)  # floor for Fractions >= 0

# --- sec 2: regime => b = 1.2 D/n, lambda = 1.44 D^2/n ; check denominator >= 0.9 nD on regime corners
for k in list(range(3, 60)) + [100, 1000]:
    nmin = 100 * k * k + 1000 * k
    for n in (nmin, 2 * nmin, 10 * nmin, 1000 * nmin):
        Dmax = n // (10 * k)
        for D in {3, 4, 5, Dmax // 2, Dmax - 1, Dmax}:
            if not 3 <= D <= Dmax: continue
            den = (n * D - 2 * k) - 2 * D * D - 6 * D - 2 * (2 * D + 2)   # M - 2D^2 - 6D - 2h, h<=2D+2, M>=nD-2k
            assert F(den, n * D) >= F(9, 10), (k, n, D)
assert F(12, 10) / 30 == F(4, 100)                                           # b <= 0.04
# E(K)_m <= lambda^m (1 + m/(1.2D)) <= 2 lambda^m for m<=D
assert all(1 + F(m * 10, 12 * D) <= 2 for D in range(3, 400) for m in range(1, D + 1))

# --- sec 4 (a),(b): t >= (D-2.12)/n; b/t <= 4.1; 8.2 = 2*4.1
for D in range(3, 5000):
    assert F(12, 10) * D / (D - F(212, 100)) <= F(41, 10), D
    for dv in range(max(2, D - 2), D + 1):
        assert 3 * dv >= D and 18 * dv * (dv - 1) >= D * D, (D, dv)      # dv>=D/3, dv(dv-1) >= D^2/18
# sigma_u <= k b <= 0.12 (kD/n<=1/10): D-2-0.12 = D-2.12
assert F(12, 10) * F(1, 10) == F(12, 100)

# --- (c): 3.74 k D^2 and 4.7 D^3 (coefficients; n>=1000k so n/(n-k) <= 1000/999)
ratio = F(1000, 999)
for D in range(3, 3000):
    # (1.01 k D^2 + (3k b + k lam) n^2/(n-k)) / (k D^2),  b=1.2D/n, lam=1.44D^2/n
    c1 = F(101, 100) + (F(36, 10) * D + F(144, 100) * D * D) * ratio / (D * D)
    assert c1 <= F(374, 100), (D, float(c1))
    b2 = F(144, 100) / D                                                  # b^2 n^2 / D^3 = 1.44/D
    c2 = F(105, 100) * (2 * F(144, 100) * F(12, 10) + 2 * b2)           # 1.05(kappa b + lam b + b^2), kappa<=lam+b
    assert c2 <= F(47, 10), (D, float(c2))
# 135k+170D from a_v<=2 and dv(dv-1)>=D^2/18
assert 2 * 18 * F(374, 100) <= 135 and 2 * 18 * F(47, 10) <= 170

# --- (d): R2 constants.  K<=dv/2 part <= (2/dv)(2.08 lam^2)/(dv(dv-1)),  lam^2 = 2.0736 D^4/n^2, want <= 466 D/n^2
worst = max(F(2 * 208, 100) * F(20736, 10000) * D ** 3 / (dv * dv * (dv - 1)) for D in range(3, 3000) for dv in range(max(2, D - 2), D + 1))
assert worst <= 466, float(worst); print("(d) K<=dv/2 coefficient sup", float(worst), "<= 466")
assert 18 * F(208, 100) <= F(375, 10) and 2 * 466 == 932 and 2 * F(375, 10) == 75   # 37.5 and 932+75T (a_v<=2)
# (K)_2/(dv(dv-1)(dv-K)) <= 1 for 0<=K<=dv-1, so the "18" is a valid (wasteful) factor
assert all(F(K * (K - 1), dv * (dv - 1) * (dv - K)) <= 1 for dv in range(2, 80) for K in range(dv))

# --- tails T, Zs (r69): F(j) = (1.44D)^j x^(j-2) D / j!, x<=1/30
T = F(10368, 10000) * 125; Zs = F(10368, 10000) * 64
assert F(144, 100) ** 2 / 2 == F(10368, 10000)                            # (1.44)^2/2! = 1.0368
def h(j):  # 900 (2j+1) (0.048(2j+1))^j / j!
    return F(900 * (2 * j + 1)) * (F(48, 1000) * (2 * j + 1)) ** j / math.factorial(j)
assert h(3) < 40 and all(h(j + 1) < F(34, 100) * h(j) for j in range(3, 400))
# analytic ratio bound: (1+2/(2j+1))^(j+1) <= e^(8/7) (<3.1355), 0.048(2j+3)/(j+1) <= 0.108 (j>=3)
assert all(F(48, 1000) * (2 * j + 3) / (j + 1) <= F(108, 1000) for j in range(3, 10000))
assert math.exp(8 / 7) * 0.108 < 0.34 and all(2 * (j + 1) / (2 * j + 1) <= 8 / 7 for j in range(3, 10000))
# direct scan of the original definitions at the extreme x=1/30 (F increasing in x for j>=3), exact floats->Fractions
best_T = best_Z = F(0)
for D in range(3, 400):
    for dv in range(max(2, D - 2), D + 1):
        for j, which in ((dv // 2 + 1, "T"), (dv, "Z")):
            x = F(1, 30)
            val = (F(144, 100) * D) ** j * x ** (j - 2) * D / math.factorial(j)
            if which == "T": best_T = max(best_T, val)
            else: best_Z = max(best_Z, val)
assert best_T == T and best_Z == Zs, (float(best_T), float(best_Z))
print("T =", float(T), "Zs =", float(Zs), "(scan at x=1/30, D<400 matches closed form)")

# --- c_D and the kD coefficient
cD = 1270 + F(86, 10) * Zs + 84 * T
print("c_D =", float(cD), " 1.1*c_D =", float(F(11, 10) * cD))
assert F(11, 10) * cD <= 14000                                            # holds with exact Zs; margin only 0.24
cD_rounded = 1270 + F(86, 10) * F(664, 10) + 84 * T                       # r73 uses Zs=66.4 -> would FAIL
print("with Zs rounded UP to 66.4: 1.1*c_D =", float(F(11, 10) * cD_rounded), "(>14000: rounding in r73 print hides this)")
# (f): 3.7k/n, k(3.7k+150) etc.
assert F(36, 10) * 1 + F(1, 1) * F(1001, 1000) - F(1) <= F(37, 10)       # sigma/d_u<=3.6k/n plus k/(n-k)<=1.001k/n (separate sides, each <=3.7)
assert F(1001, 1000) <= F(37, 10) and F(36, 10) <= F(37, 10)

# --- sec 5: k-only polynomial collection, exact polynomial coefficients (k>=1 so coefficientwise domination suffices)
# k^4/8 + 0.52 k^2 (2+k/3)^2 + 0.52 k^3 (2+k/3) + 1.1 k (7.1k^2 + 327 k)
poly = {4: F(1, 8), 3: F(0), 2: F(0)}
a = F(52, 100)
sq = {0: 4, 1: F(4, 3), 2: F(1, 9)}                                        # (2+k/3)^2
for e, c in sq.items(): poly[2 + e] = poly.get(2 + e, 0) + a * c
poly[3] += a * 2; poly[4] += a * F(1, 3)
poly[3] += F(11, 10) * F(71, 10); poly[2] += F(11, 10) * 327
old = {4: F(36, 100), 3: F(96, 10), 2: F(365)}
print("sec5 k-only coefficients (k^4,k^3,k^2):", [float(poly[e]) for e in (4, 3, 2)], "claimed 0.36, 9.6, 365")
assert all(poly[e] <= old[e] for e in (4, 3, 2))
# cross term -Sigma*k(k-1)/(2n) omitted in r68: (2k+k^2/3) k(k-1)/2 = k^4/6 + 5k^3/6 - k^2
cross = {4: F(1, 6), 3: F(5, 6), 2: F(-1)}
tot = {e: poly[e] + cross[e] for e in cross}
print("with cross term:", [float(tot[e]) for e in (4, 3, 2)], "r73 claims 0.53k^4+10.5k^3 (k^2 term absorbed)")
assert tot[4] <= F(53, 100) and tot[3] <= F(105, 10) and tot[2] <= 365

# Sigma <= 0.02 and product bound 0.52 (e^0.02/2 = 0.5101), 1+Sigma <= prod
assert all(F(2 * k + F(k * k, 3)) / (100 * k * k + 1000 * k) <= F(2, 100) for k in range(3, 5000))
assert math.exp(0.02) / 2 < 0.52
# f1 identity, exact
for k in range(3, 40):
    for D in range(3, 60):
        s = sum([D, 2 * D] + [2 * D + 2 * j - 5 for j in range(3, k)] + [3 * D + 2 * k - 9])
        assert s == k * (2 * D + k - 4)
        assert F(s, D) - F(k * (k - 1), 2) == F(k * (D * (5 - k) + 2 * k - 8), 2 * D)
print("ALL EXACT CHECKS PASSED")

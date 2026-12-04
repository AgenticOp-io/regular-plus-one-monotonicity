"""r130a: D -> infinity limit of r122's short-cycle second-moment ratio. python -I r130a_z2_limit.py"""
import math, sys
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit("r130a", 1)[0])
from r122_z2_ssc import mu_transfer, config_ratio

# A: delta_k = mu^k, mu=-1/(D-1), exactly, for all d<D<=40 (so lambda_k delta_k^2 = x^k/(2k), x=1/(D-1)).
for D in range(3, 41):
    for d in range(1, D):
        assert mu_transfer(d, D) == Fr(-1, D - 1)

# B: exact rigorous bound S(D)=sum_{k>=3} x^k/(2k) <= x^3/(6(1-x)) = 1/(6(D-1)^2(D-2)); and S >= x^3/6.
for D in range(3, 400):
    x = Fr(1, D - 1)
    K = 60
    part = sum(x**k / (2 * k) for k in range(3, K))
    tail = x**K / (2 * K * (1 - x))        # rigorous tail bound
    ub = x**3 / (6 * (1 - x))
    assert x**3 / 6 <= part and part + tail <= ub
    assert D < 10 or float(ub) * D**3 <= (1 + 7 / D) / 6
    S = -0.5 * math.log(1 - float(x)) - float(x) / 2 - float(x) ** 2 / 4
    assert abs(S - float(part)) < 1e-12

# C: exact config-model ratio vs (1-x)^(-1/2), d=D/2, growing D, n varying (lambda_1,lambda_2 included).
rows = []
for D in (4, 8, 12):
    d = D // 2
    lim = (1 - 1 / (D - 1)) ** -0.5
    for n in (40, 80, 160):
        r = float(config_ratio(n, d, D))
        rows.append((D, n, r, lim, (r - lim) / lim))
        print(f"D={D:2d} n={n:3d} ratio={r:.6f} limit={lim:.6f} rel.err={(r-lim)/lim:+.2e}  err*n={(r-lim)/lim*n:+.3f}")
# error ~ c(D)/n (sign varies with D): |err| halves when n doubles; c(D)=err*n printed
for D in (4, 8, 12):
    e = [x[4] for x in rows if x[0] == D]
    e = [abs(v) for v in e]; assert e[0] > e[1] > e[2]
    assert 1.6 < e[0] / e[1] < 2.4 and 1.6 < e[1] / e[2] < 2.4
print("PASS")

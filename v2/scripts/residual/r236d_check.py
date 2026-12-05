"""r236d: exact checks of the algebra in lem:residual-window-host (python -I).

McKay 1985 Thm 4.6 for constant h and r-regular forbidden X on n vertices:
e = hn/2, lam = sum h(h-1)/(4e), mu = sum_{ij in X} h^2/(2e), Dhat = 2 + h(3h/2 + x + 1).
Checks (exact Fractions, grid only, sanity not proof):
  lam + lam^2 = (h^2-1)/4,  mu = h r / 2,
  exponent of N(C,g;M)/N(C,g) = d/2 + 1/4 for every g,
  Dhat <= 4 g (g+d+1) and Dhat^2/e <= 64 g (g+d+1)^2 / n for h in {g-1, g}, g >= 2.
"""
from fractions import Fraction as F


def mckay(h, r, n):
    e = F(h * n, 2)
    lam = F(n * h * (h - 1)) / (4 * e)
    mu = F(r * n, 2) * h * h / (2 * e)
    return lam, mu


for n in (10, 12, 100, 1000):
    for g in range(2, 12):
        for d in range(0, 8):
            lg, mg = mckay(g, d, n)
            lh, mh = mckay(g - 1, d + 1, n)
            assert lg + lg ** 2 == F(g * g - 1, 4) and mg == F(g * d, 2)
            assert mh == F((g - 1) * (d + 1), 2)
            expo = (lg + lg ** 2 + mg) - (lh + lh ** 2 + mh)
            assert expo == F(d, 2) + F(1, 4), (n, g, d, expo)
            for h, x in ((g, d), (g - 1, d + 1)):
                dh = 2 + h * (F(3, 2) * h + x + 1)
                e = F(h * n, 2)
                assert dh <= 4 * g * (g + d + 1)
                assert dh ** 2 / e <= F(64 * g * (g + d + 1) ** 2, n)
print("r236d_check: all asserts pass")

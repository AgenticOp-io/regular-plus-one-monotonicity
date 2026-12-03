# r99: (Tri) numerics + L=1 exact kappa_[3] scaling. python -I scripts/r99_tri.py
import numpy as np
from fractions import Fraction as Fr
from math import comb
rng = np.random.default_rng(99)

def kfac3(n, u):  # L=1 gas: weights u^k C(n/2,k)/Q_k^2, Q_k=(n-1)(n-3)..(n-2k+1); exact
    m = n // 2; w = []; Q = Fr(1)
    for k in range(m + 1):
        if k: Q *= (n - 2 * k + 1)
        w.append(Fr(u) ** k * comb(m, k) / Q ** 2)
    Z = sum(w)
    E = lambda f: sum(f(k) * wk for k, wk in enumerate(w)) / Z
    f1 = E(lambda k: k); f2 = E(lambda k: k * (k - 1)); f3 = E(lambda k: k * (k - 1) * (k - 2))
    return f3 - 3 * f2 * f1 + 2 * f1 ** 3

print("L=1: kappa_[3](N) n^2 (T3 needs O(1); observed decay is much faster than 1/n)")
for u in (Fr(1, 2), Fr(1), Fr(2)):
    vals = [float(kfac3(n, u)) * n**2 for n in (20, 40, 80, 160)]
    print(" u=%s" % u, ["%.4g" % v for v in vals])
    assert all(0 < v < 1 for v in vals) and vals[-1] < vals[0] / 3   # decays ~1/n

def pm(n):
    p = rng.permutation(n); return p[0::2], p[1::2]

def sample(n, L):  # uniform ordered tuple of pairwise disjoint PMs (full rejection)
    while True:
        A = np.zeros((n, n), dtype=np.int32); ok = True
        for _ in range(L):
            a, b = pm(n)
            if A[a, b].any(): ok = False; break
            A[a, b] = A[b, a] = 1
        if ok: return A

print("MC E[#triangles] vs (L-1)^3/6 and proved bound  E t <= C(n,3) L(L-1)(L-2)/((n-1)(n-4L+2)^2)")
for n, L, N in ((30, 3, 4000), (60, 3, 4000), (60, 4, 1500), (120, 4, 1500)):
    ts = np.array([np.trace(np.linalg.matrix_power(sample(n, L), 3)) / 6 for _ in range(N)])
    bound = comb(n, 3) * L * (L - 1) * (L - 2) / ((n - 1) * (n - 4 * L + 2) ** 2)
    m, se = ts.mean(), ts.std() / N**0.5
    print(f" n={n} L={L}: E t={m:.3f}+-{se:.3f}  (L-1)^3/6={(L-1)**3/6:.3f}  bound={bound:.3f}  L^3={L**3}")
    assert m - 4 * se <= bound and bound <= 4 * L**3 / 6 + 1e-9

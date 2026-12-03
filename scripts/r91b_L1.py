"""r91b: L=1 exact tilted kappa_[3] for large n.

L=1: F1,F2 iid uniform perfect matchings of K_n, n=2m.  E (T)_k = (m)_k * (2m-2k-1)!!/(2m-1)!!
(ordered k-sets of edges of F2 times P(all in F1)), so f(1+u) = sum_k a_k u^k/k! with
a_k = prod_{j<k} (m-j)/(2m-1-2j).  kappa_[3]^{(x)} = x^3 (log f)'''(x).  Checked against
direct enumeration (r91b_ursell.analyse) for n<=12.  Exact Fractions.
Run: python -I scripts/r91b_L1.py
"""
from fractions import Fraction as Fr
import importlib.util, os, sys


def coeffs(n):
    m = n // 2
    a = [Fr(1)]
    for j in range(m):
        a.append(a[-1] * Fr(m - j, 2 * m - 1 - 2 * j))
    return a          # a_k = E(T)_k, k=0..m


def k3_at(n, x):
    a = coeffs(n)
    u = Fr(x) - 1
    # f^{(r)}(x) = sum_k a_k u^{k-r}/(k-r)!
    fact = [1]
    for i in range(1, len(a) + 1):
        fact.append(fact[-1] * i)
    d = [sum(a[k] * u ** (k - r) / fact[k - r] for k in range(r, len(a))) for r in range(4)]
    f, f1, f2, f3 = d
    l3 = f3 / f - 3 * f1 * f2 / f ** 2 + 2 * (f1 / f) ** 3
    return Fr(x) ** 3 * l3


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    spec = importlib.util.spec_from_file_location('u', os.path.join(here, 'r91b_ursell.py'))
    U = importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
    for n in (6, 8, 10):
        r = U.analyse(n, 1, [1, 2, 3])
        for x in (1, 2, 3):
            assert r[x]['k3'] == k3_at(n, x), (n, x)
    print("L=1 closed form matches enumeration for n=6,8,10")
    for x in (1, 2, 3, 5):
        row = []
        for n in (50, 100, 200, 400, 800):
            k = k3_at(n, x)
            row.append(f"n={n}: k3*n^2={float(k)*n*n:+.4f}")
        print(f"x={x}: " + "  ".join(row))

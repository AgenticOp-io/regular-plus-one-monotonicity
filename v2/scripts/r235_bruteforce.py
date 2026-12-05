# r235: exact check of kappa_[2](T) under nu_L x nu_L (python -I)
from fractions import Fraction as Fr
import itertools, sys

def pms(vs):
    if not vs:
        yield []
        return
    a = vs[0]
    for i in range(1, len(vs)):
        b = vs[i]
        rest = vs[1:i] + vs[i+1:]
        for m in pms(rest):
            yield [(a, b)] + m

def nu_support(n, L):
    # uniform law on ordered L-tuples of pairwise disjoint PMs; F = union (as frozenset of edges)
    P = [frozenset(frozenset(e) for e in m) for m in pms(list(range(n)))]
    out = []
    def rec(chosen, used, start):
        if len(chosen) == L:
            out.append(frozenset().union(*chosen)); return
        for i, m in enumerate(P):
            if not (m & used):
                rec(chosen + [m], used | m, i)
    rec([], frozenset(), 0)
    return out

def kappa2_brute(n, L):
    sup = nu_support(n, L)
    N = len(sup)
    # factorial cumulant of T = |F1 & F2| under iid nu_L: E[(T)_2] - (E T)^2
    from collections import Counter
    cnt = Counter(sup)
    items = list(cnt.items())
    ET = Fr(0); E2 = Fr(0)
    for A, ca in items:
        for B, cb in items:
            w = Fr(ca * cb, N * N)
            t = len(A & B)
            ET += w * t
            E2 += w * t * (t - 1)
    return E2 - ET * ET

def kappa2_formula(n, L):
    E = Fr(n * L, 2)
    nL = Fr(n * L)
    p_adj = Fr(L * (L - 1), (n - 1) * (n - 2))
    N_dis = E * (E - 1) - nL * (L - 1)
    p_dis = 4 * N_dis / (n * (n - 1) * (n - 2) * (n - 3))
    k1 = Fr(n * L * L, 2 * (n - 1))
    return nL * (L - 1) * p_adj + N_dis * p_dis - k1 * k1

for n, L in [(6, 2), (6, 3), (8, 2)]:  # (8,3) too slow for pairwise brute force
    b = kappa2_brute(n, L)
    f = kappa2_formula(n, L)
    print(n, L, "brute", b, "formula", f, "equal", b == f)
    assert b == f
print("brute == closed exact formula at all tested (n,L)")

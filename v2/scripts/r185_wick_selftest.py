"""r185 self-test of the machinery in r185_wick_independent.py against brute force at finite n.
Run: python -I v2/scripts/r185_wick_selftest.py
Brute force: n0 vertices, u_P = Theta_j+Theta_k scalar Gaussian with covariance Q^{-1}; joint cumulants of
Y_l = sum_P u_P^l computed from exact Gaussian moments (Isserlis on the edge-variable covariance), and
compared with  sum_{connected M} #pairings * (edge-tuple sum at n0) of the pattern formula.
"""
import os, sys, itertools, importlib.util
from fractions import Fraction as Fr
from functools import lru_cache
import sympy as sp
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('w', os.path.join(here, 'r185_wick_independent.py'))
w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)

N0 = 5
edges = list(itertools.combinations(range(N0), 2))
E = len(edges)
Qi = (sp.eye(N0) - sp.ones(N0, N0) / (2 * N0 - 2)) / (N0 - 2)
C = [[sum(Qi[x, y] for x in P for y in P2) for P2 in edges] for P in edges]
C = [[Fr(int(c.p), int(c.q)) for c in row] for row in C]

@lru_cache(maxsize=None)
def gmom(vars_):
    """E prod y_v for a sorted tuple of edge indices (Isserlis)"""
    if not vars_:
        return Fr(1)
    if len(vars_) % 2:
        return Fr(0)
    a, rest = vars_[0], vars_[1:]
    tot = Fr(0)
    for i, b in enumerate(rest):
        tot += C[a][b] * gmom(rest[:i] + rest[i + 1:])
    return tot

def joint_cum(ells):
    """kappa(Y_{l_1},...,Y_{l_r}) by moment-cumulant formula over set partitions of the r variables"""
    r = len(ells)
    def mom(sub):
        tot = Fr(0)
        for tup in itertools.product(range(E), repeat=len(sub)):
            vs = []
            for t, ix in zip(tup, sub):
                vs += [t] * ells[ix]
            tot += gmom(tuple(sorted(vs)))
        return tot
    res = Fr(0)
    for part in w.set_partitions(list(range(r))):
        k = len(part)
        fac = (-1) ** (k - 1)
        for i in range(1, k):
            fac *= i
        term = Fr(fac)
        for B in part:
            term *= mom(B)
        res += term
    return res

def pattern_cum(ells):
    """same quantity via Wick classes x edge-profile sums at n = N0"""
    r = len(ells)
    tot = Fr(0)
    for M, npair in w.wick_classes(tuple(ells)).items():
        pairs_ab = [(x, y) for x in range(r) for y in range(x, r)]
        internal = sum(c for (x, y), c in zip(pairs_ab, M) if x == y)
        cross = {(x, y): c for (x, y), c in zip(pairs_ab, M) if x != y}
        s = sp.Integer(0)
        for prof, cnt in w.edge_profiles(r).items():
            term = cnt * w.GAM[2] ** internal
            k = 0
            for a_ in range(r):
                for b_ in range(a_ + 1, r):
                    term *= w.GAM[prof[k]] ** cross.get((a_, b_), 0)
                    k += 1
            s += term
        s = sp.nsimplify(s.subs(w.n, N0))
        tot += npair * Fr(int(s.p), int(s.q))
    return tot

for ells in [(3, 3), (4, 4), (3, 5), (6,), (4,), (3, 3, 4), (3, 3, 3, 3)]:
    if len(ells) >= 4:
        continue  # brute force 10^4 triples x moments is fine for r<=3; r=4 would need 10^4 * ... skip
    a, b = joint_cum(ells), pattern_cum(ells)
    assert a == b, (ells, a, b)
    print('ok', ells, a)
# r=4 brute force at N0=4 (6 edges) to keep it cheap
N0 = 4
edges = list(itertools.combinations(range(N0), 2)); E = len(edges)
Qi = (sp.eye(N0) - sp.ones(N0, N0) / (2 * N0 - 2)) / (N0 - 2)
C = [[Fr(int(sum(Qi[x, y] for x in P for y in P2).p), int(sum(Qi[x, y] for x in P for y in P2).q)) for P2 in edges] for P in edges]
gmom.cache_clear()
for ells in [(3, 3, 4), (3, 3, 3, 3)]:
    a, b = joint_cum(ells), pattern_cum(ells)
    assert a == b, (ells, a, b)
    print('ok n=4', ells, a)
print('selftest passed')

# ---- multi-colour check (m=2, m=3): brute force with colour-correlated Gaussian, n=4
def multicolour_check(m, a, lam, ells_list):
    law = w.Law(m, a, lam)
    tens = {l: law.tensor(l) for l in range(3, 7)}
    nv = E * m
    cov = [[C[P // m][P2 // m] * law.Sinv[P % m][P2 % m] for P2 in range(nv)] for P in range(nv)]
    @lru_cache(maxsize=None)
    def gm(vs):
        if not vs:
            return Fr(1)
        if len(vs) % 2:
            return Fr(0)
        x, rest = vs[0], vs[1:]
        t = Fr(0)
        for i, y in enumerate(rest):
            if cov[x][y] != 0:
                t += cov[x][y] * gm(rest[:i] + rest[i + 1:])
        return t
    # E[ prod_a Y_{l_a} ], Y_l = sum_P sum_idx kappa_idx prod u_{P,idx}
    def mom(ells):
        tot = Fr(0)
        for Ps in itertools.product(range(E), repeat=len(ells)):
            for idxs in itertools.product(*[itertools.product(range(m), repeat=l) for l in ells]):
                k = Fr(1)
                vs = []
                for P, l, ix in zip(Ps, ells, idxs):
                    k *= law.cum(ix)
                    if k == 0:
                        break
                    vs += [P * m + c for c in ix]
                if k != 0:
                    tot += k * gm(tuple(sorted(vs)))
        return tot
    for ells in ells_list:
        r = len(ells)
        res = Fr(0)
        for part in w.set_partitions(list(range(r))):
            k = len(part); fac = (-1) ** (k - 1)
            for i in range(1, k):
                fac *= i
            term = Fr(fac)
            for B in part:
                term *= mom([ells[i] for i in B])
            res += term
        # machinery at finite n = N0
        tot = Fr(0)
        for M, npair in w.wick_classes(tuple(ells)).items():
            pairs_ab = [(x, y) for x in range(r) for y in range(x, r)]
            internal = sum(c for (x, y), c in zip(pairs_ab, M) if x == y)
            cross = {(x, y): c for (x, y), c in zip(pairs_ab, M) if x != y}
            s = sp.Integer(0)
            for prof, cnt in w.edge_profiles(r).items():
                term = cnt * w.GAM[2] ** internal
                kk = 0
                for a_ in range(r):
                    for b_ in range(a_ + 1, r):
                        term *= w.GAM[prof[kk]] ** cross.get((a_, b_), 0)
                        kk += 1
                s += term
            s = sp.nsimplify(s.subs(w.n, N0))
            tot += npair * w.contraction(law, tuple(ells), M, tens) * Fr(int(s.p), int(s.q))
        assert res == tot, (m, ells, res, tot)
        print('ok multicolour m=%d' % m, ells)

multicolour_check(2, Fr(1, 5), Fr(1, 2), [(3, 3), (4, 4), (5, 3), (6,), (3, 3, 4)])
multicolour_check(3, Fr(1, 5), Fr(1, 2), [(3, 3), (4, 4), (6,)])
print('multicolour selftest passed')

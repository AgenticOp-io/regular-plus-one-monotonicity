"""r185: independent exact re-derivation of the Wick weights behind thm:factor-rate-mid-fail.

Run: python -I v2/scripts/r185_wick_independent.py
Imports nothing from the repo (no r170 script).  Exact rationals only (fractions + sympy).

Setup (re-derived here, see v2/notes/r185_midfail.md):
  pair law pi_m on S=(1_G,1_F1,..,1_F_{m-1}), F_i subset G, F_i indep given G.
  Phi = sum_{j<k} sum_{l>=3} i^l/l! kappa^(l)(u_jk),  u_jk = Theta_j+Theta_k,
  Theta ~ N(0, Sigma^{-1} (x) Q^{-1}),  Q = (n-2) I + J.
  log E e^Phi = sum_r kappa_r(Phi)/r!.
Covariance of u_P, u_P' is gamma(|P cap P'|) Sigma^{-1}; gamma derived from Q^{-1} below.
Joint cumulants of sums of Gaussian polynomials = sum over *connected* Wick pairings;
the sum over edge tuples is done by exact pattern enumeration in n (no 'star/path/fork' lists).
"""
import itertools
import sys
from fractions import Fraction as Fr
from functools import lru_cache
import numpy as np
import sympy as sp

n = sp.Symbol('n')

# ---------------------------------------------------------------- gammas from Q^{-1}
def gammas():
    # Q = (n-2)I + J has inverse (1/(n-2))(I - J/(2n-2)); verify by multiplication for symbolic n
    N = 5  # check identity at several concrete n
    for nn in (4, 5, 8, 11):
        Q = sp.eye(nn) * (nn - 2) + sp.ones(nn, nn)
        Qi = (sp.eye(nn) - sp.ones(nn, nn) / (2 * nn - 2)) / (nn - 2)
        assert Q * Qi == sp.eye(nn)
        # Cov(u_P,u_P') = sum of the 4 entries Qi[x,y], x in P, y in P'
        def cov(P, P2):
            return sum(Qi[x, y] for x in P for y in P2)
        assert cov((0, 1), (0, 1)) == sp.Rational(2, nn - 1)
        assert cov((0, 1), (0, 2)) == sp.Rational(nn - 3, (nn - 1) * (nn - 2))
        assert cov((0, 1), (2, 3)) == sp.Rational(-2, (nn - 1) * (nn - 2))
    return {2: 2 / (n - 1), 1: (n - 3) / ((n - 1) * (n - 2)), 0: -2 / ((n - 1) * (n - 2))}

GAM = gammas()

# ---------------------------------------------------------------- pair law, cumulants
def pair_law(m, a, lam):
    """dict state(tuple of 0/1 of length m) -> probability"""
    a = Fr(a); lam = Fr(lam)
    if m == 1:
        return {(1,): lam, (0,): 1 - lam}
    if m == 2:
        return {(1, 1): a, (1, 0): lam - a, (0, 0): 1 - lam}
    if m == 3:
        return {(1, 1, 1): a * a / lam, (1, 1, 0): a - a * a / lam, (1, 0, 1): a - a * a / lam,
                (1, 0, 0): lam - 2 * a + a * a / lam, (0, 0, 0): 1 - lam}
    raise ValueError

def set_partitions(lst):
    if not lst:
        yield []
        return
    first, rest = lst[0], lst[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]

class Law:
    def __init__(self, m, a, lam):
        self.m = m
        self.pl = pair_law(m, a, lam)
        assert sum(self.pl.values()) == 1
        self._cum = {}
        self._mom = {}
        mu = [sum(p for s, p in self.pl.items() if s[i]) for i in range(m)]
        self.mu = mu
        self.Sigma = sp.Matrix(m, m, lambda i, j: sp.Rational(self.cum((i, j)).numerator, self.cum((i, j)).denominator))
        Si = self.Sigma.inv()
        self.Sinv = np.array([[Fr(int(Si[i, j].p), int(Si[i, j].q)) for j in range(m)] for i in range(m)], dtype=object)

    def mom(self, cols):
        key = tuple(sorted(set(cols)))
        if key not in self._mom:
            self._mom[key] = sum(p for s, p in self.pl.items() if all(s[c] for c in key))
        return self._mom[key]

    def cum(self, idx):
        key = tuple(sorted(idx))
        if key not in self._cum:
            tot = Fr(0)
            for part in set_partitions(list(range(len(key)))):
                k = len(part)
                term = Fr(1)
                for B in part:
                    term *= self.mom([key[i] for i in B])
                fac = (-1) ** (k - 1)
                for i in range(1, k):
                    fac *= i
                tot += fac * term
            self._cum[key] = tot
        return self._cum[key]

    def tensor(self, ell):
        m = self.m
        T = np.empty((m,) * ell, dtype=object)
        for idx in itertools.product(range(m), repeat=ell):
            T[idx] = self.cum(idx)
        return T

# ---------------------------------------------------------------- Wick structure
def pairings(slots):
    if not slots:
        yield []
        return
    a = slots[0]
    for i in range(1, len(slots)):
        b = slots[i]
        rest = slots[1:i] + slots[i + 1:]
        for p in pairings(rest):
            yield [(a, b)] + p

def connected(r, edges_between):
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for (p, q) in edges_between:
            for u, v in ((p, q), (q, p)):
                if u == x and v not in seen:
                    seen.add(v)
                    stack.append(v)
    return len(seen) == r

@lru_cache(maxsize=None)
def wick_classes(ells):
    """ells: tuple of group degrees. Returns dict M -> number of pairings, for connected pairings.
    M = tuple of m_ab for a<=b in lexicographic order (m_aa = internal pairs)."""
    r = len(ells)
    slots = [(g, k) for g, l in enumerate(ells) for k in range(l)]
    cls = {}
    pairs_ab = [(x, y) for x in range(r) for y in range(x, r)]
    for pr in pairings(slots):
        cnt = {}
        for (s, t) in pr:
            key = (min(s[0], t[0]), max(s[0], t[0]))
            cnt[key] = cnt.get(key, 0) + 1
        if not connected(r, [k for k in cnt if k[0] != k[1]]):
            continue
        M = tuple(cnt.get(k, 0) for k in pairs_ab)
        cls[M] = cls.get(M, 0) + 1
    return cls

def contraction(law, ells, M, tensors):
    """sum over colour indices of prod_groups kappa * prod_pairs Sinv, for the multigraph M.
    Pairs are assigned to concrete slot pairs in any fixed way (value depends only on M)."""
    r = len(ells)
    pairs_ab = [(x, y) for x in range(r) for y in range(x, r)]
    letters = iter('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
    free = [[] for _ in range(r)]       # unmatched slot letters per group
    sub_pairs = []
    # build slot letters per group; consume them by M
    slot_letters = [[next(letters) for _ in range(l)] for l in ells]
    pos = [0] * r
    for (x, y), c in zip(pairs_ab, M):
        for _ in range(c):
            lx = slot_letters[x][pos[x]]; pos[x] += 1
            ly = slot_letters[y][pos[y]]; pos[y] += 1
            sub_pairs.append(lx + ly)
    assert all(pos[g] == ells[g] for g in range(r))
    subs = [''.join(sl) for sl in slot_letters] + sub_pairs
    ops = [tensors[l] for l in ells] + [law.Sinv] * len(sub_pairs)
    expr = ','.join(subs) + '->'
    val = np.einsum(expr, *ops, optimize='greedy')
    if isinstance(val, np.ndarray):
        val = val.item()
    return Fr(val)

# ---------------------------------------------------------------- edge-tuple sums (exact in n)
def rgs(k):
    """restricted growth strings of length k"""
    def rec(pref, mx):
        if len(pref) == k:
            yield tuple(pref)
            return
        for v in range(mx + 2):
            yield from rec(pref + [v], max(mx, v))
    yield from rec([], -1)

@lru_cache(maxsize=None)
def edge_profiles(r):
    """dict overlap-profile (tuple over a<b) -> sympy polynomial in n = number of ordered r-tuples of
    edges of K_n with that overlap profile."""
    out = {}
    for lab in rgs(2 * r):
        edges = [(lab[2 * i], lab[2 * i + 1]) for i in range(r)]
        if any(x == y for x, y in edges):
            continue
        v = max(lab) + 1
        prof = tuple(len(set(edges[a]) & set(edges[b])) for a in range(r) for b in range(a + 1, r))
        ff = sp.Integer(1)
        for t in range(v):
            ff *= (n - t)
        out[prof] = out.get(prof, 0) + ff / 2 ** r
    return {k: sp.expand(v) for k, v in out.items()}

@lru_cache(maxsize=None)
def edge_weight_limit(ells, M):
    """lim_{n->oo} n * sum_{edge tuples} prod gamma^{m_ab}  (exact rational)"""
    r = len(ells)
    pairs_ab = [(x, y) for x in range(r) for y in range(x, r)]
    internal = sum(c for (x, y), c in zip(pairs_ab, M) if x == y)
    cross = {(x, y): c for (x, y), c in zip(pairs_ab, M) if x != y}
    tot = 0
    for prof, cnt in edge_profiles(r).items():
        term = cnt * GAM[2] ** internal
        k = 0
        for a_ in range(r):
            for b_ in range(a_ + 1, r):
                term *= GAM[prof[k]] ** cross.get((a_, b_), 0)
                k += 1
        tot += term
    lim = sp.limit(sp.cancel(sp.together(n * tot)), n, sp.oo)
    return Fr(int(sp.Rational(lim).p), int(sp.Rational(lim).q))

# ---------------------------------------------------------------- packages
def fact(k):
    out = 1
    for i in range(2, k + 1):
        out *= i
    return out

def package(law, ells_multiset, tensors):
    """real coefficient of 1/n in the contribution of the Phi_l-multiset to log E e^Phi."""
    ells = tuple(sorted(ells_multiset, reverse=True))
    r = len(ells)
    # number of ordered arrangements of the multiset / r!
    arr = fact(r)
    for l in set(ells):
        arr //= fact(ells.count(l))
    pref = Fr(arr, fact(r))
    ph = 1
    for l in ells:
        ph *= Fr(1, fact(l))
    sign = (-1) ** (sum(ells) // 2)       # i^(sum ells), sum even
    assert sum(ells) % 2 == 0
    tot = Fr(0)
    for M, npair in wick_classes(ells).items():
        tot += npair * contraction(law, ells, M, tensors) * edge_weight_limit(ells, M)
    return pref * ph * sign * tot

def weight_minus_one(law, tensors):
    """limit of c_m = E Phi_4 + (1/2) Var-part of Phi_3  (weight -1 terms, order 1)"""
    tot = Fr(0)
    for ells in [(4,), (3, 3)]:
        r = len(ells)
        arr = 1 if r == 1 else 1
        pref = Fr(1, fact(r)) * (1 if r == 1 else 1)  # (3,3): 1 arrangement, /2!
        ph = Fr(1)
        for l in ells:
            ph *= Fr(1, fact(l))
        sign = (-1) ** (sum(ells) // 2)
        s = Fr(0)
        for M, npair in wick_classes(ells).items():
            # weight -1: sum over edge tuples is O(n^0): use limit of tot (n^0) = limit n*tot/n; so compute n^0 coeff
            s += npair * contraction(law, ells, M, tensors) * edge_const_limit(ells, M)
        tot += pref * ph * sign * s
    return tot

@lru_cache(maxsize=None)
def edge_const_limit(ells, M):
    r = len(ells)
    pairs_ab = [(x, y) for x in range(r) for y in range(x, r)]
    internal = sum(c for (x, y), c in zip(pairs_ab, M) if x == y)
    cross = {(x, y): c for (x, y), c in zip(pairs_ab, M) if x != y}
    tot = 0
    for prof, cnt in edge_profiles(r).items():
        term = cnt * GAM[2] ** internal
        k = 0
        for a_ in range(r):
            for b_ in range(a_ + 1, r):
                term *= GAM[prof[k]] ** cross.get((a_, b_), 0)
                k += 1
        tot += term
    lim = sp.limit(sp.cancel(sp.together(tot)), n, sp.oo)
    return Fr(int(sp.Rational(lim).p), int(sp.Rational(lim).q))

PACKAGES = {'p6': (6,), 'p35': (5, 3), 'p44': (4, 4), 'p334': (4, 3, 3), 'p3333': (3, 3, 3, 3)}

def values(a, lam):
    res = {}
    for m in (1, 2, 3):
        law = Law(m, a, lam)
        tens = {l: law.tensor(l) for l in range(3, 7)}
        res[m] = {k: package(law, v, tens) for k, v in PACKAGES.items()}
        res[m]['c'] = weight_minus_one(law, tens)
    return res

def second_diff(res, key):
    return res[3][key] + res[1][key] - 2 * res[2][key]

def paper_p64(a, lam):
    """closed form of lem:phi6-varw-delta as printed in main.tex"""
    return (1 - lam) * (4 * lam**2 + a * lam * (1 - 13 * lam) + a**2 * (13 * lam - 1)) / (8 * a * lam**2 * (lam - a))

def paper_others_lambda_half(a):
    """closed forms printed at lambda=1/2 in lem:c35-delta, lem:k3xxw-delta, lem:k4-delta (with their d_1:=0)"""
    return {'p35': (-104 * a * a + 52 * a - 5) / (3 * a * (2 * a - 1)),
            'p334': (4258 * a * a - 2129 * a + 262) / (216 * a * (2 * a - 1)),
            'p3333': (-1022 * a * a + 511 * a - 72) / (192 * (2 * a - 1) * a)}

if __name__ == '__main__':
    # (0) machinery vs McKay-Wormald: c_1 = -1/6 - 1/(12 lam (1-lam)); pair-law determinants of the lemma
    for lam in (Fr(1, 2), Fr(1, 3)):
        law = Law(1, Fr(1, 10), lam)
        tens = {l: law.tensor(l) for l in range(3, 7)}
        assert weight_minus_one(law, tens) == -Fr(1, 6) - 1 / (12 * lam * (1 - lam)), lam
    a_, l_ = sp.Rational(1, 7), sp.Rational(2, 5)
    assert Law(2, Fr(1, 7), Fr(2, 5)).Sigma.det() == a_ * (1 - l_) * (l_ - a_)
    assert Law(3, Fr(1, 7), Fr(2, 5)).Sigma.det() == a_**2 * (1 - l_) * (l_ - a_)**2 / l_
    print('c_1 matches McKay-Wormald; pair-law determinants match lem:two-factor-identities')
    mism = []
    for lam in (Fr(1, 2), Fr(1, 3), Fr(2, 3)):
        for a in (Fr(1, 10), Fr(1, 20), Fr(1, 30)):
            res = values(a, lam)
            assert second_diff(res, 'c') == 0, (a, lam)                   # lem:cumulant-constant
            sd = {k: second_diff(res, k) for k in PACKAGES}
            tot = sum(sd.values())
            assert tot == 0, (a, lam, tot)                                 # the weight -2 second difference vanishes
            for m in (1, 2, 3):                                            # in fact each d_m = -m/4
                assert sum(res[m][k] for k in PACKAGES) == -Fr(m, 4), (m, a, lam)
            assert sd['p6'] + sd['p44'] == paper_p64(a, lam), (a, lam)    # lem:phi6-varw-delta is right
            if lam == Fr(1, 2):
                pp = paper_others_lambda_half(a)
                for k in ('p35', 'p334', 'p3333'):
                    assert sd[k] != pp[k]                                  # the other three are not
                    mism.append((k, a, str(sd[k]), str(pp[k])))
            print(a, lam, 'sum of second differences = 0;', {k: str(v) for k, v in sd.items()})
            sys.stdout.flush()
    # exact a-dependence at lambda=1/2: 8 a (1/2-a) d is a polynomial of degree 2 (6 points fit, 2 check)
    A = sp.Symbol('a')
    pts = [Fr(1, k) for k in (5, 7, 9, 11, 13, 17, 19, 23)]
    dd = {}
    for a in pts:
        r = values(a, Fr(1, 2))
        dd[a] = {k: second_diff(r, k) for k in PACKAGES}
        dd[a]['p64'] = dd[a]['p6'] + dd[a]['p44']
    want = {'p64': 11 * A**2 - 11 * A / 2 + 2, 'p35': sp.Rational(448, 3) * A**2 - sp.Rational(224, 3) * A + sp.Rational(22, 3),
            'p334': -sp.Rational(802, 3) * A**2 + sp.Rational(401, 3) * A - sp.Rational(52, 3), 'p3333': 107 * A**2 - sp.Rational(107, 2) * A + 8}
    for k, poly in want.items():
        for a in pts:
            x = sp.Rational(a.numerator, a.denominator)
            v = sp.Rational(dd[a][k].numerator, dd[a][k].denominator)
            assert 8 * x * (sp.Rational(1, 2) - x) * v == poly.subs(A, x), (k, a)
    assert sum(want.values()) == 0
    print('lambda=1/2: 8a(1/2-a)*d = 11a^2-11a/2+2, (448a^2-224a+22)/3, (-802a^2+401a-52)/3, 107a^2-107a/2+8; sum = 0 identically')
    print('residues a*d as a->0 at lambda=1/2: 1/2, 11/6, -13/3, 2 (paper: 1/2, 5/3, -131/108, 3/8); total 0 (paper: 287/216)')
    print('all asserts passed')

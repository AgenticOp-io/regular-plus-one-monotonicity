"""r195: the weight -2 second difference Delta_2(a,lam) vanishes IDENTICALLY (rational functions in a, lam).

Run: python -I v2/scripts/r195_midfail_symbolic.py
Reuses the r185 Wick machinery (complete pair set: equal, shared vertex, disjoint) by loading it from its path,
but does all colour contractions in the exact field Q(a,lam) instead of at rational grid points.
Only exact symbolic identities are asserted (no numerics).
"""
import importlib.util, itertools, os, sys
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('r185', os.path.join(here, 'r185_wick_independent.py'))
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)

a, lam = sp.symbols('a lam')

class E:
    # numpy treats FracElement as a sequence and mis-einsums it; wrap it as an opaque scalar
    __slots__ = ('v',)
    def __init__(self, v): self.v = v
    def __add__(s, o): return E(s.v + (o.v if isinstance(o, E) else o))
    __radd__ = __add__
    def __mul__(s, o): return E(s.v * (o.v if isinstance(o, E) else o))
    __rmul__ = __mul__

K = sp.QQ.frac_field(a, lam)
k = K.from_sympy

def pair_law(m):
    if m == 1: return {(1,): lam, (0,): 1 - lam}
    if m == 2: return {(1, 1): a, (1, 0): lam - a, (0, 0): 1 - lam}
    return {(1, 1, 1): a*a/lam, (1, 1, 0): a - a*a/lam, (1, 0, 1): a - a*a/lam,
            (1, 0, 0): lam - 2*a + a*a/lam, (0, 0, 0): 1 - lam}

class SLaw:
    def __init__(self, m):
        self.m = m
        self.pl = {s: k(sp.together(p)) for s, p in pair_law(m).items()}
        assert sum(self.pl.values(), K.zero) == K.one
        self._cum = {}
        Sig = sp.Matrix(m, m, lambda i, j: self.cum((i, j)).as_expr())
        Si = Sig.inv().applyfunc(sp.cancel)
        assert (Sig * Si).applyfunc(sp.cancel) == sp.eye(m)
        self.Sinv = np.array([[k(Si[i, j]) for j in range(m)] for i in range(m)], dtype=object)
    def mom(self, cols):
        key = set(cols)
        return sum((p for s, p in self.pl.items() if all(s[c] for c in key)), K.zero)
    def cum(self, idx):
        key = tuple(sorted(idx))
        if key not in self._cum:
            tot = K.zero
            for part in R.set_partitions(list(range(len(key)))):
                t = K.one
                for B in part: t = t * self.mom([key[i] for i in B])
                fac = (-1) ** (len(part) - 1)
                for i in range(1, len(part)): fac *= i
                tot = tot + K.convert(fac) * t
            self._cum[key] = tot
        return self._cum[key]
    def tensor(self, ell):
        T = np.empty((self.m,) * ell, dtype=object)
        for idx in itertools.product(range(self.m), repeat=ell): T[idx] = self.cum(idx)
        return T

def contraction(law, ells, M, tens):
    r = len(ells)
    pairs_ab = [(x, y) for x in range(r) for y in range(x, r)]
    letters = iter('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
    sl = [[next(letters) for _ in range(l)] for l in ells]
    pos = [0] * r; sp_ = []
    for (x, y), c in zip(pairs_ab, M):
        for _ in range(c):
            lx = sl[x][pos[x]]; pos[x] += 1
            ly = sl[y][pos[y]]; pos[y] += 1
            sp_.append(lx + ly)
    subs = [''.join(s) for s in sl] + sp_
    ops = [tens[l] for l in ells] + [law.Sinv] * len(sp_)
    wrap = np.vectorize(E, otypes=[object])
    ops = [wrap(o) for o in ops]
    val = np.einsum(','.join(subs) + '->', *ops, optimize='greedy')
    val = val.item() if isinstance(val, np.ndarray) else val
    return val.v

def package(law, ms, tens):
    ells = tuple(sorted(ms, reverse=True)); r = len(ells)
    arr = R.fact(r)
    for l in set(ells): arr //= R.fact(ells.count(l))
    pref = Fr(arr, R.fact(r))
    for l in ells: pref *= Fr(1, R.fact(l))
    pref *= (-1) ** (sum(ells) // 2)
    tot = K.zero
    for M, npair in R.wick_classes(ells).items():
        w = R.edge_weight_limit(ells, M)
        tot = tot + K.convert(sp.Rational(npair) * sp.Rational(w.numerator, w.denominator)) * contraction(law, ells, M, tens)
    return K.convert(sp.Rational(pref.numerator, pref.denominator)) * tot

PK = {'p6': (6,), 'p35': (5, 3), 'p44': (4, 4), 'p334': (4, 3, 3), 'p3333': (3, 3, 3, 3)}
d = {}
for m in (1, 2, 3):
    law = SLaw(m); tens = {l: law.tensor(l) for l in range(3, 7)}
    d[m] = {key: package(law, v, tens).as_expr() for key, v in PK.items()}
    print('m =', m, 'done'); sys.stdout.flush()
sd = {key: sp.factor(sp.cancel(d[3][key] + d[1][key] - 2 * d[2][key])) for key in PK}
for key, v in sd.items(): print(key, v)
tot = sp.cancel(sum(sd.values()))
assert tot == 0
for m in (1, 2, 3):                               # in fact d_m = -m/4 identically
    assert sp.cancel(sum(d[m].values()) + sp.Rational(m, 4)) == 0, m
# residues (a -> 0) of a*sd, times lam/(1-lam): printed in the note, asserted here
res = {key: sp.simplify(sp.limit(a * v, a, 0) * lam / (1 - lam)) for key, v in sd.items()}
print('residues', res)
assert [res['p6'] + res['p44'], res['p35'], res['p334'], res['p3333']] == [sp.Rational(1, 2), sp.Rational(11, 6), -sp.Rational(13, 3), 2]
assert sum(res.values()) == 0
assert sp.cancel(sd['p6'] + sd['p44'] - ((1-lam)*(4*lam**2 + a*lam*(1-13*lam) + a**2*(13*lam-1))/(8*a*lam**2*(lam-a)))) == 0
print('all asserts passed: Delta_2(a,lam) = 0 identically; d_m = -m/4 identically')

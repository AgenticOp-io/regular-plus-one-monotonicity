"""r199 independent check of d_m=-m/4 (weight -2, n^-1 coeff) and the weight -1 limit = c_m.
Written from main.tex definitions only. Run: python -I v2/scripts/r199_independent.py
Model: Theta Gaussian cov Sigma_m^{-1} (x) Q_n^{-1}; u_P=Theta_j+Theta_k;
Phi_l = sum_P (i^l/l!) kappa^(l)(u_P); h = sum_r 1/r! kappa_r(Phi'), real part.
Joint cumulant of sums = sum over edge tuples, over Wick pairings connecting all groups.
"""
import itertools, sys, random
from fractions import Fraction as Fr
from math import factorial
import numpy as np
import sympy as sp

n = sp.Symbol('n')

# ---------- laws, cumulants ----------
def states(m, a, lam):
    if m == 3:
        return [((1, 1, 1), a*a/lam), ((1, 0, 1), a-a*a/lam), ((0, 1, 1), a-a*a/lam),
                ((0, 0, 1), lam-2*a+a*a/lam), ((0, 0, 0), 1-lam)]
    if m == 2:
        return [((1, 1), a), ((0, 1), lam-a), ((0, 0), 1-lam)]
    return [((1,), lam), ((0,), 1-lam)]

def set_partitions(lst):
    if not lst:
        yield []
        return
    f, rest = lst[0], lst[1:]
    for p in set_partitions(rest):
        yield [[f]]+p
        for i in range(len(p)):
            yield p[:i]+[[f]+p[i]]+p[i+1:]

def kappa_tensor(m, st, l, cache):
    def mom(A):
        A = set(A)
        return sum(p for s, p in st if all(s[i] for i in A))
    parts = list(set_partitions(list(range(l))))
    T = np.empty((m,)*l, dtype=object)
    memo = {}
    for idx in itertools.product(range(m), repeat=l):
        key = tuple(sorted(idx))
        if key not in memo:
            tot = Fr(0)
            for p in parts:
                t = Fr((-1)**(len(p)-1)*factorial(len(p)-1))
                for B in p:
                    t *= mom([idx[i] for i in B])
                tot += t
            memo[key] = tot
        T[idx] = memo[key]
    return T

# ---------- Wick pairings and contraction ----------
def matchings(slots):
    if not slots:
        yield []
        return
    f = slots[0]
    for i in range(1, len(slots)):
        for rest in matchings(slots[1:i]+slots[i+1:]):
            yield [(f, slots[i])]+rest

def classes(ls):
    """connected pairings grouped by multigraph M: dict M -> multiplicity"""
    slots = [(g, j) for g, l in enumerate(ls) for j in range(l)]
    out = {}
    r = len(ls)
    for mt in matchings(slots):
        # connectivity over groups
        par = list(range(r))
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        for (g1, _), (g2, _) in mt:
            par[find(g1)] = find(g2)
        if len({find(g) for g in range(r)}) > 1:
            continue
        M = {}
        for (g1, _), (g2, _) in mt:
            k = (min(g1, g2), max(g1, g2)); M[k] = M.get(k, 0)+1
        key = tuple(sorted(M.items()))
        out[key] = out.get(key, 0)+1
    return out

LET = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
def contract(ls, M, kap, Pm):
    """full colour contraction: pairs (g,h) of count c get c copies of P"""
    # assign letters to slots; pairings with the same M give the same value, so build one representative
    slots = [(g, j) for g, l in enumerate(ls) for j in range(l)]
    free = {g: list(range(l)) for g, l in enumerate(ls)}
    pairs = []
    # representative pairing: self loops first
    for (g, h), c in M:
        for _ in range(c):
            if g == h:
                x, y = free[g].pop(0), free[g].pop(0)
                pairs.append(((g, x), (g, y)))
            else:
                pairs.append(((g, free[g].pop(0)), (h, free[h].pop(0))))
    assert all(not v for v in free.values())
    # P is symmetric; letter per slot, pair slots joined through P: use two letters per pair
    letter = {}
    k = 0
    ops, subs = [], []
    for (s1, s2) in pairs:
        letter[s1] = LET[k]; letter[s2] = LET[k+1]; ops.append(Pm); subs.append(LET[k]+LET[k+1]); k += 2
    for g, l in enumerate(ls):
        ops.append(kap[l]); subs.append(''.join(letter[(g, j)] for j in range(l)))
    return np.einsum(','.join(subs)+'->', *ops, optimize='greedy')

# ---------- edge-tuple (position) sums, exact in n ----------
gam = {2: sp.Rational(2)/(n-1), 1: (n-3)/((n-1)*(n-2)), 0: -2/((n-1)*(n-2))}

def pattern_counts(r):
    """tally of (k blocks, relation tuple) over ordered-slot assignments with distinct slots inside an edge"""
    nslot = 2*r
    tally = {}
    for p in set_partitions(list(range(nslot))):
        blk = {}
        for bi, B in enumerate(p):
            for s in B:
                blk[s] = bi
        if any(blk[2*g] == blk[2*g+1] for g in range(r)):
            continue
        sets = [{blk[2*g], blk[2*g+1]} for g in range(r)]
        rel = tuple(len(sets[g] & sets[h]) for g in range(r) for h in range(g+1, r))
        key = (len(p), rel)
        tally[key] = tally.get(key, 0)+1
    return tally

def falling(k):
    e = sp.Integer(1)
    for i in range(k):
        e *= (n-i)
    return e

_pc = {}
def W(r, M):
    if r not in _pc:
        _pc[r] = pattern_counts(r)
    tot = sp.Integer(0)
    pairs = [(g, h) for g in range(r) for h in range(g+1, r)]
    Md = dict(M)
    for (k, rel), cnt in _pc[r].items():
        t = sp.Integer(cnt)*falling(k)/2**r
        for g in range(r):
            t *= gam[2]**Md.get((g, g), 0)
        for (g, h), rl in zip(pairs, rel):
            t *= gam[rl]**Md.get((g, h), 0)
        tot += t
    return sp.cancel(sp.together(tot))

def package(ls, kap, Pm, cls_cache={}):
    key = tuple(ls)
    if key not in cls_cache:
        cls_cache[key] = classes(ls)
    tot = sp.Integer(0)
    for M, mult in cls_cache[key].items():
        c = contract(ls, M, kap, Pm)
        c = c.item() if isinstance(c, np.ndarray) else c
        if c == 0:
            continue
        tot += sp.Rational(c.numerator, c.denominator)*mult*W(len(ls), M)
    return tot

def orderings(ls):
    from collections import Counter
    c = Counter(ls); r = len(ls)
    o = factorial(r)
    for v in c.values():
        o //= factorial(v)
    return o

def real_package_value(ls, kap, Pm):
    """(#orderings/r!) prod i^l/l! * package; returns real part (0 if sum l odd)"""
    if sum(ls) % 2:
        return sp.Integer(0)
    r = len(ls)
    ph = [1, 1j]
    sign = (-1)**(sum(ls)//2)  # i^{sum l}
    coef = sp.Rational(orderings(ls), factorial(r))*sign
    for l in ls:
        coef /= factorial(l)
    return coef*package(ls, kap, Pm)

WEIGHT1 = [[4], [3, 3]]
WEIGHT2 = [[6], [4, 4], [3, 5], [3, 3, 4], [3, 3, 3, 3]]

def setup(m, a, lam):
    st = states(m, a, lam)
    kap = {l: kappa_tensor(m, st, l, None) for l in (2, 3, 4, 5, 6)}
    S = sp.Matrix(m, m, lambda i, j: sp.Rational(kap[2][i, j].numerator, kap[2][i, j].denominator))
    Pi = S.inv()
    Pm = np.empty((m, m), dtype=object)
    for i in range(m):
        for j in range(m):
            Pm[i, j] = Fr(int(Pi[i, j].p), int(Pi[i, j].q))
    return kap, Pm

def cm_formula(m, kap, Pm):
    """c_m = K4/4 - T3/12 - T1/4 as in Lemma cumulant-constant (own einsum)"""
    K4 = np.einsum('abcd,ab,cd->', kap[4], Pm, Pm)
    T3 = np.einsum('abc,def,ad,be,cf->', kap[3], kap[3], Pm, Pm, Pm)
    w = np.einsum('abc,ab->c', kap[3], Pm)
    T1 = np.einsum('c,cf,f->', w, Pm, w)
    return K4/4 - T3/12 - T1/4

def run_point(m, a, lam):
    kap, Pm = setup(m, a, lam)
    w1 = sum(real_package_value(ls, kap, Pm) for ls in WEIGHT1)
    w1 = sp.cancel(sp.together(w1))
    lim1 = sp.limit(w1, n, sp.oo)
    cm = cm_formula(m, kap, Pm)
    cm = cm.item() if isinstance(cm, np.ndarray) else cm
    assert lim1 == sp.Rational(cm.numerator, cm.denominator), (m, a, lam, lim1, cm)
    w2 = sum(real_package_value(ls, kap, Pm) for ls in WEIGHT2)
    x = sp.Symbol('x')
    ser = sp.series(sp.cancel(sp.together(w2.subs(n, 1/x))), x, 0, 2).removeO()
    assert ser.coeff(x, 0) == 0, ser                  # weight -2 has no n^0 part
    d = ser.coeff(x, 1)
    return lim1, d, w1


def brute(nn, m, a, lam, ls_list=([4], [3, 3], [4, 4], [3, 5], [3, 3, 4]), tol=0):
    """explicit edge tuples at small nn, gamma from the explicit matrix Q_n^{-1}; compare with rational-in-n formula"""
    kap, Pm = setup(m, a, lam)
    Q = sp.Matrix(nn, nn, lambda i, j: (nn-2)*(i == j)+1).inv()
    edges = list(itertools.combinations(range(nn), 2))
    def gm(e, f):
        return Q[e[0], f[0]]+Q[e[0], f[1]]+Q[e[1], f[0]]+Q[e[1], f[1]]
    for ls in ls_list:
        cl = classes(ls)
        tot = sp.Integer(0)
        for M, mult in cl.items():
            c = contract(ls, M, kap, Pm); c = c.item() if isinstance(c, np.ndarray) else c
            Wb = sp.Integer(0)
            for tup in itertools.product(edges, repeat=len(ls)):
                t = sp.Integer(1)
                for (g, h), cnt in M:
                    t *= gm(tup[g], tup[h])**cnt
                Wb += t
            tot += sp.Rational(c.numerator, c.denominator)*mult*Wb
        assert sp.simplify(tot-package(ls, kap, Pm).subs(n, nn)) == 0, (ls, nn)
        print('brute ok', ls, 'n=', nn, 'm=', m, flush=True)

if __name__ == '__main__':
    brute(4, 2, Fr(1, 5), Fr(1, 2)); brute(5, 3, Fr(1, 7), Fr(3, 5), ([4], [3, 3], [4, 4], [3, 5]))
    rng = random.Random(199)
    pts = [(Fr(1, 5), Fr(1, 2)), (Fr(1, 7), Fr(3, 5))]
    while len(pts) < (int(sys.argv[1]) if len(sys.argv) > 1 else 4):
        lam = Fr(rng.randint(3, 17), 20); a = lam*Fr(rng.randint(1, 19), 20)
        pts.append((a, lam))
    ok = True
    for (a, lam) in pts:
        ds = {}
        for m in (1, 2, 3):
            lim1, d, _ = run_point(m, a, lam)
            ds[m] = (lim1, d)
            print(f'a={a} lam={lam} m={m}: weight-1 limit={lim1}  d_m={d}', flush=True)
            assert d == sp.Rational(-m, 4), (m, d)
        c = [ds[m][0] for m in (1, 2, 3)]
        assert c[2]+c[0]-2*c[1] == 0
        assert ds[3][1]+ds[1][1]-2*ds[2][1] == 0
    print('ALL ASSERTS PASSED')

# r204: numerical check of the r=1..4 cumulant terms of lem:matching-cumulant (T=0). Run: python -I.
# Sigma = W^-1 exact (Fractions, own Gauss-Jordan); Wick diagrams enumerated by link multiplicity m_ij;
# contractions in float64 (N^r too big for exact at n=40).  Engine validated against brute-force Isserlis at n=4.
import itertools, math, sys, random
from fractions import Fraction as Fr
import numpy as np
from math import factorial

def inv_exact(A):
    n = len(A); M = [r[:] + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for i in range(n):
        p = next(k for k in range(i, n) if M[k][i] != 0); M[i], M[p] = M[p], M[i]
        d = M[i][i]; M[i] = [x / d for x in M[i]]
        for k in range(n):
            if k != i and M[k][i] != 0:
                f = M[k][i]; M[k] = [a - f * b for a, b in zip(M[k], M[i])]
    return [r[n:] for r in M]

def bern(lam):  # Bernoulli cumulants k1..k6 (exact for Fraction lam)
    L = lam * (1 - lam)
    return {1: lam, 2: L, 3: L * (1 - 2 * lam), 4: L * (1 - 6 * L), 5: L * (1 - 2 * lam) * (1 - 12 * L),
            6: L * (1 - 30 * L + 120 * L * L)}

def coef(lam, l):  # c_l = i^l k_l / l!  as (sign, magnitude): i^l is real only in total; keep exponent mod 4
    return bern(lam)[l] / factorial(l)

def host(n, X, lam):
    Xs = {tuple(sorted(e)) for e in X}
    E = [e for e in itertools.combinations(range(n), 2) if e not in Xs]
    L = lam * (1 - lam)
    W = [[Fr(0)] * n for _ in range(n)]
    for j, k in E:
        for a in (j, k):
            for b in (j, k): W[a][b] += L
    S = inv_exact(W)
    return E, S

def gram(E, S):
    Sf = np.array([[float(x) for x in r] for r in S]); N = len(E)
    J = np.array([e[0] for e in E]); K = np.array([e[1] for e in E])
    return Sf[np.ix_(J, J)] + Sf[np.ix_(J, K)] + Sf[np.ix_(K, J)] + Sf[np.ix_(K, K)]

LS = (3, 4, 5, 6)
def mats(r):  # all symmetric nonneg-int m with l_i = 2 m_ii + sum_j m_ij in LS, connected
    pairs = list(itertools.combinations(range(r), 2)); out = []
    for off in itertools.product(range(7), repeat=len(pairs)):
        d = [sum(o for (i, j), o in zip(pairs, off) if t in (i, j)) for t in range(r)]
        if any(x > 6 for x in d): continue
        # connectivity
        seen = {0}; st = [0]
        while st:
            u = st.pop()
            for (i, j), o in zip(pairs, off):
                if o and u in (i, j):
                    v = j if u == i else i
                    if v not in seen: seen.add(v); st.append(v)
        if len(seen) < r: continue
        for loops in itertools.product(range(4), repeat=r):
            ls = [d[t] + 2 * loops[t] for t in range(r)]
            if all(l in LS for l in ls): out.append((dict(zip(pairs, off)), loops, ls))
    return out

def classes(r):
    acc = {}
    for off, loops, ls in mats(r):
        w = Fr(1)
        for l in ls: w *= factorial(l)
        for o in off.values(): w /= factorial(o)
        for m in loops: w /= (2 ** m) * factorial(m)
        # canonical under relabelling: recompute key by explicit relabel
        best = None
        for p in itertools.permutations(range(r)):
            k = (tuple(sorted(((min(p[i], p[j]), max(p[i], p[j])), o) for (i, j), o in off.items())),
                 tuple(loops[q] for q in sorted(range(r), key=lambda t: p[t])))
            if best is None or k < best: best = k
        acc.setdefault(best, [Fr(0), off, loops, ls])[0] += w
    return acc

def contract(r, off, loops, ls, G, s, lam, cc):
    # sum over edges tuples of prod_i c_{l_i} s_e^{m_ii} * prod G^{m_ij}; sign i^{sum l} handled by caller
    letters = 'abcd'[:r]; ops = []; subs = []
    for i in range(r):
        ops.append(s ** loops[i]); subs.append(letters[i])
    for (i, j), o in off.items():
        if o: ops.append(G ** o); subs.append(letters[i] + letters[j])
    return np.einsum(','.join(subs) + '->', *ops, optimize='greedy')

CL = {}
def Kterms(E, S, lam, rmax, CLASS):
    G = gram(E, S); s = np.diag(G).copy(); b = {l: float(coef(lam, l)) for l in LS}
    out = {}
    for r in range(1, rmax + 1):
        tot = 0.0
        for key, (w, off, loops, ls) in CLASS[r].items():
            sg = (-1) ** (sum(ls) // 2)  # i^{sum l}, sum l even
            cp = 1.0
            for l in ls: cp *= b[l]
            tot += sg * float(w) * cp * contract(r, off, loops, ls, G, s, lam, None)
        out[r] = tot / factorial(r)
    return out

def matching(rng, n, avoid=()):
    while True:
        p = list(range(n)); rng.shuffle(p)
        F = [tuple(sorted((p[2 * i], p[2 * i + 1]))) for i in range(n // 2)]
        if not set(F) & set(avoid): return F

# ---- engine validation against brute-force Isserlis (n=4, host K4 minus one edge) ----
def validate():
    import sympy as sp
    n = 4; lam = Fr(1, 3); E, S = host(n, [(0, 1)], lam)
    y = sp.symbols('y0:4'); I = sp.I
    R = sum(sp.Rational(coef(lam, l).numerator, coef(lam, l).denominator) * I ** l * (y[j] + y[k]) ** l
            for (j, k) in E for l in LS)
    Sm = sp.Matrix(n, n, lambda a, b: sp.Rational(S[a][b].numerator, S[a][b].denominator))
    memo = {}
    def mom(al):
        if sum(al) == 0: return sp.Integer(1)
        if sum(al) % 2: return sp.Integer(0)
        if al in memo: return memo[al]
        i = next(t for t in range(n) if al[t]); a = list(al); a[i] -= 1; tot = 0
        for t in range(n):
            if a[t]:
                c = a[t]; b = a[:]; b[t] -= 1
                tot += (Sm[i, t] * c if t != i else Sm[i, i] * (al[i] - 1)) * mom(tuple(b)) if True else 0
        memo[al] = sp.nsimplify(tot); return memo[al]
    def Ex(P):
        P = sp.Poly(sp.expand(P), *y); return sum(c * mom(m) for m, c in P.terms())
    m1 = Ex(R); R1 = sp.expand(R - m1); m2 = Ex(R1 ** 2); m3 = Ex(R1 ** 3); m4 = Ex(R1 ** 4)
    brute = {1: m1, 2: m2 / 2, 3: m3 / 6, 4: (m4 - 3 * m2 ** 2) / 24}
    CLASS = {r: classes(r) for r in (1, 2, 3, 4)}
    got = Kterms(E, S, lam, 4, CLASS)
    for r in (1, 2, 3, 4):
        assert abs(complex(brute[r]) - got[r]) < 1e-9 * max(1, abs(got[r])), (r, brute[r], got[r])
    print('engine matches brute-force Isserlis at n=4 (r=2,3,4):', {r: round(got[r], 8) for r in (2, 3, 4)})

if __name__ == '__main__':
    validate()
    CLASS = {r: classes(r) for r in (1, 2, 3, 4)}
    print('diagram classes r=1..4:', {r: len(CLASS[r]) for r in CLASS})
    rng = random.Random(7); res = {}
    # r<=3 up to n=40; r=4 up to n=16 (N^4 contraction cost)
    for n in (8, 12, 16, 24, 32, 40):
        D = n // 2  # lambda_U > 0 needs D > 2
        lam = Fr(D, n - 1); rm = 4 if n <= 16 else 3
        worst = {r: 0.0 for r in range(1, rm + 1)}
        for rep in range(2):
            F1 = matching(rng, n); F2 = matching(rng, n, F1)  # T=0
            vals = {}
            for name, X in (('0', []), ('1', F1), ('2', F2), ('U', F1 + F2)):
                m = len(X); lamX = Fr(n * D - 2 * m, n * (n - 1) - 2 * m)
                E, S = host(n, X, lamX); vals[name] = Kterms(E, S, lamX, rm, CLASS)
            for r in worst:
                d2 = vals['U'][r] - vals['1'][r] - vals['2'][r] + vals['0'][r]
                worst[r] = max(worst[r], abs(d2) * n * n)
        res[n] = worst; print(n, {r: round(v, 3) for r, v in worst.items()}, flush=True)
    # n^2|Delta^2 K_r| must stay bounded: no growth beyond 2x the n=12 value (+ slack), r=1..3 to n=40
    for r in (1, 2, 3):
        assert res[40][r] <= 2 * max(res[12][r], res[16][r]) + 1e-6, (r, res)
    assert res[16][4] <= 3 * res[8][4] + 1e-6, res
    print('ok')

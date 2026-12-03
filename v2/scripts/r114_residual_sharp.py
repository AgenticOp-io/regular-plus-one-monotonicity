"""r114: Conjecture residual-factor-sharp, m > 1 -- checks for v2/notes/r114_residual_sharp.md.

Run: python -I v2/scripts/r114_residual_sharp.py   (ends "DONE r114")

1. Exact enumeration of the transfer identity used to replace McKay85 in the R and R' steps:
     P(R simple, avoids X | X) = P(S) * P(X in G(n,D)) * prod_{k<|X|}(Dn-1-2k) / prod_v (D)_{h_v}.
2. Exact (Fraction) check of the global bound on the R exponent:
     -lam(g)-lam(g)^2-mu(g,X)+(D^2-1)/4 = F(abar) + r,  |r| <= C(c) L^2,
     F(abar) = -(gam-1)/2 - ((gam-1)/2)^2 - (2L-abar) gam/2 + (D^2-1)/4,  F' = -(2L-abar)/2.
3. Exact bound on the K-slope l = dPhi0/dK of Theorem growing-degree-factor: |n l| <= 4D/L^2.
4. Float check of the window inequality G(x) >= G''(0) x^2/4 on |x| <= p/4, p <= 1/2 - c.
5. Exact range arithmetic (sup exponents) old vs new.
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import log, log1p, prod
import random


# ---------------------------------------------------------------- 1. exact enumeration
def pairings(pts):
    if not pts:
        yield []
        return
    a = pts[0]
    for i in range(1, len(pts)):
        rest = pts[1:i] + pts[i + 1:]
        for p in pairings(rest):
            yield [(a, pts[i])] + p


def regular_graphs(n, D):
    """All simple D-regular graphs on [n], as frozensets of edges (backtracking by vertex)."""
    out = []
    deg = [0] * n

    def rec(v, edges):
        if v == n:
            out.append(frozenset(edges))
            return
        need = D - deg[v]
        cands = [w for w in range(v + 1, n) if deg[w] < D]
        if need < 0 or need > len(cands):
            return
        for S in combinations(cands, need):
            for w in S:
                deg[w] += 1
            deg[v] = D
            rec(v + 1, edges + [(v, w) for w in S])
            for w in S:
                deg[w] -= 1
            deg[v] -= need

    rec(0, [])
    return out


def dfact(N):  # (N-1)!! for even N
    return prod(range(N - 1, 0, -2)) if N > 0 else 1


def falling(x, k):
    return prod(range(x - k + 1, x + 1)) if k > 0 else 1


def check_transfer(n, D, X):
    X = [tuple(sorted(e)) for e in X]
    Xs = set(X)
    h = [0] * n
    for u, v in X:
        h[u] += 1
        h[v] += 1
    g = [D - x for x in h]
    # P_R by direct enumeration of pairings on the residual cells
    pts = [(v, j) for v in range(n) for j in range(g[v])]
    good = tot = 0
    for P in pairings(pts):
        tot += 1
        es = [tuple(sorted((a[0], b[0]))) for a, b in P]
        if all(u != v for u, v in es) and len(set(es)) == len(es) and not (set(es) & Xs):
            good += 1
    PR = Fr(good, tot)
    assert tot == dfact(len(pts))
    # P(S) and P(X in G(n,D)) from the simple D-regular graphs
    G = regular_graphs(n, D)
    PS = Fr(len(G) * prod(falling(D, D) for _ in range(n)), dfact(D * n))
    PX = Fr(sum(1 for E in G if Xs <= E), len(G))
    main = Fr(prod(falling(D, x) for x in h), prod(D * n - 1 - 2 * k for k in range(len(X))))
    assert PR == PS * PX / main, (n, D, X, PR, PS * PX / main)
    return len(G), PR, PX


print("== 1. exact transfer identity  P_R = P(S) P(X in G) / main(X) ==")
cases = [
    (6, 3, [(0, 1), (2, 3), (4, 5)]),                          # perfect matching
    (6, 3, [(0, 1), (1, 2), (3, 4)]),                          # path + edge (non-regular)
    (6, 4, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]),  # C6
    (6, 4, [(0, 1), (0, 2), (0, 3), (1, 2), (4, 5)]),          # irregular
    (8, 3, [(i, (i + 1) % 8) for i in range(8)]),              # C8
    (8, 3, [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (4, 6)]),  # PM + 2 edges
    (7, 4, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 0), (0, 3)]),
]
for n, D, X in cases:
    NG, PR, PX = check_transfer(n, D, X)
    print(f"   n={n} D={D} |X|={len(X)}: #G={NG}, P_R={PR}, P(X in G)={PX}  OK")
# known count: 3-regular labelled graphs on 6 and 8 vertices
assert len(regular_graphs(6, 3)) == 70 and len(regular_graphs(8, 3)) == 19355


# ---------------------------------------------------------------- 2. global R-exponent bound
def R_exponent(D, a, X):
    n = len(a)
    g =[D - h for h in degs(n, X)]
    twoM = sum(g)
    lam = Fr(sum(x * (x - 1) for x in g), 2 * twoM)
    mu = Fr(sum(g[i] * g[j] for i, j in X), twoM)
    return -lam - lam * lam - mu + Fr(D * D - 1, 4)


def degs(n, X):
    h = [0] * n
    for u, v in X:
        h[u] += 1
        h[v] += 1
    return h


def F_of(D, L, abar):
    gam = D - 2 * L + abar
    return -(gam - 1) / 2 - ((gam - 1) / 2) ** 2 - (2 * L - abar) * gam / 2 + Fr(D * D - 1, 4)


def C_of(c):
    return 3 + 1 / c + 1 / c ** 2


def random_config(rng, n, D, L):
    """class vector a and edge multiset X with deg_X(v) = 2L - a_v (stub pairing)."""
    while True:
        a = [rng.randint(0, L) for _ in range(n)]
        if sum(a) % 2 == 0:
            break
    stubs = [v for v in range(n) for _ in range(2 * L - a[v])]
    rng.shuffle(stubs)
    X = [(stubs[2 * i], stubs[2 * i + 1]) for i in range(len(stubs) // 2)]
    return a, X


print("== 2. global bound |E_R - F(abar)| <= C(c) L^2, C(c)=3+1/c+1/c^2; F' = -(2L-abar)/2 ==")
rng = random.Random(114)
worst = Fr(0)
for D in range(6, 41, 2):
    for L in range(1, D // 2):
        c = Fr(D - 2 * L, 2 * D)          # L = (1/2 - c) D
        for _ in range(4):
            n = rng.choice([10, 20, 40])
            a, X = random_config(rng, n, D, L)
            abar = Fr(sum(a), n)
            r = R_exponent(D, a, X) - F_of(D, L, abar)
            ratio = abs(r) / (C_of(c) * L * L)
            worst = max(worst, ratio)
            assert ratio <= 1, (D, L, n, float(ratio))
        # F is quadratic with F' = -(2L-abar)/2, F'' = 1/2 (exact)
        for abar in (Fr(0), Fr(L, 3), Fr(L * L, D), Fr(L)):
            hh = Fr(1, 7)
            assert F_of(D, L, abar + hh) - F_of(D, L, abar) == -hh * (2 * L - abar) / 2 + hh * hh / 4
print(f"   max |r|/(C(c) L^2) over random configs = {float(worst):.4f} <= 1   OK")
print("   F(abar+h)-F(abar) = -h(2L-abar)/2 + h^2/4 exactly   OK")

# ---------------------------------------------------------------- 3. K-slope bound
print("== 3. |n dPhi0/dK| = D^3(D-2L)^2/(L^2(D-1)^2(D-2)(D-L)^2) <= 4D/L^2 ==")
for D in range(3, 301):
    for L in range(1, D // 2 + 1):
        s = Fr(D ** 3 * (D - 2 * L) ** 2, L * L * (D - 1) ** 2 * (D - 2) * (D - L) ** 2)
        assert s <= Fr(4 * D, L * L), (D, L)
print("   holds for 3<=D<=300, 1<=L<=D/2   OK")


# ---------------------------------------------------------------- 4. window inequality
def KL(q, p):
    t1 = 0.0 if q == 0 else q * log(q / p)
    t2 = 0.0 if q == 1 else (1 - q) * log((1 - q) / (1 - p))
    return t1 + t2


def G(x, p):
    r = p / (1 - p)
    return KL(p + x, p) - KL(p - r * x, p) / r


print("== 4. G(x) >= G''(0) x^2/4 for 0<|x|<=p/4, p<=1/2-c (c=0.02) ==")
minr = 9.0
for i in range(1, 241):
    p = 0.48 * i / 240
    G2 = (1 - 2 * p) / (p * (1 - p) ** 2)
    for j in range(1, 101):
        for sgn in (1, -1):
            x = sgn * (p / 4) * j / 100
            rr = G(x, p) / (G2 * x * x / 4)
            minr = min(minr, rr)
            assert rr >= 1, (p, x, rr)
print(f"   min G/(G''(0)x^2/4) = {minr:.4f} >= 1   OK")
# G is decreasing then increasing (paper, Lemma factor-rate), so |x|>=p/4 gives G >= G''(0)p^2/64.

# ---------------------------------------------------------------- 5. ranges
print("== 5. ranges: D = n^s, L* = D^t; sup s ==")


def sup_s(t, new):
    # old: D^3 = o(n) [3s<1], L^7 = o(D^2 n) [7ts < 2s+1]
    # new: L D^2 = o(n) [(t+2)s < 1], L^7 = o(D^2 n)
    b1 = Fr(1, t + 2) if new else Fr(1, 3)
    b2 = Fr(1, 7 * t - 2) if 7 * t > 2 else None
    return min(b1, b2) if b2 is not None else b1


for t in (Fr(0), Fr(1, 3), Fr(1, 2), Fr(2, 3), Fr(1)):
    o, nw = sup_s(t, False), sup_s(t, True)
    assert nw >= o
    print(f"   L* = D^{t}:  old D = o(n^{o}),  new D = o(n^{nw})")
assert sup_s(Fr(0), True) == Fr(1, 2) and sup_s(Fr(1, 2), True) == Fr(2, 5)
assert sup_s(Fr(1), True) == sup_s(Fr(1), False) == Fr(1, 5)
# new range contains old: t+2 <= 3 for t <= 1
print("DONE r114")

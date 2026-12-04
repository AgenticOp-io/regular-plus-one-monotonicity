"""r129b/c: kappa_3, kappa_4 of T=|F1 cap F2| (F1,F2 iid nu_L) via the subgraph-type identity
E C(T,k) = sum_tau (E N_tau(F))^2 / N_tau(K_n), and switching bounds on PM edge marginals.
Exact checks (Fractions, full enumeration n<=10) + sympy positivity certificates. Run: python -I r129b_switch.py"""
import os, sys, random, itertools as it
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I drops the script dir
import r120_kappa_stein as r120

c2 = lambda x: x * (x - 1) / 2
c3 = lambda x: x * (x - 1) * (x - 2) / 6
c4 = lambda x: x * (x - 1) * (x - 2) * (x - 3) / 24

def types(n, L, D, q):
    """N_tau(F) for an L-regular F on n vertices with D triangles and q 4-cycles, k=1..4 edges."""
    m = n * L / 2; P = n * c2(L); P4 = m * (L - 1) ** 2 - 3 * D; m0 = m - 3 * L + 2
    t1 = {'K2': m}
    t2 = {'P3': P, '2K2': c2(m) - P}
    t3 = {'K3': D, 'K13': n * c3(L), 'P4': P4, 'P3K2': P * m0 + 3 * D}
    t3['3K2'] = c3(m) - sum(t3.values())
    sP3 = P * (n - 3) * c2(L) - (L - 1) * (P * (3 * L - 4) - 6 * D) + 6 * (L - 2) * D + 4 * q  # sum over P3 of #P3 in F minus its vertices
    sC = P * c2(m0) + 3 * D * m0                                                            # sum over P3 of C(#edges of F minus its vertices, 2)
    t4 = {'C4': q, 'paw': 3 * (L - 2) * D, 'K14': n * c4(L), 'fork': 3 * (L - 1) * n * c3(L) - 6 * (L - 2) * D,
          'P5': P * (L - 1) ** 2 - (6 * L - 9) * D - 4 * q, 'K3K2': D * (m - 3 * L + 3),
          'K13K2': n * c3(L) * (m - 4 * L + 3) + 3 * (L - 2) * D, 'P4K2': P4 * (m - 4 * L + 3) + 6 * (L - 2) * D + 4 * q,
          'P3P3': sP3 / 2, 'P32K2': sC - sP3}
    t4['4K2'] = c4(m) - sum(t4.values())
    return [t1, t2, t3, t4]

def kappas(n, L, D, q):
    """kappa_3, kappa_4 (factorial cumulants) from E N_tau(F) = types(n,L,D,q); D=E#K3, q=E#C4."""
    F, K = types(n, L, D, q), types(n, n - 1, c3(n), 3 * c4(n))
    a = [1]
    for f, k in zip(F, K):
        a.append(sum(f[t] ** 2 / k[t] for t in f if not (isinstance(k[t], Fr) and k[t] == 0)))
    k3 = 6 * a[3] - 6 * a[1] * a[2] + 2 * a[1] ** 3
    k4 = 24 * (a[4] - a[1] * a[3] - a[2] ** 2 / 2 + a[1] ** 2 * a[2] - a[1] ** 4 / 4)
    return k3, k4

# ---------- A. type-count formulas vs brute force on random L-regular graphs ----------
NAME = {}
def inv(S):
    adj = {}
    for a, b in S: adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
    seen, comps = set(), []
    for v in adj:
        if v in seen: continue
        st, c = [v], set()
        while st:
            x = st.pop()
            if x not in c: c.add(x); st += adj[x]
        seen |= c; comps.append(tuple(sorted(len(adj[x]) for x in c)))
    return tuple(sorted(comps))
for name, S in {'C4': [(0,1),(1,2),(2,3),(0,3)], 'paw': [(0,1),(1,2),(0,2),(2,3)], 'K14': [(0,1),(0,2),(0,3),(0,4)],
                'fork': [(0,1),(0,2),(0,3),(3,4)], 'P5': [(0,1),(1,2),(2,3),(3,4)], 'K3K2': [(0,1),(1,2),(0,2),(5,6)],
                'K13K2': [(0,1),(0,2),(0,3),(5,6)], 'P4K2': [(0,1),(1,2),(2,3),(5,6)], 'P3P3': [(0,1),(1,2),(5,6),(6,7)],
                'P32K2': [(0,1),(1,2),(5,6),(7,8)], '4K2': [(0,1),(2,3),(4,5),(6,7)],
                'K3': [(0,1),(1,2),(0,2)], 'K13': [(0,1),(0,2),(0,3)], 'P4': [(0,1),(1,2),(2,3)], 'P3K2': [(0,1),(1,2),(5,6)],
                '3K2': [(0,1),(2,3),(4,5)]}.items():
    NAME[inv(S)] = name
def rand_reg(n, L):
    while True:
        E = set()
        for _ in range(L):
            for _ in range(500):
                p = list(range(n)); random.shuffle(p)
                M = {tuple(sorted(p[i:i + 2])) for i in range(0, n, 2)}
                if not M & E: E |= M; break
            else: break
        else: return sorted(E)
def k3k4_counts(n, E):
    Es = set(E)
    D = sum(1 for a, b, c in it.combinations(range(n), 3) if {(a, b), (a, c), (b, c)} <= Es)
    q = sum(1 for a, b, c, d in it.combinations(range(n), 4) for x, y, z, w in ((a, b, c, d), (a, b, d, c), (a, c, b, d))
            if {tuple(sorted(e)) for e in ((x, y), (y, z), (z, w), (w, x))} <= Es)
    return D, q
random.seed(1)
for n, L in [(8, 3), (10, 3), (10, 4), (12, 5)]:
    E = rand_reg(n, L); D, q = k3k4_counts(n, E)
    T = types(Fr(n), Fr(L), Fr(D), Fr(q))
    for k in (3, 4):
        cnt = {}
        for S in it.combinations(E, k):
            nm = NAME[inv(S)]; cnt[nm] = cnt.get(nm, 0) + 1
        assert all(T[k - 1][t] == cnt.get(t, 0) for t in T[k - 1]), (n, L, k)
print("A: 3- and 4-edge type counts = formulas (affine in #K3, #C4) on random regular graphs: OK")

# ---------- B. exact enumeration: kappa_3, kappa_4 from the law of T == formula(n, L, E#K3, E#C4) ----------
def graph_stats(n, mask, ed):
    E = [e for e, i in ed.items() if mask >> i & 1]
    return k3k4_counts(n, E)
for n, L in [(6, 1), (8, 1), (10, 1), (6, 2), (8, 2), (6, 3), (8, 3)]:
    P, S = r120.states(n, L)
    kap = r120.run(n, L, pair=False)
    ed = {e: i for i, e in enumerate(it.combinations(range(n), 2))}
    U = {}
    for s in S:
        u = 0
        for m in s: u |= m
        U[u] = U.get(u, 0) + 1
    sD = sq = 0
    for u, w in U.items():
        D, q = graph_stats(n, u, ed); sD += w * D; sq += w * q
    ED, EQ = Fr(sD, len(S)), Fr(sq, len(S))
    k3, k4 = kappas(Fr(n), Fr(L), ED, EQ)
    assert k3 == kap[3] and k4 == kap[4], (n, L)
    dmax = Fr(n * (n - 2) * L * (L - 1) * (L - 2), 6 * (n - 2 * L + 1) ** 2)
    chi = L * (L - 1) * (L * L - 3 * L + 3)  # proper L-colourings of C4
    assert 0 <= ED <= dmax and EQ <= Fr(3 * comb(n, 4) * chi, (n - 2 * L + 1) ** 2 * (n - 2 * L - 1) ** 2), (n, L)
    print(f"B: n={n} L={L}: E#K3={float(ED):.4f} (<= dmax {float(dmax):.3f}) E#C4={float(EQ):.4f}  8E#C4-L^4={float(8*EQ-L**4):.3f}  kappa3,kappa4 = formula EXACT")

# ---------- C. switching lemma: G = K_N minus H, H max degree h, uniform PM marginals ----------
def pm_list(N, G):
    out = []
    def rec(free, m):
        if not free: out.append(m); return
        a = free[0]
        for b in free[1:]:
            if (a, b) in G: rec([v for v in free if v not in (a, b)], m + [(a, b)])
    rec(list(range(N)), []); return out
for N, h, seed in [(10, 1, 2), (10, 2, 3), (12, 1, 4), (12, 2, 5), (8, 2, 6)]:
    random.seed(seed)
    H = set(rand_reg(N, h)[: N * h // 2 - 1])  # max degree <= h, not regular
    G = {e for e in it.combinations(range(N), 2) if e not in H}
    M = pm_list(N, G); cnt = {}
    for m in M:
        for e in m: cnt[e] = cnt.get(e, 0) + 1
    eta = Fr((N - 2) * h, (N - 2 * h - 1) * (N - 2 * h - 3))
    lo, hi = (1 - eta) / (N - 1), Fr(1, N - 2 * h - 1)
    pis = [Fr(cnt.get(e, 0), len(M)) for e in G]
    assert all(lo <= p <= hi for p in pis), (N, h)
    print(f"C: N={N} h={h}: pi in [{float(min(pis)):.4f},{float(max(pis)):.4f}] within [{float(lo):.4f},{float(hi):.4f}] OK")

# ---------- D. sympy certificates (s = sqrt n; L in [1, s/3]; termwise bounds; poly in s >= 0 for s >= s0) ----------
import sympy as sp
n_, L_, d_, Q_, sg, s, t = sp.symbols('n L delta Q sigma s t')
def nonneg(expr, s0):
    num, den = sp.fraction(sp.together(sp.expand(expr)))
    return all(all(c >= 0 for c in sp.Poly(sp.expand(x.subs(s, s0 + t)), t).all_coeffs()) for x in (num, den))
def termwise(k, j0, C1):
    """|kappa_k| <= C L^(k+1)/n^(k-1): numerator monomials bounded with L^a <= L^(k+1) (s/3)^max(a-k-1,0),
    0<=delta<=L^3 n^2/(6(n-2s/3)^2), |sigma|<=C1 L^3 (Q=(L^4+sigma)/8). Returns (U, Dn) with |kappa_k| n^(k-1)/L^(k+1) <= s^(2k-2) U/Dn."""
    kk = kappas(n_, L_, d_, (L_ ** 4 + sg) / 8)[k - 3]
    num, den = sp.fraction(sp.cancel(sp.together(kk)))
    U = 0
    for (j, i, a, b), c in sp.Poly(sp.expand(num), d_, sg, L_, n_).terms():
        e = a + 3 * j + 3 * i
        U += abs(c) * C1 ** i * (s / 3) ** max(e - k - 1, 0) * s ** (2 * b + 4 * j) / 6 ** j * (s ** 2 - 2 * s / 3) ** (2 * (j0 - j))
    return U, sp.expand(den.subs(n_, s ** 2)) * (s ** 2 - 2 * s / 3) ** (2 * j0)
U3, D3 = termwise(3, 2, 0)
assert nonneg(30 * D3 - s ** 4 * U3, 20)
print("D1: |kappa_3| <= 30 L^4/n^2 for n>=400, 1<=L<=sqrt(n)/3 (given 0<=E#K3<=dmax): CERTIFIED;",
      "asymptotic termwise const", sp.limit(s ** 4 * U3 / D3, s, sp.oo))
n, L = s ** 2, s / 3
assert nonneg(2 - L * ((n / (n - 2 * L - 1)) ** 4 - 1), 6)
w = n - 2 * L - 3; ell = (1 - n * L / w ** 2) / (n - 1); X = n * (n - 1) * (n - 2) * (n - 3) * (ell ** 4 - 4 * L / w ** 5)
assert nonneg(2 - L * (1 - X), 6) and nonneg(X, 6)
print("D2: |8 E#C4 - L^4| <= 6 L^3 for n>=36 (from the switching bounds): CERTIFIED")
U4, D4 = termwise(4, 4, 6)
assert nonneg(600 * D4 - s ** 6 * U4, 30)
print("D3: |kappa_4| <= 600 L^5/n^3 for n>=900, 1<=L<=sqrt(n)/3 (given D2 and 0<=E#K3<=dmax): CERTIFIED;",
      "asymptotic termwise const", sp.limit(s ** 6 * U4 / D4, s, sp.oo))
print("r129b asserts passed")

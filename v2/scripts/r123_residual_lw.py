"""r123: can Liebenau-Wormald (LW) replace Gao20 Thm 6 in residual-factor-sharp?  Run: python -I v2/scripts/r123_residual_lw.py
1. LW formula vs exact counts of regular graphs (checks the formula, and its error trend ~1/n).
2. Obstruction: LW is a function of the degree sequence on K_n only. The needed quantity
   P(X in G(n,D)) (X = union of two m-factors) depends on the STRUCTURE of X, not only d^X:
   exact counts for X = C6 vs 2 triangles (same degree sequence) differ.
3. Error budget: Gao per-edge error D^2/n^2 times |X|~nm edges = m D^2/n (the r114 barrier).
"""
from functools import lru_cache
from math import comb, exp, log, pi, sqrt
from fractions import Fraction

def count(n, degs, forb=frozenset()):
    """# simple graphs on 0..n-1 with degrees degs avoiding edge set forb.
    Without forb the state is canonicalised by sorting (counts are symmetric)."""
    canon = not forb
    @lru_cache(None)
    def go(v, rem):
        if v == n: return 1 if all(r == 0 for r in rem) else 0
        rest = list(range(v + 1, n)); tot = 0
        def rec(i, need, cur):
            nonlocal tot
            if need == 0:
                t = tuple(sorted(cur)) if canon else tuple(cur)
                tot += go(v + 1, t); return
            if len(rest) - i < need: return
            j = i  # index in cur (cur excludes v)
            if cur[j] > 0 and (v, rest[i]) not in forb:
                cur[j] -= 1; rec(i + 1, need - 1, cur); cur[j] += 1
            rec(i + 1, need, cur)
        if rem[0] > len(rest): return 0
        rec(0, rem[0], list(rem[1:]))
        return tot
    start = tuple(sorted(degs, reverse=True)) if canon else tuple(degs)
    return go(0, start)

def lw(n, d):
    lam = d / (n - 1)
    return sqrt(2) * exp(comb(n, 2) * (lam * log(lam) + (1 - lam) * log(1 - lam))) * comb(n - 1, d) ** n * exp(0.25)

# 1. formula vs exact (regular: gamma2 = 0)
prev = None
for d in (3, 4):
    for n in (8, 10, 12):
        if (n * d) % 2: continue
        c = count(n, [d] * n); r = c / lw(n, d)
        print(f"LW d={d} n={n} exact={c} ratio={r:.4f}")
        assert 0.8 < r < 1.2
assert count(10, [3] * 10) == 11180820  # known: labeled cubic graphs on 10 vertices
r8, r12 = count(8, [3]*8)/lw(8,3), count(12, [3]*12)/lw(12,3)
assert abs(r12 - 1) < abs(r8 - 1)  # ratio approaches 1

# 2. structure dependence of P(X in G(n,3)), |X|=6, same degree sequence (2^6,0^{n-6})
D = 3
C6 = [(0,1),(1,2),(2,3),(3,4),(4,5),(0,5)]
TT = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5)]
def with_X(n, edges):
    h = [0] * n
    for a, b in edges: h[a] += 1; h[b] += 1
    return count(n, [D - x for x in h], frozenset(edges))
rat = {}
for n in (10, 12):
    tot = count(n, [D] * n)
    pC6, pTT = Fraction(with_X(n, C6), tot), Fraction(with_X(n, TT), tot)
    rat[n] = float(pTT / pC6)
    print("n=%d P(C6)=%.6g P(2 triangles)=%.6g ratio-1=%.2e" % (n, pC6, pTT, rat[n] - 1))
    assert pC6 != pTT   # same degree sequence, different probability
assert abs(rat[12] - 1) < abs(rat[10] - 1)  # the structural correction is small and shrinking

# 3. budget: LW (K_n only) cannot supply this; Gao per-edge error D^2/n^2 * |X| ~ n m  => m D^2/n
for D_, m_, n_ in ((100, 10, 10**6), (1000, 30, 10**8)):
    err = m_ * D_**2 / n_
    print(f"D={D_} m={m_} n={n_:.0e}: sequential Gao error m D^2/n = {err:.3g}")
print("PASS")

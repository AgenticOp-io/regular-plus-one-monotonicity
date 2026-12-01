"""r80: checks for the moment bound P(K>=m) <= 2 lam^m/m! and the counting step of Lemma A'.
Run: python -I scripts/r80_moment_bound.py   (exact Fractions / integers; asserts)
The PROOF is in v2/notes/r80_moment_bound.md; this script checks its algebra and sanity-checks the
switching count on ALL labelled regular graphs for small n (a check, not part of the proof)."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial, comb

def ff(c, m):  # falling factorial
    r = 1
    for i in range(m): r *= c - i
    return r

# 1. Pascal identity (c+1)_m = (c)_m + m (c)_{m-1}, c>=0, m>=1
for c in range(0, 40):
    for m in range(1, 40):
        assert ff(c + 1, m) == ff(c, m) + m * ff(c, m - 1)

# 2. Constants: n b^2 = 1.44 D^2/n when b = 1.2 D/n; n b = 1.2 D; 1 + m/(1.2D) <= 11/6 <= 2 for 1<=m<=D
b_over = F(6, 5)
assert b_over**2 == F(36, 25) == F(144, 100)
for D in range(3, 400):
    for m in range(1, D + 1):
        assert 1 + F(m) / (b_over * D) <= F(11, 6) < 2
# exact: n^m b^{2m} = lam^m and m n^{m-1} b^{2m-1} = lam^m * m/(n b)
for n in (3000, 10**5):
    for D in (3, 10, 50):
        b = F(6, 5) * D / n; lam = F(144, 100) * D * D / n
        assert n * b * b == lam
        for m in range(1, 8):
            assert n**m * b**(2*m) == lam**m
            assert m * n**(m-1) * b**(2*m-1) == lam**m * m / (n * b)
# K <= d_v <= D, so P(K>=m)=0 for m>D (n/a in script beyond this comment); chain sizes 2m<=2D<=2D+2.
# Lemma A' denominator at the chain's worst case |H0|=2D-1, M=nD-2k: slack >= 0.9 (r76 gives h<=2D+2).
for k in range(3, 200):
    for D in (3, 4, 5, 17):
        for n in (100*k*k + 1000*k, 3*(100*k*k + 1000*k)):
            if D > F(n, 10*k): continue
            h = 2*D - 1
            den = n*D - 2*k - (2*D*D + 6*D + 2*h)
            assert den >= F(9, 10) * n * D
            assert F(D*D, 1) / den <= F(6, 5) * D / n <= F(4, 100)

# 3. Brute force on all labelled D-regular graphs: switching count of Lemma A' and the moment identity
def regular_graphs(n, D):
    pairs = [(i, j) for i in range(n) for j in range(i+1, n)]
    out = []
    def rec(idx, deg, edges):
        if idx == len(pairs):
            if all(d == D for d in deg): out.append(frozenset(edges))
            return
        i, j = pairs[idx]
        # prune: vertex i finished once all its pairs passed
        rem_i = sum(1 for (a, b) in pairs[idx:] if a == i or b == i)
        if deg[i] + rem_i < D or deg[j] + sum(1 for (a, b) in pairs[idx:] if a == j or b == j) < D: return
        if deg[i] < D and deg[j] < D:
            deg[i] += 1; deg[j] += 1; edges.append((i, j))
            rec(idx+1, deg, edges)
            edges.pop(); deg[i] -= 1; deg[j] -= 1
        rec(idx+1, deg, edges)
    rec(0, [0]*n, [])
    return out

def adj(G, n):
    A = [set() for _ in range(n)]
    for a, b in G: A[a].add(b); A[b].add(a)
    return A

def check_switch(n, D, x, y, H0, Fx, Fy, graphs):
    # S1: H0+xy in G ; S0: H0 in G, xy not in G, G avoids forbidden pairs (x,a) a in Fx, (y,b) b in Fy
    e = lambda a, b: (min(a, b), max(a, b))
    forb = {e(x, a) for a in Fx} | {e(y, b) for b in Fy}
    gs = [G for G in graphs if not (forb & G) and all(e(*h) in G for h in H0)]
    S1 = [G for G in gs if e(x, y) in G]; S0 = [G for G in gs if e(x, y) not in G]
    M = n * D; h = len(H0)
    excl = 2*D*D + 6*D + 2*h
    fwd_total = 0
    for G in S1:
        A = adj(G, n); cnt = 0
        for a in range(n):
            for b in A[a]:
                if e(a, b) in {e(*q) for q in H0}: continue
                if a in A[x] | {x} or b in A[y] | {y}: continue
                if e(x, a) in forb or e(y, b) in forb: continue
                cnt += 1  # G' = G - xy - ab + xa + yb is in S0
        assert cnt >= M - excl
        fwd_total += cnt
    bwd_total = len(S0) * D * D  # d_x d_y with d=D
    assert fwd_total <= bwd_total
    return len(S1), len(S0)

for (n, D) in [(6, 2), (6, 3), (8, 3), (8, 4)]:
    gr = regular_graphs(n, D)
    print(n, D, "graphs", len(gr))
    cases = [((0, 1), [], [], []), ((0, 1), [(2, 3)], [2], [3]), ((0, 1), [(2, 3), (4, 5)], [4], [])]
    for (x, y), H0, Fx, Fy in cases:
        # H0 must not contain xy; Fx,Fy vertices must be allowed distinct from x,y
        s = check_switch(n, D, x, y, H0, Fx, Fy, gr)
    # moment identity: E(K)_m = sum over ordered distinct tuples P(all 2m edges); P(K>=m) <= E(K)_m/m!
    v, w = 0, 1
    for m in (1, 2, 3):
        EK = F(0); tup = F(0); PK = F(0)
        for G in gr:
            A = adj(G, n)
            K = len((A[v] & A[w]) - {v, w}) + (1 if w in A[v] else 0)
            EK += ff(K, m)
            if K >= m: PK += 1
            c = len((A[v] & A[w]) - {v, w}); t = 1 if w in A[v] else 0
            assert ff(K, m) == ff(c, m) + m * t * ff(c, m - 1)
        EK /= len(gr); PK /= len(gr)
        assert PK <= EK / factorial(m)
print("r80 PASS")

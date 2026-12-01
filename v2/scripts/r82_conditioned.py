"""r82: exact checks for the conditioned moment bound P(K>=m|A), the law Q, and the base hypotheses.
Run: python -I v2/scripts/r82_conditioned.py   (exact Fractions / integers; asserts; prints 'r82 PASS')
Proofs: v2/notes/r82_conditioned.md. Brute force (n=8) checks the identities and counting steps, not the
large-n inequalities (those are vacuous at n=8); parts 4-5 check the regime arithmetic and bookkeeping for all k."""
from fractions import Fraction as Fr
from math import factorial
from itertools import permutations

def ff(c, m):
    r = 1
    for i in range(m): r *= c - i
    return r

def e(a, b): return (a, b) if a < b else (b, a)

def graphs(deg, forb):
    """All simple graphs (frozensets of pairs) with degree sequence deg avoiding the pairs in forb."""
    n = len(deg)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n) if (i, j) not in forb]
    rem = [[0] * n for _ in range(len(pairs) + 1)]  # rem[idx][v]: pairs at positions >= idx touching v
    for idx in range(len(pairs) - 1, -1, -1):
        rem[idx] = rem[idx + 1][:]
        i, j = pairs[idx]; rem[idx][i] += 1; rem[idx][j] += 1
    out, cur, need = [], [], list(deg)
    def rec(idx):
        if any(need[v] > rem[idx][v] or need[v] < 0 for v in range(n)): return
        if idx == len(pairs):
            out.append(frozenset(cur)); return
        i, j = pairs[idx]
        if need[i] and need[j]:
            need[i] -= 1; need[j] -= 1; cur.append((i, j))
            rec(idx + 1)
            cur.pop(); need[i] += 1; need[j] += 1
        rec(idx + 1)
    rec(0)
    return out

def nbrs(G, n):
    A = [set() for _ in range(n)]
    for a, b in G: A[a].add(b); A[b].add(a)
    return A

def K_of(G, n, v, w):
    A = nbrs(G, n)
    return len(A[v] & A[w]) + (1 if w in A[v] else 0)

def base(n, D, H):
    """Base after conditioning on the edge set H: degrees D - deg_H, forbidden F = H."""
    d = [D] * n
    for a, b in H: d[a] -= 1; d[b] -= 1
    return d, {e(*h) for h in H}

# ---------- 1. Conditioning on H subset G is the uniform law on the base (d - deg_H, F = H) ----------
cache = {}
def regular(n, D):
    if (n, D) not in cache: cache[(n, D)] = graphs([D] * n, set())
    return cache[(n, D)]

for (n, D, k) in [(8, 3, 4), (8, 4, 4), (8, 3, 5), (8, 4, 3)]:
    R = regular(n, D)
    cyc = [e(i, (i + 1) % k) for i in range(k)]
    for j in range(1, k + 1):
        H = cyc[:j - 1]
        d, Fb = base(n, D, H)
        # hypotheses of the base, derived (not assumed): deficit 2(j-1) <= 2k, d >= D-2, |F_s| <= 2
        assert n * D - sum(d) == 2 * (j - 1) <= 2 * k and min(d) >= D - 2
        assert all(sum(1 for p in Fb if s in p) <= 2 for s in range(n))
        lhs = {G - set(H) for G in R if set(H) <= G}
        beta = set(graphs(d, Fb))
        assert lhs == beta, (n, D, k, j)  # exact bijection G -> G - H
        # ---------- 2. Law Q and the conditioned tail, step j: u = v_{j-1}, v = v_j ----------
        u, v = j - 1, j % k
        assert e(u, v) not in Fb
        dQ, FQ = base(n, D, H + [e(u, v)])
        assert sum(dQ) == sum(d) - 2 and n * D - sum(dQ) == 2 * j <= 2 * k and min(dQ) >= D - 2
        assert all(sum(1 for p in FQ if s in p) <= 2 for s in range(n))  # |F_s|<=2 after adding uv too
        Q = graphs(dQ, FQ)
        assert {G - {e(u, v)} for G in beta if e(u, v) in G} == set(Q)  # law of G | uv in G is Q
        for w in range(k, n):
            A_ev = [G for G in beta if e(u, v) in G and e(u, w) not in G]
            for G in A_ev:  # K is unchanged by deleting uv on A
                assert K_of(G, n, v, w) == K_of(G - {e(u, v)}, n, v, w) <= d[v] - 1
            Qout = [G for G in Q if e(u, w) not in G]
            assert len(A_ev) == len(Qout)
            Qn = len(Q); q = Fr(len(Q) - len(Qout), Qn)
            for m in range(1, D + 1):
                pA = Fr(sum(1 for G in A_ev if K_of(G, n, v, w) >= m), len(A_ev))
                pQout = Fr(sum(1 for G in Qout if K_of(G, n, v, w) >= m), len(Qout))
                assert pA == pQout  # P(K>=m | A) = Q(K>=m | uw out), exactly
                EQ = Fr(sum(ff(K_of(G, n, v, w), m) for G in Q), Qn)
                assert pA <= Fr(sum(1 for G in Q if K_of(G, n, v, w) >= m), Qn) / (1 - q) <= EQ / factorial(m) / (1 - q)
                # E_Q (K)_m = sum over ordered distinct witness tuples of Q(all edges) + m * (vw term); x=u gives 0 (vu forbidden in Q)
                if m <= 2:
                    others = [x for x in range(n) if x not in (v, w)]
                    def Qall(edges):
                        es = {e(*z) for z in edges}
                        return Fr(sum(1 for G in Q if es <= G), Qn)
                    tup = sum(Qall([(v, x) for x in t] + [(w, x) for x in t]) for t in permutations(others, m))
                    tau = sum(Qall([(v, w)] + [(v, x) for x in t] + [(w, x) for x in t]) for t in permutations(others, m - 1))
                    assert EQ == tup + m * tau
                    assert Qall([(v, u)]) == 0
            # z-term: z = P(B, K = d_v) <= E[1_uw 1_{uv out} (K)_{d_v}]/d_v!, and witnesses x=u contribute 0
            B = [G for G in beta if e(u, w) in G and e(u, v) not in G]
            z = Fr(sum(1 for G in B if K_of(G, n, v, w) == d[v]), len(beta))
            assert z <= Fr(sum(ff(K_of(G, n, v, w), d[v]) for G in B), len(beta)) / factorial(d[v])
print("parts 1-2 PASS (conditioning = base; law Q; P(K>=m|A) = Q(K>=m|uw out); z-term)")

# ---------- 3. Lemma A' counting with |F_x| = 3, non-regular, deficit (first-run Q bases) ----------
def check_switch(d, forb, x, y, H0):
    n = len(d)
    Fx = {a for a in range(n) if e(x, a) in forb}; Fy = {b for b in range(n) if e(y, b) in forb}
    gs = [G for G in graphs(d, forb) if all(e(*h) in G for h in H0)]
    S1 = [G for G in gs if e(x, y) in G]; S0 = [G for G in gs if e(x, y) not in G]
    M = sum(d); h = len(H0); D = max(d)
    excl = 2 * D * (D + 1) + D * (len(Fx) + len(Fy)) + 2 * h
    H0s = {e(*q) for q in H0}
    images = set(); fwd_total = 0; S0set = set(S0)
    for G in S1:
        A = nbrs(G, n); cnt = 0
        for a in range(n):
            for b in A[a]:
                if e(a, b) in H0s or a in A[x] | {x} or b in A[y] | {y} or a in Fx or b in Fy: continue
                G2 = (G - {e(x, y), e(a, b)}) | {e(x, a), e(y, b)}
                assert len(G2) == len(G) and G2 in S0set  # valid image in S0
                images.add((G2, a, b)); cnt += 1
        assert cnt >= M - excl
        fwd_total += cnt
    assert len(images) == fwd_total  # injective
    for (G2, a, b) in images:
        A2 = nbrs(G2, n); assert a in A2[x] and b in A2[y]
    assert fwd_total <= len(S0) * d[x] * d[y]
    return len(S1), len(S0)

n, D = 8, 4
H = [(0, 1), (1, 2), (2, 3)]            # path v0..v3; base beta_4 (k >= 5)
u, s = 3, 1                             # first run pair (u, s), s interior: us not in F
d, Fb = base(n, D, H); assert e(u, s) not in Fb
dQ, FQ = base(n, D, H + [e(u, s)])      # Q of the first run: d_s = D-3, |F_s| = 3
assert dQ[s] == D - 3 and sum(1 for p in FQ if s in p) == 3
tot = 0
for (x, y, H0) in [(1, 5, []), (1, 6, [(4, 5)]), (5, 6, [(0, 4)]), (1, 4, [(5, 6), (6, 7)]), (0, 7, [(2, 5)])]:
    a1, a0 = check_switch(dQ, FQ, x, y, H0); tot += a1
assert tot > 0
print("part 3 PASS (Lemma A' counting with |F_x|=3, deficit, non-regular)")

# ---------- 4. Regime arithmetic: den >= 0.9 nD for deficit <= 4k, |F_x|,|F_y| <= 3, h <= 2D+2 ----------
# den/(nD) >= 1 - 2D/n - 12/n - (4+4k)/(nD) >= L(k) := 1 - 1/15 - 12/(1000k) - (4+4k)/(3000k); increasing in k.
L = lambda k: 1 - Fr(1, 15) - Fr(12, 1000 * k) - Fr(4 + 4 * k, 3000 * k)
assert L(3) >= Fr(9, 10) and all(L(k + 1) >= L(k) for k in range(3, 2000))
for k in list(range(3, 60)) + [100, 1000, 10**4]:
    nmin = 100 * k * k + 1000 * k
    for n in (nmin, 2 * nmin + 1, 10 * nmin):
        Dmax = n // (10 * k)
        for D in sorted({3, 4, 5, Dmax // 2, Dmax}):
            if D < 3: continue
            excl = 2 * D * (D + 1) + 6 * D + 2 * (2 * D + 2)
            den = n * D - 4 * k - excl
            assert den >= Fr(9, 10) * n * D
            assert Fr(D * D, den) <= Fr(6, 5) * D / n <= Fr(1, 25)
print("part 4 PASS (Lemma A' denominator >= 0.9 nD under the weakened hypotheses)")

# ---------- 5. Bookkeeping of every base used, all k, all steps, all first-run pairs ----------
for k in range(3, 41):
    S = range(k)
    cyc = [e(i, (i + 1) % k) for i in range(k)]
    for j in range(1, k + 1):
        H = cyc[:j - 1]
        degH = [0] * k; F = {s: set() for s in S}
        for a, b in H: degH[a] += 1; degH[b] += 1; F[a].add(b); F[b].add(a)
        assert 2 * (j - 1) <= 2 * k and max(degH) <= 2 and max(len(F[s]) for s in S) <= 2   # beta_j
        u, v = j - 1, j % k
        assert v not in F[u] and degH[v] <= 1 and degH[u] <= 1   # Q_j: deg_H+uv <= 2, |F| <= 2, deficit 2j
        assert 2 * j <= 2 * k
        for (a, bb) in [(u, v)] + [(u, s) for s in S if s != u and s not in F[u]]:
            # any edge marginal in beta_j: Q = beta_j minus ab; deficit 2j <= 2k, |F| <= 3, degree >= D-3
            assert degH[a] + 1 <= 3 and degH[bb] + 1 <= 3 and len(F[a]) + 1 <= 3 and len(F[bb]) + 1 <= 3
print("part 5 PASS (bases: beta_j deficit<=2k, d>=D-2, |F|<=2; chain Q same; first-run Q |F|<=3, d>=D-3)")

# ---------- 6. Edge-set sizes and the constants in the conditioned bounds ----------
# moment bound on Q: 2m <= 2(D-1) edges (K <= d_v - 1 on A); z-term: 2d_v+1 <= 2D+1 edges -> conditioning <= 2D.
b_over_D_n = Fr(6, 5); c1 = 1 / (1 - Fr(1, 25))
assert c1 == Fr(25, 24)
for D in range(3, 500):
    for m in range(1, D + 1):
        assert 1 + Fr(m) / (b_over_D_n * D) <= Fr(11, 6)
assert 2 * c1 == Fr(25, 12) and Fr(11, 6) * c1 <= Fr(23, 12)  # P(K>=m|A) <= (25/12) lam^m/m!  (sharper: 1.91)

# ---------- 7. r78 correction: E_Q(K)_2 <= lam^2 (1 + 2/(1.2D)), the vw term r78 dropped ----------
# small part of R2 (K<=d/2): (2/d) * (25/24) * E_Q(K)_2 / (d(d-1)) <= 2 c lam2 (1+5/(3D)) D^3/(d^2(d-1)) * D/n^2
lam2 = Fr(144, 100) ** 2
assert Fr(2) / Fr(6, 5) == Fr(5, 3)
best = max((2 * c1 * lam2 * (1 + Fr(5, 3 * D)) * Fr(D**3, d * d * (d - 1)), D, d)
           for D in range(3, 3000) for d in range(max(2, D - 2), D + 1))
crude = 2 * c1 * lam2 * 54 * (1 + Fr(5, 9))        # text inputs d(d-1)>=D^2/18, d>=D/3 (ratio<=54), worst factor D=3
assert all(Fr(D**3, d * d * (d - 1)) <= 54 for D in range(3, 3000) for d in range(max(2, D - 2), D + 1))
print("r78 small part, corrected: true sup %.3f at (D,d)=%s; crude %.2f; a_v x: %.2f, %.2f"
      % (float(best[0]), best[1:], float(crude), 2 * float(best[0]), 2 * float(crude)))
assert crude <= 466 and 2 * crude <= 932 and best[0] <= crude
# the text's literal 2.08 lam^2 = 2 * 1.04 * lam^2 is the moment bound E(K)_2 <= 2 lam^2 (r80) times 1.04;
# with 25/24 instead of 1.04 it reads 466.56 > 466 (r78); the sharper (1+5/(3D)) <= 14/9 < 2 closes it.
assert 2 * 2 * c1 * lam2 * 54 > 466
print("r82 PASS")

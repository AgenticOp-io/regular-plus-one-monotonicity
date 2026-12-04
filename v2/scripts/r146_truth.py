"""r146: is conj:config-split plausibly true?  python -I r146_truth.py [nmaxA] [S_B]   (~5-10 min, prints PASS)

A. EXACT family with d -> infinity: D = n-3 (complement C = K_n \\ F is 2-regular), host X ~ G(n,p).
   F subset X  <=>  Y0 := K_n \\ X subset C, and N_D(X) = #{2-regular C' >= Y0} =: N(Y0).  So
   nu_D(C) ∝ sum_{y subset C} q^|y| p^(n-|y|) / N(y),  mu_D = uniform 2-regular C.  Both depend only on C's cycle type.
   N(y) depends only on (a0,a1,a2) = #(isolated vertices, single edges, paths >= 2 edges) of y (closed cycles of y are inert),
   by the recursion in Nrec (checked by brute force n<=8).  The whole chain is checked against the definition (all 2^15 hosts, n=6).
   Output: dTV(nu_D, mu_D), chi^2 for n = 6..nmaxA, p in {1/2, 2/3, 1/3}.  Bounded surplus Delta-D <= 2: NOT the Chernoff regime.
B. MECHANISM (proxy for per-host flatness (A2)/(N1)/Lemma T): Var over random bipartite graphs with a FIXED degree sequence of
   log perm (= log N_1).  Regular (all 4) vs irregular (half 3, half 5).  Heuristic: regular -> O(1) (cycles only),
   irregular -> grows linearly in n (degree-correlation term, Bethe/Sinkhorn-explained).  Exact perms (int64 subset DP).
"""
import math, random, sys, time
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations
import numpy as np

sys.setrecursionlimit(10000)


# ---------------- A. exact co-degree-2 family ----------------
@lru_cache(maxsize=None)
def Nrec(a0, a1, a2):
    """# simple 2-regular graphs on the vertex set containing a linear forest with a0 isolated vertices, a1 single edges, a2 longer paths."""
    if a0 < 0 or a1 < 0 or a2 < 0: return 0
    if a2:  # first end of a long path: close it, or join another long path / single edge / isolated vertex
        return (2 * a2 - 1) * Nrec(a0, a1, a2 - 1) + 2 * a1 * Nrec(a0, a1 - 1, a2) + a0 * Nrec(a0 - 1, a1, a2)
    if a1:  # end of a single edge uv: not v (double edge); another single edge -> 3-path; isolated -> 2-path
        return 2 * (a1 - 1) * Nrec(a0, a1 - 2, 1) + a0 * Nrec(a0 - 1, a1 - 1, 1)
    if a0:  # isolated v: first neighbour w (v's two edges unordered -> /2)
        t = (a0 - 1) * Nrec(a0 - 2, 1, 0); assert t % 2 == 0; return t // 2
    return 1


def two_regular(n):
    """All 2-regular simple graphs on range(n) as frozensets of edges (brute force, n<=8)."""
    out = set()
    E = [(i, j) for i in range(n) for j in range(i + 1, n)]
    def rec(deg, chosen, start):
        if all(x == 2 for x in deg): out.add(frozenset(chosen)); return
        v = next(i for i in range(n) if deg[i] < 2)
        for u in range(n):
            e = (min(u, v), max(u, v))
            if u != v and deg[u] < 2 and e not in chosen:
                deg[u] += 1; deg[v] += 1; chosen.add(e); rec(deg, chosen, 0); chosen.discard(e); deg[u] -= 1; deg[v] -= 1
    rec([0] * n, set(), 0)
    return [c for c in out]


def composition(y, n):
    """(a0,a1,a2) of edge set y (assumed subgraph of a 2-regular graph); vertices on closed cycles of y are dropped."""
    adj = {v: [] for v in range(n)}
    for a, b in y: adj[a].append(b); adj[b].append(a)
    seen = set(); a0 = a1 = a2 = 0
    for v in range(n):
        if v in seen: continue
        comp = [v]; seen.add(v); st = [v]
        while st:
            x = st.pop()
            for w in adj[x]:
                if w not in seen: seen.add(w); comp.append(w); st.append(w)
        ne = sum(len(adj[x]) for x in comp) // 2
        if ne == len(comp): continue           # closed cycle
        if ne == 0: a0 += 1
        elif ne == 1: a1 += 1
        else: a2 += 1
    return a0, a1, a2


def check_N_bruteforce():
    for n in range(3, 9):
        Cs = two_regular(n)
        assert len(Cs) == [0, 0, 0, 1, 3, 12, 70, 465, 3507][n]   # A001205
        rng = random.Random(n)
        for C in rng.sample(Cs, min(len(Cs), 6)):
            Cl = sorted(C)
            for r in range(len(Cl) + 1):
                for y in (combinations(Cl, r) if r <= 2 or r >= len(Cl) - 1 else [tuple(rng.sample(Cl, r)) for _ in range(4)]):
                    ys = set(y)
                    brute = sum(1 for Cp in Cs if ys <= Cp)
                    assert brute == Nrec(*composition(ys, n)), (n, y)


def cycle_type(C, n):
    adj = {v: [] for v in range(n)}
    for a, b in C: adj[a].append(b); adj[b].append(a)
    seen = set(); t = []
    for v in range(n):
        if v in seen: continue
        L = 0; st = [v]; seen.add(v)
        while st:
            x = st.pop(); L += 1
            for w in adj[x]:
                if w not in seen: seen.add(w); st.append(w)
        t.append(L)
    return tuple(sorted(t))


def arc_table(kmax, a):
    """S[j][L] = {(a0,a1,a2): weight} for sequences of j arcs of total length L; arc of length l has weight a^l."""
    S = [[dict() for _ in range(kmax + 1)] for _ in range(kmax + 1)]
    S[0][0][(0, 0, 0)] = 1
    for j in range(1, kmax + 1):
        for L in range(kmax + 1 - j):
            acc = {}
            for l in range(L + 1):
                key_add = (1, 0, 0) if l == 0 else (0, 1, 0) if l == 1 else (0, 0, 1)
                for key, w in S[j - 1][L - l].items():
                    k2 = (key[0] + key_add[0], key[1] + key_add[1], key[2] + key_add[2])
                    acc[k2] = acc.get(k2, 0) + w * a ** l
            S[j][L] = acc
    return S


def cycle_polys(kmax, a, b):
    """P_k = sum over edge subsets y of a k-cycle of a^|y| b^(k-|y|) x^{composition}; integer dict."""
    S = arc_table(kmax, a); P = {}
    for k in range(3, kmax + 1):
        acc = {(0, 0, 0): Fr(a ** k)}
        for j in range(1, k + 1):
            for key, w in S[j][k - j].items():
                acc[key] = acc.get(key, 0) + Fr(k, j) * w * b ** j
        assert all(v.denominator == 1 for v in acc.values())
        P[k] = {key: int(v) for key, v in acc.items()}
    return P


def partitions(n, mn=3):
    if n == 0: yield (); return
    for k in range(mn, n + 1):
        for rest in partitions(n - k, k): yield (k,) + rest


def family_exact(n, a, b):
    """Exact (Fractions) nu and mu over cycle types; p = b/(a+b)."""
    P = cycle_polys(n, a, b); nu = {}; mu = {}
    for t in partitions(n):
        poly = {(0, 0, 0): 1}
        for k in t:
            new = {}
            for k1, w1 in poly.items():
                for k2, w2 in P[k].items():
                    kk = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2]); new[kk] = new.get(kk, 0) + w1 * w2
            poly = new
        h = sum(Fr(w, Nrec(*key)) for key, w in poly.items())
        aut = 1
        for k in set(t): aut *= (2 * k) ** t.count(k) * math.factorial(t.count(k))
        mu[t] = Fr(1, aut); nu[t] = mu[t] * h
    Zm = sum(mu.values()); Zn = sum(nu.values())
    return {t: nu[t] / Zn for t in nu}, {t: mu[t] / Zm for t in mu}


def family_float(n, a, b, P):
    """Same as family_exact in float64 (all terms positive, no cancellation): DFS over partitions sharing prefixes."""
    sh = (n + 1,) * 3
    Ninv = np.zeros(sh)
    for i in range(n + 1):
        for j in range(n + 1 - i):
            for k in range(n + 1 - i - j):
                v = Nrec(i, j, k); Ninv[i, j, k] = 1.0 / v if v else 0.0
    Pk = {k: [(key, float(w)) for key, w in P[k].items()] for k in P}
    nu = {}; mu = {}
    def mult(arr, k):
        out = np.zeros(sh)
        for (i, j, l), w in Pk[k]:
            out[i:, j:, l:] += w * arr[:n + 1 - i, :n + 1 - j, :n + 1 - l]
        return out
    def dfs(rem, mn, arr, t):
        if rem == 0:
            h = float((arr * Ninv).sum())
            la = sum(math.log(2 * k) * t.count(k) + math.lgamma(t.count(k) + 1) for k in set(t))
            mu[t] = -la; nu[t] = h; return
        for k in range(mn, rem + 1):
            if rem - k == 0 or rem - k >= k: dfs(rem - k, k, mult(arr, k), t + (k,))
    a0 = np.zeros(sh); a0[0, 0, 0] = 1.0
    dfs(n, 3, a0, ())
    ts = list(mu); lm = np.array([mu[t] for t in ts]); m = np.exp(lm - lm.max()); m /= m.sum()
    h = np.array([nu[t] for t in ts]); nn = m * h; nn /= nn.sum()
    return ts, nn, m


def check_definition_n6():
    """nu_D at n=6, D=3 from the definition (all 2^15 hosts) equals the cycle-type formula, p=1/2 and p=2/3."""
    n = 6; E = [(i, j) for i in range(n) for j in range(i + 1, n)]; ei = {e: i for i, e in enumerate(E)}
    Cs = two_regular(n); full = (1 << 15) - 1
    Fm = [full ^ sum(1 << ei[e] for e in C) for C in Cs]       # F = complement of C
    for (a, b) in ((1, 1), (1, 2)):                             # q:p
        p = Fr(b, a + b); q = 1 - p
        nuF = [Fr(0)] * len(Cs)
        for X in range(1 << 15):
            fs = [i for i, f in enumerate(Fm) if f & X == f]
            if not fs: continue
            w = p ** bin(X).count("1") * q ** (15 - bin(X).count("1")) / len(fs)
            for i in fs: nuF[i] += w
        Z = sum(nuF); byt = {}
        for i, C in enumerate(Cs): t = cycle_type(C, n); byt[t] = byt.get(t, 0) + nuF[i] / Z
        nu, mu = family_exact(n, a, b)
        assert byt == nu, (byt, nu)
    return True


def part_a(nmax):
    t0 = time.time()
    check_N_bruteforce(); check_definition_n6()
    for n in (7, 9, 11):  # float path == exact path
        for (a, b) in ((1, 1), (1, 2)):
            nu, mu = family_exact(n, a, b); P = cycle_polys(n, a, b); ts, nn, m = family_float(n, a, b, P)
            assert max(abs(float(nu[t]) - nn[i]) for i, t in enumerate(ts)) < 1e-12
            assert max(abs(float(mu[t]) - m[i]) for i, t in enumerate(ts)) < 1e-12
    print(f" A checks PASS (N recursion brute n<=8, definition n=6 all hosts, float==exact n=7,9,11) [{time.time()-t0:.0f}s]")
    rows = []
    for (a, b, lab) in ((1, 1, "1/2"), (1, 2, "2/3"), (2, 1, "1/3")):
        P = cycle_polys(nmax, a, b)
        for n in [n for n in list(range(6, 17)) + [20, 24, 28, 32, 36, 40, 44, 48] if n <= nmax]:
            ts, nn, m = family_float(n, a, b, P)
            tv = 0.5 * np.abs(nn - m).sum(); c2 = float((nn ** 2 / m).sum() - 1)
            assert tv * tv <= c2 / 4 + 1e-15
            rows.append((lab, n, n - 3, len(ts), tv, c2))
    print(" A exact: p | n | D=n-3 | #types | dTV(nu_D,mu_D) | chi2 | n*TV")
    for lab, n, D, nt, tv, c2 in rows:
        print(f"   {lab} | {n:2d} | {D:2d} | {nt:4d} | {tv:.3e} | {c2:.3e} | {n*tv:.3f}")
    print(f" [A {time.time()-t0:.0f}s]")
    return rows


# ---------------- B. mechanism: log N_1 at fixed degree sequence ----------------
def rand_bip(deg, rng):
    """Exactly uniform simple bipartite graph, both sides with degree list deg (configuration model, reject multi-edges)."""
    n = len(deg); L = [i for i in range(n) for _ in range(deg[i])]; R = L[:]
    while True:
        rng.shuffle(R); es = set(zip(L, R))
        if len(es) == len(L): break
    A = np.zeros((n, n), dtype=np.int64)
    for a, b in es: A[a, b] = 1
    assert (A.sum(1) == deg).all() and (A.sum(0) == deg).all()
    return A


_IDX = {}
def perm(A):
    n = len(A)
    if n not in _IDX:
        masks = np.arange(1 << n, dtype=np.int64)
        _IDX[n] = [(np.nonzero(masks >> j & 1)[0], np.nonzero(masks >> j & 1)[0] ^ (1 << j)) for j in range(n)]
    f = np.zeros(1 << n, dtype=np.int64); f[0] = 1
    for i in range(n):
        g = np.zeros_like(f)
        for j in np.nonzero(A[i])[0]:
            on, off = _IDX[n][j]; g[on] += f[off]
        f = g
    return int(f[-1])


def bethe_est(A, it=500):
    x = np.ones(len(A)); y = np.ones(len(A)); Af = A.astype(float)
    for _ in range(it):
        x = 1 / (Af @ y); y = 1 / (Af.T @ x)
    B = x[:, None] * Af * y[None, :]
    bb = B[A > 0]
    return float((-np.log(x)).sum() + (-np.log(y)).sum() + ((1 - bb) * np.log1p(-bb)).sum())


def part_b(S):
    t0 = time.time()
    assert perm(np.ones((4, 4), dtype=np.int64)) == 24 and perm(np.eye(5, dtype=np.int64)) == 1
    A = np.array([[1, 1, 0], [0, 1, 1], [1, 0, 1]], dtype=np.int64); assert perm(A) == 2
    rows = []
    for lab, mk in (("regular 4", lambda n: [4] * n), ("irregular 3/5", lambda n: [3, 5] * (n // 2))):
        for n in (8, 10, 12, 14, 16, 18, 20):
            rng = random.Random(1000 + n); lp = []; be = []
            for _ in range(S):
                A = rand_bip(mk(n), rng); v = perm(A); assert v > 0
                lp.append(math.log(v)); be.append(bethe_est(A))
            lp = np.array(lp); be = np.array(be)
            var = lp.var(ddof=1); res = (lp - be).var(ddof=1)
            se = var * math.sqrt(2 / (S - 1))
            corr = float(np.corrcoef(lp, be)[0, 1]) if be.std() > 1e-12 else float("nan")
            rows.append((lab, n, S, var, se, res, corr))
            print(f"   {lab:14s} n={n:2d} S={S} Var(log perm)={var:.4f} +- {se:.4f}  Var/n={var/n:.5f}  Var(log perm - Bethe)={res:.4f}  corr={corr:.2f}  [{time.time()-t0:.0f}s]")
    return rows


if __name__ == "__main__":
    nmaxA = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    S = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    part_a(nmaxA)
    print(" B mechanism (bipartite, fixed degree sequence on both sides):")
    part_b(S)
    print("PASS")

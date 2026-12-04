"""r131a: MC data on dTV(nu_D, mu_D), n=12..20. Run: python -I r131_tv.py [S]   (~8 min at S=1500)
nu_D: X~G(n,p) conditioned on N_D(X)>=1, uniform D-factor of X. mu_D: uniform D-regular graph (pairing model).
dTV is bounded below by TV of any statistic of F. We report, for T=#triangles and (T,tr A^4,tr A^5):
raw empirical TV, a null (two independent mu_D samples, same size) and the excess. Also the standardized mean shift of T.
Empirical TV is biased up by ~ sqrt(#values/S), so only the excess over the null means anything; small TV is NOT resolved."""
import random, sys, time, math
import numpy as np
from collections import Counter

def sample_mu(n, D, rng):
    while True:
        pts = [v for v in range(n) for _ in range(D)]; rng.shuffle(pts)
        E = set()
        for i in range(0, len(pts), 2):
            a, b = pts[i], pts[i+1]
            e = (min(a, b), max(a, b))
            if a == b or e in E: break
            E.add(e)
        else: return E

def count_and_sample(adj, n, D, rng):
    """returns (N, factor edges) uniform among D-factors of adj, or (0,None)."""
    memo = {}
    def N(res):
        v = next((i for i in range(n) if res[i]), None)
        if v is None: return 1
        if res[v] < 0: return 0
        if res in memo: return memo[res]
        nb = [u for u in adj[v] if u > v and res[u] > 0]
        tot = 0
        k = res[v]
        if len(nb) >= k:
            for S in combos(nb, k):
                r = list(res); r[v] = 0
                for u in S: r[u] -= 1
                tot += N(tuple(r))
        memo[res] = tot; return tot
    start = tuple([D]*n); tot = N(start)
    if tot == 0: return 0, None
    res = start; F = set()
    while any(res):
        v = next(i for i in range(n) if res[i])
        nb = [u for u in adj[v] if u > v and res[u] > 0]; k = res[v]
        opts = []
        for S in combos(nb, k):
            r = list(res); r[v] = 0
            for u in S: r[u] -= 1
            opts.append((S, tuple(r), N(tuple(r))))
        x = rng.random()*sum(o[2] for o in opts)
        for S, r, c in opts:
            x -= c
            if x < 0: break
        F |= {(v, u) for u in S}; res = r
    return tot, F

def combos(l, k):
    from itertools import combinations
    return combinations(l, k)

def stat(F, n):
    A = np.zeros((n, n), dtype=np.int64)
    for a, b in F: A[a, b] = A[b, a] = 1
    A2 = A @ A; A3 = A2 @ A; A4 = A3 @ A
    return (int(np.trace(A3)) // 6, int(np.trace(A4)), int(np.trace(A4 @ A)))

def tv(c1, c2):
    s1, s2 = sum(c1.values()), sum(c2.values())
    return .5*sum(abs(c1[k]/s1 - c2[k]/s2) for k in set(c1) | set(c2))

def run(n, D, p, S, seed):
    rng = random.Random(seed)
    mu = [stat(sample_mu(n, D, rng), n) for _ in range(2*S)]
    nu, fail = [], 0
    while len(nu) < S:
        adj = [[] for _ in range(n)]
        for a in range(n):
            for b in range(a+1, n):
                if rng.random() < p: adj[a].append(b); adj[b].append(a)
        tot, F = count_and_sample(adj, n, D, rng)
        if F is None: fail += 1; continue
        nu.append(stat(F, n))
    out = {}
    for name, f in (("T", lambda s: s[0]), ("TC", lambda s: s)):
        a, b, c = Counter(map(f, mu[:S])), Counter(map(f, mu[S:])), Counter(map(f, nu))
        out[name] = (tv(c, a), tv(a, b))
    T_nu = np.array([s[0] for s in nu]); T_mu = np.array([s[0] for s in mu])
    sd = T_mu.std()
    shift = (T_nu.mean() - T_mu.mean())/sd
    se = math.sqrt(1/S + 1/(2*S) )
    return out, shift, se, fail/(fail+S)

if __name__ == "__main__":
    S = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    # self-check: sampler gives D-regular graphs; factor sampler returns D-regular subgraph of host
    rng = random.Random(1); E = sample_mu(12, 3, rng)
    assert all(sum(v in e for e in E) == 3 for v in range(12))
    adj = [[u for u in range(8) if u != v] for v in range(8)]
    t, F = count_and_sample(adj, 8, 3, rng); assert t == 19355 and len(F) == 12  # # labelled 3-regular graphs on 8 vertices
    print("n D p | TV(T) null | TV(T,C4,C5) null | mean shift of T (sd units, +-se) | P(N=0)")
    t0 = time.time()
    for D in (3, 4):
        for n in (12, 14, 16, 18):  # n=20 exceeds the 10 min budget
            for lab, p in (("1/2", .5),):  # p=1.5D/n gives N=0 almost always at n<=20; p=3/4 too slow (dense DP)
                o, sh, se, f = run(n, D, p, S, 100*n+D)
                print(f"n={n} D={D} p={lab}={p:.3f} | {o['T'][0]:.3f} {o['T'][1]:.3f} | {o['TC'][0]:.3f} {o['TC'][1]:.3f} | {sh:+.3f} +-{se:.3f} | {f:.2f}  [{time.time()-t0:.0f}s]", flush=True)
    print("PASS")

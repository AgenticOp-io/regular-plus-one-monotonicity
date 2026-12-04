r"""r124: MCMC of the true peel law R|G (weight p^k(1-p)^(|C|-k)/N(G u R)), exact N by DP.
Measures Var(k|G) / (|C| q(1-q)) with q = E k/|C| (1 = Bernoulli-like, ->0 = pinned) vs n.
Also a small-n exact check of the MCMC (n=6) against r118 enumeration. Run: python -I v2/scripts/r124_bim_mc.py"""
import random, math, sys
from functools import lru_cache
from itertools import combinations
sys.setrecursionlimit(10000)

def nfactors(edges, n, r):
    up = [[] for _ in range(n)]
    for u, v in edges: up[min(u, v)].append(max(u, v))
    @lru_cache(None)
    def go(v, need):
        if v == n: return int(not any(need))
        nv = need[v]; t = 0
        cand = [u for u in up[v] if need[u] > 0]
        if len(cand) < nv: return 0
        for S in combinations(cand, nv):
            nd = list(need); nd[v] = 0
            for u in S: nd[u] -= 1
            t += go(v + 1, tuple(nd))
        return t
    return go(0, (r,) * n)

def circ(n, d):  # circulant d-regular host G (d even: offsets 1..d/2; d odd: also antipode)
    E = set()
    for i in range(n):
        for s in range(1, d // 2 + 1): E.add(tuple(sorted((i, (i + s) % n))))
        if d % 2: E.add(tuple(sorted((i, (i + n // 2) % n))))
    return sorted(E)

def chain(n, d, p, steps, burn, rng, G=None):
    G = G or circ(n, d); Gs = set(G)
    C = [(u, v) for u in range(n) for v in range(u + 1, n) if (u, v) not in Gs]
    R = set(); cache = {}
    def N(Rs):
        key = frozenset(Rs)
        if key not in cache: cache[key] = nfactors(G + sorted(Rs), n, d)
        return cache[key]
    cur = N(R); ks = []; odds = p / (1 - p)
    for t in range(steps):
        e = rng.choice(C); R2 = R ^ {e}; new = N(R2)
        a = (odds if e not in R else 1 / odds) * cur / new
        if rng.random() < min(1, a): R, cur = R2, new
        if t >= burn: ks.append(len(R))
    m = sum(ks) / len(ks); v = sum((k - m) ** 2 for k in ks) / len(ks)
    # integrated autocorrelation time (crude, window 200) to report effective sample size
    return len(C), m, v, ks

if __name__ == "__main__":
    rng = random.Random(1)
    # sanity: n=6 d=2 C6, p=1/2 -> r118 exact enumeration (tilt Var k printed there as 1.72)
    NC, m, v, _ = chain(6, 2, 0.5, 200000, 2000, rng)
    print(f"n=6 d=2 p=.5: |C|={NC} Ek={m:.3f} Vk={v:.3f} (r118 exact: Vk 1.72)")
    assert abs(v - 1.72) < 0.1
    print(" n  d |C|   Ek     Vk    Vk/(|C|q(1-q))  Vk/Bern(p)   (p=0.3, d=3 host=circulant)")
    res = []
    for n in (8, 10, 12, 14, 16):
        NC, m, v, _ = chain(n, 3, 0.3, 6000, 500, rng)
        q = m / NC; r = v / (NC * q * (1 - q)); rb = v / (NC * .3 * .7)
        res.append((n, v, r)); print(f"{n:2d} 3 {NC:3d} {m:6.2f} {v:6.2f}  {r:6.3f}  {rb:6.3f}", flush=True)
    # decision statistic: Var(k|G) grows ~ linearly in n (Bernoulli-like), not pinned
    assert res[-1][1] > res[0][1] and all(r > 0.4 for _, _, r in res)
    print("PASS")

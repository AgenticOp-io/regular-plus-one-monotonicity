"""r120: exchangeable-pair (heat-bath on one PM of F2) for T=|F1 cap F2|; exact pair identity and
factorial-cumulant / Stein-regression data, n<=10. Run: python -I r120_kappa_stein.py"""
from fractions import Fraction as Fr
from itertools import combinations
import numpy as np

def pms(n):
    ed = {e: i for i, e in enumerate(combinations(range(n), 2))}
    out = []
    def rec(free, m):
        if not free: out.append(m); return
        a = free[0]
        for b in free[1:]:
            rec([v for v in free if v not in (a, b)], m | 1 << ed[(a, b)])
    rec(list(range(n)), 0)
    return out

def states(n, L):
    P = pms(n); S = [()]
    for _ in range(L):
        S = [s + (m,) for s in S for m in P if all(m & x == 0 for x in s)]
    return P, S

pc = lambda x: bin(x).count("1")

def flog_cumulants(dist, K):
    """dist: {t: Fraction prob}. f(1+u)=sum E C(T,k) u^k; return kappa_k=k! [u^k] log f."""
    from math import comb, factorial
    N = max(dist)
    a = [sum(p * comb(t, k) for t, p in dist.items()) for k in range(K + 1)]
    l = [Fr(0)] * (K + 1)  # log series via l' = a'/a
    for k in range(1, K + 1):
        l[k] = (k * a[k] - sum(j * l[j] * a[k - j] for j in range(1, k))) / k
    return [l[k] * factorial(k) for k in range(K + 1)]

def run(n, L, pair=True):
    P, S = states(n, L)
    U = np.array([sum(0 for _ in ()) or __import__("functools").reduce(lambda x, y: x | y, s) for s in S], dtype=np.uint64)
    def pcnt(a):
        a = a.copy(); c = np.zeros(a.shape, dtype=np.int64)
        while a.any(): c += (a & np.uint64(1)).astype(np.int64); a >>= np.uint64(1)
        return c
    # distribution of T over (A,B) in S x S, via distinct unions
    uq, inv = np.unique(U, return_counts=True)
    T = np.zeros((len(uq), len(uq)), dtype=np.int64)
    for i in range(len(uq)): T[i] = pcnt(uq & uq[i])
    cnt = {}
    for t in range(int(T.max()) + 1):
        cnt[t] = int((inv[:, None] * inv[None, :] * (T == t)).sum())
    tot = sum(cnt.values()); assert tot == len(S) ** 2
    dist = {t: Fr(c, tot) for t, c in cnt.items() if c}
    ET = sum(t * p for t, p in dist.items()); assert ET == Fr(n * L, 2) * Fr(L, n - 1)
    kap = flog_cumulants(dist, 4)
    print(f"n={n} L={L} |S|={len(S)} ET={float(ET):.5f} kappa2={float(kap[2]):.3e} kappa3={float(kap[3]):.3e} kappa4={float(kap[4]):.3e}")
    for k in (3, 4):
        print(f"   kappa_{k}/(L^{k+1}/n^{k-1}) = {float(kap[k]) / (L ** (k + 1) / n ** (k - 1)):.4f}")
    if not pair: return kap
    # heat-bath pair on F2=B: pick i uniform in [L], resample B_i uniform among PMs disjoint from B_{-i}.
    idx = {s: j for j, s in enumerate(S)}
    Uidx = {u: j for j, u in enumerate(uq)}
    trans = []  # per B: list of (B', prob)
    for s in S:
        d = {}
        for i in range(L):
            rest = 0
            for j, m in enumerate(s):
                if j != i: rest |= m
            opts = [m for m in P if m & rest == 0]
            for m in opts:
                s2 = s[:i] + (m,) + s[i + 1:]
                d[s2] = d.get(s2, 0) + Fr(1, L * len(opts))
        assert sum(d.values()) == 1
        trans.append(d)
    Ug = [int(np.bitwise_or.reduce(np.array(s, dtype=np.uint64))) for s in S]
    Tof = lambda a, b: pc(a & b)
    # Fix a few A's (all A if small) and check E[(T'-T)(x^T+x^T')] = 0 and exchangeability of (T,T') for x=3
    As = range(len(S)) if len(S) <= 400 else range(0, len(S), max(1, len(S) // 150))
    bad = 0; reg = []
    for ia in As:
        a = Ug[ia]
        for ib, s in enumerate(S):
            pass
    # Joint law of (T,T') over all (A,B,B'), accumulated exactly with counts per distinct (A-union, B, B')
    jl = {}
    wA = {}
    for ia in range(len(S)): wA[Ug[ia]] = wA.get(Ug[ia], 0) + 1
    for a, wa in wA.items():
        for ib, d in enumerate(trans):
            tb = Tof(a, Ug[ib])
            for s2, p in d.items():
                key = (tb, Tof(a, Ug[idx[s2]]))
                jl[key] = jl.get(key, 0) + wa * p
    z = Fr(len(S) ** 2)
    jl = {k: v / z for k, v in jl.items()}
    assert sum(jl.values()) == 1
    assert all(jl.get((b, a), 0) == v for (a, b), v in jl.items()), "pair not exchangeable"
    for x in (Fr(2), Fr(3), Fr(-1, 2)):
        assert sum(v * (b - a) * (x ** a + x ** b) for (a, b), v in jl.items()) == 0
    # Stein regression E[T'-T|T-state]: lambda and remainder R = E[T'-T|A,B] + lam (T-ET)
    m2 = sum(v * (b - a) ** 2 for (a, b), v in jl.items())
    lam = m2 / 2 / kap[2] if False else None
    varT = sum(p * (t - ET) ** 2 for t, p in dist.items())
    lam = m2 / (2 * varT)
    # E[(T'-T)|T=t] (only T-measurable part; full (A,B)-regression remainder needs the state, see note)
    print(f"   pair exchangeable OK; E(T'-T)^2={float(m2):.4e} VarT={float(varT):.4e} lambda={float(lam):.4e}")
    g = {}
    pt = {}
    for (a, b), v in jl.items():
        g[a] = g.get(a, 0) + v * (b - a); pt[a] = pt.get(a, 0) + v
    resid = sum(pt[t] * (g[t] / pt[t] + lam * (t - ET)) ** 2 for t in pt)
    print(f"   Var of T-regression remainder / VarT^2 * ... : E[R_T^2]={float(resid):.3e}  (lam*sd={float(lam)*float(varT)**.5:.3e})")
    return kap

if __name__ == "__main__":
    # L=1: kappa_k = cumulants of 1/(2 Beta((n+1)/2,1/2)) check at the level of the exact value of E T
    for n, L in [(6, 1), (8, 1), (6, 2), (8, 2), (6, 3), (8, 3), (10, 1)]:
        run(n, L, pair=(n, L) in [(6, 1), (8, 1), (6, 2), (6, 3)])
    print("r120 asserts passed")

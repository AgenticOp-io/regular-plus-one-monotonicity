# r67c: exact counts N(n,D; specials S with degrees ds, forbidden pairs Fb inside S), all n-k other vertices of degree D.
# Used for (1) the per-step edge marginals of the cycle chain vs the second-order formula of r67c sec 3,
#          (2) E C_k exactly vs (D-1)^k/(2k) (1 + f1(k)/n).
# usage: python r67c_exact.py K D1,D2,.. n1 n2 ...
import sys, math, itertools
from fractions import Fraction as Fr
from functools import lru_cache

@lru_cache(None)
def g(h):  # number of simple graphs with residual-degree histogram h (h[j] = #vertices of residual j)
    top = max((j for j, c in enumerate(h) if c), default=0)
    if top == 0: return 1
    h = list(h); h[top] -= 1
    return spread(tuple(h), top, g)

def spread(h, r, cont):
    # one vertex with residual r picks r distinct partners among h (residual>=1); cont(new_hist)
    out = 0
    def rec(j, left, cur, w):
        nonlocal out
        if left == 0: out += w * cont(tuple(cur)); return
        if j < 1: return
        c = h[j]
        for t in range(min(c, left) + 1):
            cur2 = list(cur); cur2[j] -= t; cur2[j - 1] += t
            rec(j - 1, left - t, cur2, w * math.comb(c, t))
    rec(len(h) - 1, r, list(h), 1)
    return out

def N(n, D, ds, Fb=()):
    k = len(ds); Fb = {frozenset(e) for e in Fb}
    pairs = [p for p in itertools.combinations(range(k), 2) if frozenset(p) not in Fb]
    tot = 0
    for m in range(len(pairs) + 1):
        for H in itertools.combinations(pairs, m):
            r = list(ds)
            for a, b in H: r[a] -= 1; r[b] -= 1
            if min(r, default=0) < 0: continue
            h0 = [0] * (D + 1); h0[D] = n - k
            @lru_cache(None)
            def sp(i, h):
                if i == k: return g(h)
                return spread(h, r[i], lambda hh: sp(i + 1, hh))
            tot += sp(0, tuple(h0))
    return tot

def bracket(D, ds, Fb, u, v):
    # second-order formula: p_uv = d_u d_v/(nD) (1 + [D + A - a_u - a_v - a_u a_v + Phi_u + Phi_v]/(nD) + O((k+D)/n^2))
    a = [D - x for x in ds]; A = sum(a)
    Phi = lambda x: sum(ds[next(iter(e - {x}))] for e in map(frozenset, Fb) if x in e)
    return D + A - a[u] - a[v] - a[u] * a[v] + Phi(u) + Phi(v)

def f1(k, D): return Fr(k * (D * (5 - k) + 2 * k - 8), 2 * D)

if __name__ == "__main__":
    k = int(sys.argv[1])
    for D in map(int, sys.argv[2].split(',')):
        for n in map(int, sys.argv[3:]):
            if n * D % 2 or n < D + k + 2: continue
            cyc = [(i, (i + 1) % k) for i in range(k)]
            ds = [D] * k; Fb = []; Nprev = N(n, D, ds); N0 = Nprev
            steps = []
            for (u, v) in cyc:
                br = bracket(D, ds, Fb, u, v); pth = Fr(ds[u] * ds[v], n * D) * (1 + Fr(br, n * D))
                ds[u] -= 1; ds[v] -= 1; Fb.append((u, v)); Nj = N(n, D, ds, Fb)
                p = Fr(Nj, Nprev); Nprev = Nj
                steps.append(float(p / pth - 1) * n * n / (k + D))
            PC = Fr(Nprev, N0); EC = PC * math.perm(n, k) / (2 * k)
            main = Fr((D - 1) ** k, 2 * k)
            c2 = float(EC / main - 1 - f1(k, D) / n) * n * n
            print(f"k={k} D={D} n={n}  EC_k={float(EC):.6f}  n^2*(EC/main-1-f1/n)={c2:.3f}  "
                  f"step (p/p_th-1)n^2/(k+D): " + " ".join(f"{s:+.3f}" for s in steps), flush=True)

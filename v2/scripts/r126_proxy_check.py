"""r126: exact E x^T for L=2 (r90 definition: F1,F2 iid union of an ordered pair of disjoint PMs of K_n, T=|F1 cap F2|)
at n far beyond brute force, compared with the configuration-model proxy f_CM (r98/r121).
Method: f(1+u)=sum_S u^|S| p(S)^2, p(S)=N(S)/Ntot, N(S)=#ordered disjoint PM pairs with S in M1 u M2.
Ordered pairs <-> (2-factor with even cycles, 2 colourings per cycle).  S (max deg<=2, even cycles) has m path comps
(isolated vertices incl.) and c cycles; N(S)=2^c 2^{#nontrivial paths} H, H = #permutations of the m path comps whose every
cycle has even total vertex count and >=4 vertices (comps strung end to end).  |S| = n-m.  Counting S by (i,e,a,b,c) via
exponential formula.  L=1 needs no check: f_CM is the exact pgf there (r121).
Run: python -I v2/scripts/r126_proxy_check.py [full]"""
import sys, os, math, itertools, time
from fractions import Fraction as Fr
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r121_zero_scaling import fcm, nearest_zero
import mpmath as mp

def Hperm(nmax):
    """H[(i,e,a,b)] for i+2e+3a+4b<=nmax. types: i isolated(V=1), e single edge(V=2), a path V odd>=3, b path V even>=4."""
    odd = lambda p, q, r, s: (p + r) % 2 == 0
    def valid(p, q, r, s): return odd(p, q, r, s) and (p, q, r, s) not in [(0, 1, 0, 0), (2, 0, 0, 0)] and p + q + r + s > 0
    from functools import lru_cache
    @lru_cache(None)
    def H(i, e, a, b):
        if i + e + a + b == 0: return 1
        cnt = [i, e, a, b]; t = next(j for j in range(4) if cnt[j]); tot = 0
        # cycle containing one fixed item of type t; choose rest from pool
        rng = [range(cnt[j] + 1) if j != t else range(cnt[j]) for j in range(4)]
        for rest in itertools.product(*rng):
            c = list(rest); c[t] += 1
            if not valid(*c): continue
            ways = math.factorial(sum(c) - 1)
            for j in range(4): ways *= math.comb(cnt[j] - (1 if j == t else 0), rest[j])
            tot += ways * H(*[cnt[j] - c[j] for j in range(4)])
        return tot
    return H

def exact_f_L2(n):
    """exact coefficients [u^k] of f(1+u), k=0..n, as Fractions (n even)."""
    H = Hperm(n)
    # counts of S by (i,e,a,b,c): n! [z^n] prod_types exp(...)  -- DP over z-degree
    st = {(0, 0, 0, 0, 0, 0): Fr(1)}   # (deg,i,e,a,b,c)
    def fold(st, typ, one):  # one[v]=egf coeff of a single comp of V=v ; multiply by exp(X*one)
        new = defaultdict(Fr)
        for (d, *cs), w in st.items():
            # add k comps of this type: coefficient (one)^k/k!  (k comps, total vertices tot)
            powk = {0: Fr(1)}; k = 0
            while True:
                for v, ww in powk.items():
                    if d + v <= n:
                        key = list(cs); key[typ] += k; new[(d + v, *key)] += w * ww / math.factorial(k)
                k += 1; nxt = defaultdict(Fr)
                for v, ww in powk.items():
                    for v2, c2 in one.items():
                        if d + v + v2 <= n: nxt[v + v2] += ww * c2
                powk = nxt
                if not powk: break
        return new
    st = fold(st, 0, {1: Fr(1)})
    st = fold(st, 1, {2: Fr(1, 2)})
    st = fold(st, 2, {v: Fr(1, 2) for v in range(3, n + 1, 2)})
    st = fold(st, 3, {v: Fr(1, 2) for v in range(4, n + 1, 2)})
    st = fold(st, 4, {v: Fr(1, 2 * v) for v in range(4, n + 1, 2)})
    Ntot = H(n, 0, 0, 0)
    out = defaultdict(Fr)
    for (d, i, e, a, b, c), w in st.items():
        if d != n: continue
        cntS = w * math.factorial(n); m = i + e + a + b
        NS = 2 ** c * 2 ** (e + a + b) * H(i, e, a, b)
        out[n - m] += cntS * Fr(NS, Ntot) ** 2
    return [out[k] for k in range(n + 1)], Ntot

def pms(n):
    def rec(rest):
        if not rest: yield []; return
        a = rest[0]
        for b in rest[1:]:
            for m in rec([x for x in rest if x not in (a, b)]): yield [(a, b)] + m
    return list(rec(list(range(n))))

def brute_f(n, L):
    E = {e: i for i, e in enumerate(itertools.combinations(range(n), 2))}
    M = [sum(1 << E[e] for e in m) for m in pms(n)]; cnt = Counter()
    def rec(k, used):
        if k == L: cnt[used] += 1; return
        for m in M:
            if not m & used: rec(k + 1, used | m)
    rec(0, 0); tot = sum(cnt.values()); p = Counter()
    for a, w in cnt.items():
        bits = [i for i in range(a.bit_length()) if a >> i & 1]
        for r_ in range(len(bits) + 1):
            for S in itertools.combinations(bits, r_): p[sum(1 << i for i in S)] += w
    out = Counter()
    for S, w in p.items(): out[bin(S).count('1')] += Fr(w, tot) ** 2
    return [out[k] for k in range(max(out) + 1)], tot

def trim(c):
    while c and c[-1] == 0: c = c[:-1]
    return c

if __name__ == '__main__':
    # 1. validate the exact L=2 formula against brute force (exact equality of all coefficients)
    for n in [4, 6, 8]:
        ex, Nt = exact_f_L2(n); br, Nb = brute_f(n, 2)
        assert Nt == Nb and trim(ex) == trim(br), n
        assert ex[0] == 1   # f(1) = 1
    print('exact L=2 formula == brute force at n=4,6,8')
    full = len(sys.argv) > 1 and sys.argv[1] == 'full'
    ns = [4, 6, 8, 10, 12, 16, 20, 24, 28, 32, 40, 48] if full else [8, 10, 12, 16, 20, 24]
    res = {}
    for n in ns:
        t = time.time(); ex, _ = exact_f_L2(n); ex = trim(ex); cm = fcm(n, 2)
        # coefficients: relative error of u^k coefficients, k<=6
        errs = [float(abs(ex[k] / cm[k] - 1)) for k in range(1, 7) if k < len(ex) and k < len(cm)]
        rho_e, arg_e = nearest_zero(ex); rho_c, arg_c = nearest_zero(cm)
        res[n] = (float(rho_e), float(rho_c))
        print(f"L=2 n={n:3d} deg exact/CM={len(ex)-1}/{len(cm)-1} max relerr c1..c6={max(errs):.3f} c1:{errs[0]:.4f} c2:{errs[1]:.4f} "
              f"rho_exact={float(rho_e):.3f} (arg {float(arg_e):.2f}) rho_CM={float(rho_c):.3f}  ratio={float(rho_e/rho_c):.3f}  "
              f"rho_exact*L/n={float(rho_e)*2/n:.3f} ({time.time()-t:.0f}s)", flush=True)
    for n, (re_, rc) in res.items():
        assert 0.7 < re_ / rc < 1.4, n
    print('PASS')

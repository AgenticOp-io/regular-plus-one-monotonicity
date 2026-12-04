"""r121: nearest zero of f_CM(1+u)=sum_k u^k c_k^2 W_k (r98 configuration-model proxy for E x^T) at larger n,
several L; decides rho ~ n/L vs n/L^2.  MC of T cannot see the zero (see notes); this is exact for the proxy.
Run: python -I v2/scripts/r121_zero_scaling.py [quick]"""
import sys, math, itertools, time
from fractions import Fraction as Fr
from collections import defaultdict, Counter
import mpmath as mp
mp.mp.dps = 50

def ff(L, d): return math.perm(L, d) if d <= L else 0

def W_dp(n, L):
    """W_k = sum_{|S|=k, maxdeg<=L} prod_v ((L)_{d_v})^2; DP over counts of vertices per current degree."""
    st = {(1,) + (0,) * L: {0: 1}}
    for _ in range(1, n):
        new = defaultdict(lambda: defaultdict(int))
        for c, poly in st.items():
            def rec(j, c2, ways, a_tot):
                if j > L:
                    nc = list(c2); nc[a_tot] += 1
                    t = new[tuple(nc)]
                    for k, w in poly.items(): t[k + a_tot] += w * ways
                    return
                for a in range(0, c[j] + 1):
                    if a_tot + a > L or (a and j + 1 > L): break
                    c3 = list(c2); c3[j] -= a
                    if a: c3[j + 1] += a
                    rec(j + 1, c3, ways * math.comb(c[j], a), a_tot + a)
            rec(0, list(c), 1, 0)
        st = new
    W = defaultdict(int)
    for c, poly in st.items():
        wt = 1
        for d in range(L + 1): wt *= ff(L, d) ** (2 * c[d])
        for k, w in poly.items(): W[k] += w * wt
    return [W[k] for k in range(max(W) + 1)]

def W_brute(n, L):
    E = list(itertools.combinations(range(n), 2)); W = Counter()
    for mask in range(1 << len(E)):
        deg = [0] * n; k = 0
        for i, (a, b) in enumerate(E):
            if mask >> i & 1: deg[a] += 1; deg[b] += 1; k += 1
        if max(deg) <= L:
            wt = 1
            for d in deg: wt *= ff(L, d) ** 2
            W[k] += wt
    return [W[k] for k in range(max(W) + 1)]

def fcm(n, L):
    W = W_dp(n, L); N = n * L; out = []; c = Fr(1)
    for k in range(len(W)):
        out.append(Fr(W[k]) * c * c); c /= (N - 1 - 2 * k) if N - 1 - 2 * k else 1
    return out

def nearest_zero(c):
    r = mp.polyroots([mp.mpf(x.numerator) / x.denominator for x in c[::-1]], maxsteps=5000, extraprec=600)
    z = min(r, key=abs); return abs(z), mp.arg(z)

if __name__ == '__main__':
    for n, L in [(4, 2), (5, 2), (5, 3), (6, 2)]: assert W_dp(n, L) == W_brute(n, L)
    # L=1: f_CM is the exact pgf of |M cap M'|; nearest zero known to be ~0.28n (r90)
    f1 = fcm(10, 1); assert f1[0] == 1 and len(f1) == 6
    f = fcm(6, 2); assert f[0] == 1 and len(f) == 7  # sanity: polynomial of degree nL/2
    full = len(sys.argv) > 1 and sys.argv[1] == 'full'   # full grid ~15 min; default ~1 min
    grid = {1: [8, 16, 32, 64], 2: [8, 16, 24, 32], 3: [8, 16, 24], 4: [8, 16]}
    if full: grid = {1: [8, 16, 32, 64], 2: [8, 16, 24, 32, 48], 3: [8, 16, 24, 32], 4: [8, 16, 24], 5: [10, 16, 24], 6: [12, 18]}
    res = {}
    for L, ns in grid.items():
        for n in ns:
            t = time.time(); rho, arg = nearest_zero(fcm(n, L)); res[(n, L)] = float(rho)
            print(f"L={L} n={n:3d} rho={res[(n,L)]:8.3f} rho*L/n={res[(n,L)]*L/n:.3f} rho*L^2/n={res[(n,L)]*L*L/n:.3f} arg={float(arg):.2f} ({time.time()-t:.0f}s)", flush=True)
    # asserts: n/L scaling holds on the data (rho*L/n bounded away from 0, flat in n), n/L^2 would make rho*L^2/n flat instead
    for (n, L), r in res.items():
        assert 0.25 < r * L / n < 0.6, (n, L)
    assert res[(32, 2)] * 2 / 32 > 0.4 and res[(24, 3)] * 3 / 24 > 0.4   # no decay with n at L=2,3
    assert res[(16, 4)] * 16 / 16 > 1.5 * res[(16, 2)] * 4 / 16 and res[(16, 4)] * 4 / 16 > 0.37   # rho L^2/n grows with L: not n/L^2
    print('PASS')

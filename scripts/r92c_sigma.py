"""r92c: checks for v2/notes/r92_zr.md section 6.
A. sigma-relabelling bounds on E_sigma C(T,k) for fixed L-regular (F,H) (exact, n=8, all 40320 permutations).
B. L=1 zero-free disc |u|<=n/10: the explicit inequality for n>=n0, exact zeros (mpmath) below n0.
C. Theorem Z_log: the explicit radius R(n,L) from the section-6.3 conditions, and the r90 gap-4 tail bound.
D. Configuration-model main part g(u)=sum_{S:Delta<=L} u^|S| prod_v ((L)_{d_v})^2: real-rootedness (n=6,7).
Run: python -I scripts/r92c_sigma.py  (~1-2 min)."""
import itertools, math, random, sys, os
from fractions import Fraction as Fr
import numpy as np, mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r92b_kp import nu, edge_index, mayer_coeffs

def ff(x, k): return math.prod(range(x, x - k, -1))  # falling factorial (x)_k

def comps(S):
    """(#vertices, #components) of an edge list."""
    par = {}
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in S:
        par.setdefault(a, a); par.setdefault(b, b); par[f(a)] = f(b)
    return len(par), len({f(x) for x in par})

def is_matching(S): return len({x for e in S for x in e}) == 2 * len(S)

# ---------------- A ----------------
def partA():
    n = 8
    for L in (2, 3):
        Ei = edge_index(n); Elist = list(Ei)
        keys = list(nu(n, L)); random.seed(5)
        for _ in range(3):
            Fm, Hm = random.sample(keys, 2)
            F = [Elist[i] for i in range(len(Elist)) if Fm >> i & 1]
            Hs = {Elist[i] for i in range(len(Elist)) if Hm >> i & 1}
            m = len(F); assert m == n * L // 2
            law = [0] * (m + 1)
            for p in itertools.permutations(range(n)):
                law[sum((min(p[a], p[b]), max(p[a], p[b])) in Hs for a, b in F)] += 1
            N = math.factorial(n)
            EC = [Fr(sum(law[t] * math.comb(t, k) for t in range(m + 1)), N) for k in range(m + 1)]
            mk = lambda G, k: sum(1 for S in itertools.combinations(G, k) if is_matching(S))
            for k in range(m + 1):
                Mk = Fr(mk(F, k) * mk(list(Hs), k) * 2 ** k * math.factorial(k), ff(n, 2 * k)) if 2 * k <= n else 0
                up = Fr(0)
                for S in itertools.combinations(F, k):
                    v, c = comps(S); up += Fr(n ** c * L ** (v - c), ff(n, v))
                assert Mk <= EC[k] <= up, (L, k)
                if 8 * k <= n:  # the section-6.2 lower bound in closed form
                    kap = Fr(m * m * 2, n * (n - 1)); Q = kap ** k / math.factorial(k)
                    assert EC[k] >= Q * math.prod(Fr(m - j * (2 * L - 1), m) ** 2 for j in range(k))
        print(f'A: n=8 L={L}: M_k <= E_sigma C(T,k) <= sum_S n^c L^(v-c)/(n)_v for all k, 3 random (F,H) pairs: OK')
    # sigma-average of the nu_L x nu_L law equals the Mayer sum (sanity: T = |sigma F cap H| in law)
    cm, _ = mayer_coeffs(nu(6, 2)); print('A: (6,2) E C(T,k) =', [str(x) for x in cm])

# ---------------- B ----------------
def L1_coeffs(n):
    m = n // 2
    return [mp.mpf(math.comb(m, k) ** 2 * 2 ** k * math.factorial(k)) / ff(n, 2 * k) for k in range(m + 1)]

def partB():
    # closed form = Beta mixture: E C(T,k) = E[(2S)^-k]/k!, S~Beta((n+1)/2,1/2)
    for n in (6, 8, 10):
        a = Fr(n + 1, 2)
        for k in range(n // 2 + 1):
            beta = math.prod(Fr(n - 2 * i, n - 2 * i - 1) for i in range(k)) / (2 ** k * math.factorial(k))
            assert beta == Fr(math.comb(n // 2, k) ** 2 * 2 ** k * math.factorial(k), ff(n, 2 * k))
    mp.mp.dps = 50
    def ok(n):
        a = mp.mpf(n + 1) / 2; m = n // 2; c = mp.mpf(n) / 10
        if a - 1 - c <= 0: return False
        E1 = c * mp.sqrt(a) / (2 * (a - 1 - c) ** 1.5)
        E2 = mp.exp((m + 1) * mp.log(c) + c - mp.loggamma(m + 2))
        E3 = 1.6 * mp.sqrt(a) * 2 ** (-a) * mp.exp(c)
        main = 1 - 2 ** (-a) - E1
        return main > 0 and mp.exp(-c / 2) * main > E2 + E3
    bad = [n for n in range(4, 20001, 2) if not ok(n)]
    n0 = max(bad) + 2
    print(f'B: L=1 inequality holds for all even n in [{n0}, 20000]; fails for n in {bad[:3]}..{bad[-1]}')
    # exponents per n of the three terms (asymptotic check): -0.05, -0.2047, -0.2466
    assert 1.5 * 0.1 + 0.5 * math.log(0.2 * math.e) < 0 and 0.15 - 0.5 * math.log(2) < 0
    worst = 9
    for n in range(4, n0, 2):
        r = min(abs(z) for z in mp.polyroots(L1_coeffs(n)[::-1], maxsteps=400, extraprec=400))
        worst = min(worst, r / n); assert r > n / 10, n
    print(f'B: exact zeros n<{n0}: min rho/n = {float(worst):.4f} > 0.1')

# ---------------- C ----------------
def radius(logn, L):
    n = mp.e ** logn; kap = n * L * L / (2 * (n - 1)); LamD = L * (L + 1) / 2 * logn + L * (L - 1)
    def good(R):
        a = mp.e * R * L * L / 2; lam = R * kap
        K = int(mp.ceil(max(mp.e ** 2 * a, LamD + lam + mp.log(8))))
        if 8 * K > n or mp.e * L * L * (1 + 2 * K / mpf(L * L)) ** (L / 2.) / n > 0.5: return False
        eta = 4 * K * K / n + 2 * mp.e ** 2 * L ** 4 * (1 + 2 * K / mpf(L * L)) ** (1.5 * L) / n
        return (mp.expm1(eta) + 8 * K * K / n) * mp.exp(2 * lam) < 0.5
    lo, hi = mpf(0), mpf(logn)
    if not good(mpf('1e-9')): return 0
    for _ in range(80):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if good(mid) else (lo, mid)
    return lo

mpf = mp.mpf
def partC():
    mp.mp.dps = 30
    print('C: Theorem Z_log radius R (|u|<=R zero-free), need R >> L+(L^2 log n)^(1/3); tail bound at y-1=1')
    for L in (1, 2, 3):
        for e10 in (6, 20, 100, 1000, 10000):
            logn = e10 * mp.log(10); R = radius(logn, L)
            need = L + (L * L * logn) ** (mpf(1) / 3)
            LamD = L * (L + 1) / 2 * logn + L * (L - 1)
            tail = (mp.e * L * L / R ** 2 + 2 * LamD / R ** 3) / (1 - 1 / R) if R > 1 else mp.inf
            print(f'   L={L} n=1e{e10}: R={float(R):9.3f}  R*L^2/log n={float(R*L*L/logn):.3f}  '
                  f'L+(L^2 log n)^(1/3)={float(need):8.2f}  r90 tail bound={float(tail):.3g}')
            if e10 >= 100: assert R * L * L / logn > 0.4

# ---------------- D ----------------
def gpoly(n, L, cm_factor):
    E = list(itertools.combinations(range(n), 2)); ne = len(E)
    masks = np.arange(1 << ne, dtype=np.int64)
    deg = np.zeros((n, masks.size), dtype=np.int8)
    for i, (a, b) in enumerate(E):
        bit = ((masks >> i) & 1).astype(np.int8); deg[a] += bit; deg[b] += bit
    size = deg.sum(0) // 2; okm = (deg <= L).all(0)
    w = np.ones(masks.size, dtype=object)
    tab = [ff(L, d) ** 2 for d in range(L + 1)]
    coef = [Fr(0)] * (ne + 1)
    ds, ss = deg[:, okm].T, size[okm]
    cnt = {}
    for row, s in zip(map(tuple, ds), ss):
        key = (tuple(sorted(row)), int(s)); cnt[key] = cnt.get(key, 0) + 1
    for (row, s), c in cnt.items():
        x = Fr(c * math.prod(tab[d] for d in row))
        if cm_factor:
            x /= math.prod(n * L - 2 * j - 1 for j in range(s)) ** 2
        coef[s] += x
    while coef[-1] == 0: coef.pop()
    return coef

def partD():
    mp.mp.dps = 40
    for n, L in [(6, 2), (6, 3), (7, 2), (7, 3)]:
        out = []
        for cmf in (False, True):
            c = gpoly(n, L, cmf)
            z = mp.polyroots([mpf(x.numerator) / x.denominator for x in c[::-1]], maxsteps=400, extraprec=300)
            im = max(abs(mp.im(t)) / abs(t) for t in z); z0 = min(z, key=abs)
            r = abs(z0) * (1 if cmf else (n * L) ** 2)  # vertex part: rescale by 1/p_CM(e)^2 ~ (nL)^2
            if not cmf: assert im < 1e-20 and all(mp.re(t) < 0 for t in z), (n, L)
            out.append(f'{"with c_k^2" if cmf else "vertex part (real-rooted)"}: nearest zero rho={float(r):.3f}, '
                       f'rho*L/n={float(r)*L/n:.3f}, arg={float(mp.arg(z0)):+.3f}')
        print(f'D: n={n} L={L}: ' + '; '.join(out))
    # key polynomials sum_k C(n-1,k) ((L)_k)^2 x^k real-rooted (Schur-Malo), checked
    for n in (8, 50, 400):
        for L in (L for L in (2, 3, 5, 8) if L < n):
            z = mp.polyroots([mpf(math.comb(n - 1, k) * ff(L, k) ** 2) for k in range(L, -1, -1)],
                             maxsteps=1000, extraprec=400)
            assert max(abs(mp.im(t)) for t in z) < 1e-15
    print('D: key polynomials real-rooted (n=8,50,400; L=2,3,5,8)')

if __name__ == '__main__':
    partA(); partB(); partC(); partD()

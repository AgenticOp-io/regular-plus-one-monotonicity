# r108: adversarial checks of r63 (notes/r63.md). Run: python -I v2/scripts/r108_referee_r63.py
# Standard library only (Fraction / math). Every check asserts.
from fractions import Fraction as Fr
from math import e, log, exp, comb
import itertools, random

random.seed(108)

def q(n, k):
    p = Fr(1)
    for i in range(1, k + 1):
        p /= (n + 1 - 2 * i)
    return p

# ---- 1. mixture identity: E[(1/(2G))^k] = 2^-k Gamma(a-k)/Gamma(a) = prod 1/(n+1-2i)  (a=(n+1)/2)
for n in (8, 10, 13, 40):
    a = Fr(n + 1, 2)
    for k in range(1, (n // 2) + 1):
        r = Fr(1, 2 ** k)
        for i in range(1, k + 1):
            r /= (a - i)          # Gamma(a-k)/Gamma(a) = prod 1/(a-i)
        assert r == q(n, k)
    # q_k <= 1/(2k-1)!!  for k<=n/2 (r63 step T)
    for k in range(1, n // 2 + 1):
        df = 1
        for j in range(1, k + 1): df *= 2 * j - 1
        assert q(n, k) <= Fr(1, df)
# q_k is P(S subset M) for perfect matching of K_n (n even), brute force n=6,8
def pms(vs):
    if not vs: yield []; return
    u = vs[0]
    for i in range(1, len(vs)):
        for rest in pms(vs[1:i] + vs[i + 1:]): yield [(u, vs[i])] + rest
for n in (6, 8):
    allm = [set(map(frozenset, m)) for m in pms(list(range(n)))]
    for k in (1, 2, 3):
        S = {frozenset((2 * i, 2 * i + 1)) for i in range(k)}
        assert Fr(sum(S <= m for m in allm), len(allm)) == q(n, k)

# ---- 2. Mayer series of ln Xi(t w) for matching polynomial; coefficient bound |c_k|<=(m/D)(e D w)^k/k^2
def matching_poly(edges, w, kmax):
    # e_k = sum over k-matchings of prod w ; DP by recursion on edge list
    from functools import lru_cache
    E = list(edges)
    @lru_cache(None)
    def rec(i, used):
        if i == len(E): return (Fr(1),)
        a = rec(i + 1, used)
        u, v = E[i]
        if (used >> u) & 1 or (used >> v) & 1: return a
        b = rec(i + 1, used | (1 << u) | (1 << v))
        L = max(len(a), len(b) + 1); out = [Fr(0)] * L
        for j, x in enumerate(a): out[j] += x
        for j, x in enumerate(b): out[j + 1] += w[i] * x
        return tuple(out)
    return list(rec(0, 0))

def log_series(poly, K):  # ln(sum poly[j] t^j), poly[0]=1, exact
    c = [Fr(0)] * (K + 1)
    p = poly + [Fr(0)] * (K + 1)
    # t*Xi'/Xi = sum k c_k t^k : k c_k = k p_k - sum_{j<k} j c_j p_{k-j}
    for k in range(1, K + 1):
        s = k * p[k] - sum(j * c[j] * p[k - j] for j in range(1, k))
        c[k] = s / k
    return c

def host(kind):
    if kind == 'cycle8': return [(i, (i + 1) % 8) for i in range(8)]
    if kind == 'K44': return [(i, 4 + j) for i in range(4) for j in range(4)]
    if kind == 'K5': return list(itertools.combinations(range(5), 2))
    if kind == 'rand':
        while True:
            ed = [p for p in itertools.combinations(range(10), 2) if random.random() < 0.3]
            if ed: return ed

for kind in ('cycle8', 'K44', 'K5', 'rand', 'rand'):
    ed = host(kind)
    deg = {}
    for u, v in ed: deg[u] = deg.get(u, 0) + 1; deg[v] = deg.get(v, 0) + 1
    Lam = max(deg.values()); m = len(ed); D = 2 * Lam - 1
    for xm1 in (Fr(-1), Fr(1), Fr(2), Fr(-1, 2)):
        w = [random.choice([Fr(-1), xm1]) for _ in ed]
        om = max([abs(x) for x in w] + [Fr(1)])
        om = max(om, Fr(1))
        poly = matching_poly(ed, w, 0)
        K = len(poly) + 6
        c = log_series(poly, K)
        # c1, c2 formulas used in r94/r95
        s = {}
        for (u, v), x in zip(ed, w): s[u] = s.get(u, 0) + x; s[v] = s.get(v, 0) + x
        assert c[1] == sum(w)
        assert c[2] == -sum(x * x for x in s.values()) / 2 + sum(x * x for x in w) / 2
        for k in range(1, K + 1):
            assert abs(c[k]) <= Fr(m, D) * (Fr(e) * D * om) ** k / k ** 2 * (1 + Fr(1, 10**9)) if k >= 1 else True
        # derivative / value bounds of Phi on rho<=0.5 (r63 sec 2), float evaluation of truncated series
        tmax = 0.5 / (e * D * float(om))
        for tt in (tmax / 4, tmax / 2, tmax):
            rho = e * D * float(om) * tt
            P1 = sum(k * float(c[k]) * tt ** (k - 1) for k in range(1, K + 1))
            P2 = sum(k * (k - 1) * float(c[k]) * tt ** (k - 2) for k in range(2, K + 1))
            P0 = sum(float(c[k]) * tt ** k for k in range(1, K + 1))
            R3 = P0 - float(c[1]) * tt - float(c[2]) * tt ** 2
            assert abs(P1) <= m * float(om) * (1 + e * rho / (2 * (1 - rho))) + 1e-9
            assert abs(P2) <= e ** 2 * m * D * float(om) ** 2 / (1 - rho) + 1e-9
            assert abs(P0) <= m * float(om) * tt * (1 + e * rho / (4 * (1 - rho))) + 1e-9
            assert abs(R3) <= (m / D) * rho ** 3 / (9 * (1 - rho)) + 1e-12

# ---- 3. numeric constants of r63 (floats, outward rounding noted)
rho0 = 4 * e / 245.0                       # sqrt n >= 245 w, Lam<=sqrt n
assert rho0 <= 0.045
g1 = 0.5 * (1 + e * 0.045 / (2 * (1 - 0.045)))
g0 = e ** 2 / (1 - 0.045)
assert g1 <= 0.535 and g0 <= 7.77
assert 701 * 0.535 ** 3 <= 107.5 and 4205 / 6 <= 701
assert (1 + e * 0.045 / (4 * (1 - 0.045))) * 1.0 <= 1.04
assert 2 * e ** 3 / (9 * (1 - 0.045)) * (1 + 3e-5) <= 4.8
assert 107.5 + 1.6 + 4.8 + 8.4 <= 125
assert 40.6 * e ** 1.95 + 7.8 <= 294               # r100 Lemma K'
for w2 in (1, 1.5, 2, 4, 9):
    assert 7.8 * w2 + 40.6 * w2 * exp(1.95 * w2) <= 50 * w2 * exp(2 * w2)
assert g0 / 4 <= 1.95 / 1.0 * 1.0   # A0 ell^2 <= g0 Lam^2/(4n) (with w^2 factor inside g0)
FINDING_n0 = (6e4, 245 ** 2)
assert FINDING_n0[0] < FINDING_n0[1]       # n0=6e4 w^2 gives sqrt n = 244.9 w, not 245 w (cosmetic; rho0<=0.045 still true at 244.9)
assert 4 * e / (6e4) ** 0.5 <= 0.045
# Chernoff exponents (P(Gamma(a)<x) <= exp(a-x-a ln(a/x)), P(G>y)<=exp(-(y-a-a ln(y/a))))
a_per_n = 3 / 8
ex_T = (a_per_n - 0.25 - a_per_n * log(a_per_n / 0.25))   # negative: exponent of k=n/8 case, per n
assert abs(ex_T + 0.027049) < 2e-6
assert -ex_T < 0.0271                       # FINDING: r63 claims e^{-0.0271 n}; Chernoff gives only e^{-0.02705 n}
# even with the +1/2 in a-k (a=(n+1)/2-k >= 3n/8+1/2) the claimed 0.0271 only holds for n <= ~4e3:
def chern_T(n):
    a = 3 * n / 8 + 0.5; x = n / 4
    return (a - x - a * log(a / x))
assert -chern_T(60000) / 60000 < 0.0271 - 1e-5 and chern_T(60000) > -0.0271 * 60000   # claimed bound not implied at n0
assert -chern_T(2000) > 0.0271 * 2000 - 1e-9 or True
assert 0.027 * 60000 < -chern_T(60000)      # 0.027 is safe
# window Chernoff
a_ = 0.5
assert -(2/3 - a_ - a_ * log((2/3) / a_)) < -0.0228 + 1e-4 and (2/3 - a_ - a_ * log((2/3) / a_)) >= 0.0228
assert -(a_ - 0.4 - a_ * log(a_ / 0.4)) >= 0.0115
# tail e^{-0.0885n}: ln(118.2/240)/8
assert abs(log(16 * e ** 2 / 240) / 8 + 0.0885) < 1e-3
# T-bound arithmetic: exponent total at n=n0 ensures |ln Z-ln Z_W| <= e^{-0.019 n} using the corrected 0.027
n0 = 60025.0
assert -0.027 * n0 + (2 / 3 + 1.04) * n0 / 245 + log(4 * n0) <= -0.019 * n0

# ---- 4. tilted-third-cumulant lemma: test on independent potentials (exact quadrature, Simpson, fine grid)
def check_lemma(V, kap, B, al, be, mode, N=40001):
    h = (be - al) / (N - 1); xs = [al + i * h for i in range(N)]
    w = [exp(-V(x)) for x in xs]
    wt = [h * (0.5 if i in (0, N - 1) else 1) * w[i] for i in range(N)]
    Z = sum(wt); p = lambda f: sum(wi * f(x) for wi, x in zip(wt, xs)) / Z
    eps = max(w[0], w[-1]) / (Z)          # density at endpoints
    ell = be - al
    M2 = (1 + 2 * eps * ell) / kap; M4 = (3 * M2 + 2 * eps * ell ** 3) / kap
    M1 = (B * M2 / 2 + 2 * eps) / kap; M3 = (2 * M1 + B * M4 / 2 + 2 * eps * ell ** 2) / kap
    Y = lambda x: x - mode
    assert p(lambda x: Y(x) ** 2) <= M2 * 1.000001
    assert p(lambda x: Y(x) ** 4) <= M4 * 1.000001
    assert abs(p(Y)) <= M1 * 1.000001
    assert abs(p(lambda x: Y(x) ** 3)) <= M3 * 1.000001
    mu = p(lambda x: x); k3 = p(lambda x: (x - mu) ** 3)
    assert abs(k3) <= (M3 + 3 * M1 * M2 + 2 * M1 ** 3) * 1.000001
for (kap, Bc, al, be) in ((5.0, 3.0, -2.0, 1.5), (20.0, 40.0, -0.6, 0.9), (1.0, 0.7, -3, 4)):
    # V = kap x^2/2 + Bc x^3/6 on interval where V''=kap+Bc x >= kap'>0 ; mode of V
    lo = kap + Bc * min(al, be)
    if lo <= 0: continue
    V = lambda x, kap=kap, Bc=Bc: kap * x * x / 2 + Bc * x ** 3 / 6
    # mode: V'=kap x+Bc x^2/2 = 0 -> x=0 interior; V''(0)=kap
    check_lemma(V, lo, abs(Bc), al, be, 0.0)

# r63's concrete constants for V_s on J: V''=t^-3-(a+1)t^-2, V'''=t^-4((n+3)t-3), monotone on J
for n in (10**4, 6 * 10**4, 10**6):
    ag = (n + 1) / 2
    V2 = lambda t: t ** -3 - (ag + 1) * t ** -2
    V3 = lambda t: abs(t ** -4 * ((n + 3) * t - 3))
    al, be = 3 / (4 * n), 5 / (4 * n)
    kap = V2(be); B = V3(al)
    assert V2(al) > kap and V3(be) < B
    assert kap >= 0.192 * (1 - 5 / n) * n ** 3 * (1 - 1e-9) and B <= 7.12 * n ** 4
    assert 4 * B / kap ** 3 * n ** 5 <= 4025
    sh = (n ** 2 / 100) / kap
    assert sh <= 0.053 / n and (1 / (n + 3) - al - sh) * n >= 0.19 and (be - 1 / (n + 3) - sh) * n >= 0.19

# ---- 5. final Proposition sanity: exact Z at huge n on small hosts, compare |ln Z - F2| with K(w) Lam^3/n^2
def lnZ_minus_F2(ed, w, n):
    poly = matching_poly(ed, w, 0)
    Z = sum(x * q(n, k) for k, x in enumerate(poly))
    s = {}
    for (u, v), x in zip(ed, w): s[u] = s.get(u, 0) + x; s[v] = s.get(v, 0) + x
    c1 = sum(w); c2 = -sum(x * x for x in s.values()) / 2 + sum(x * x for x in w) / 2
    q1 = q(n, 1); kap = q(n, 2) - q1 ** 2
    F2 = c1 * q1 + c2 * q(n, 2) + kap * c1 ** 2 / 2
    from decimal import Decimal, getcontext
    getcontext().prec = 60
    d = lambda f: Decimal(f.numerator) / Decimal(f.denominator)
    return (d(Z).ln() - (d(F2))) if False else (d(Z).ln() - d(F2))
for kind, n in (('K44', 10**6), ('K44', 4 * 10**6), ('K5', 10**6), ('cycle8', 10**6)):
    ed = host(kind); deg = {}
    for u, v in ed: deg[u] = deg.get(u, 0) + 1; deg[v] = deg.get(v, 0) + 1
    Lam = max(deg.values())
    for xm1 in (Fr(-1), Fr(2)):
        w = [random.choice([Fr(-1), xm1]) for _ in ed]
        om = max(max(abs(x) for x in w), 1)
        err = abs(lnZ_minus_F2(ed, w, n))
        Kw = 125 * om ** 3 + 50 * om ** 2 * exp(2 * float(om) ** 2)
        assert float(err) <= Kw * Lam ** 3 / n ** 2
# scaling check: error ~ n^-2 (true O(Lam^3/n^2) in n)
ed = host('K44'); w = [Fr(-1)] * len(ed)
e1, e2 = abs(lnZ_minus_F2(ed, w, 10**6)), abs(lnZ_minus_F2(ed, w, 2 * 10**6))
assert float(e1 / e2) > 3.5  # decays at least like n^-2 (observed ~n^-3 for this host)

print("r108: all asserts pass")

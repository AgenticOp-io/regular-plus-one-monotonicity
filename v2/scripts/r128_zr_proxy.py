"""r128: (Z_R) via the f_CM proxy.  Run: python -I v2/scripts/r128_zr_proxy.py   (~3 min)
(a) GWS product bound rho(f_CM) >= rho(g) * rho(p_N), p_N(z)=sum_k C(N/2,k) c_k^2 z^k (explicit, depends on N only),
    and the split variant rho(f_CM) >= rho(q_N) * rho(h1), q_N=sum C(D,k) c_k z^k, h1=sum c_k W_k u^k.
(b) r103's L-growth of |f-f_CM|/|f_CM| is the exact first factorial-cumulant mismatch delta1 ~ L(L-1)/n;
    Rouche ratio against h = f_CM * exp(delta1 u + delta2 u^2/2) (same zeros as f_CM), delta1, delta2 exact for nu_L."""
import ast, os, math, importlib.util, itertools, time
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
import mpmath as mp
mp.mp.dps = 60
T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('r121', os.path.join(HERE, 'r121_zero_scaling.py'))
r121 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r121)
W_dp, fcm = r121.W_dp, r121.fcm
src = open(os.path.join(HERE, '..', '..', 'scripts', 'r98_stability.py')).read()
keep = [x for x in ast.parse(src).body if isinstance(x, (ast.Import, ast.ImportFrom, ast.FunctionDef))]
g98 = {}; exec(compile(ast.Module(keep, []), 'r98', 'exec'), g98)
import functools
exact_f_u, pms = functools.lru_cache(None)(g98['exact_f_u']), g98['pms']

def c(N, k):  # c_k = 1/((N-1)(N-3)...(N-2k+1))
    r = Fr(1)
    for i in range(k): r /= (N - 1 - 2 * i)
    return r

def rho(coef):  # min |zero| of sum coef[k] z^k
    coef = list(coef)
    while coef and coef[-1] == 0: coef.pop()
    r = mp.polyroots([mp.mpf(x.numerator) / x.denominator if isinstance(x, Fr) else mp.mpf(x) for x in coef[::-1]],
                     maxsteps=4000, extraprec=800)
    return min(abs(z) for z in r)

def p_N(N): D = N // 2; return [math.comb(D, k) * c(N, k) ** 2 for k in range(D + 1)]
def q_N(N): D = N // 2; return [math.comb(D, k) * c(N, k) for k in range(D + 1)]

# ---- 0. f_CM(1+u) = E prod_{e non-loop} (1 + u m1(e) m2(e)), P1,P2 iid uniform pairings of the N=nL half-edges (exact)
def fcm_pairings(n, L):
    N = n * L; ES = list(itertools.combinations(range(n), 2)); acc = Counter()
    PS = pms(N)
    for P in PS:   # E over P of N_S(P) = prod_{e in S} m(e), for every simple S
        m = Counter()
        for a, b in P:
            if a // L != b // L: m[tuple(sorted((a // L, b // L)))] += 1
        es = list(m)
        for r in range(len(es) + 1):
            for S in itertools.combinations(es, r): acc[frozenset(S)] += math.prod(m[e] for e in S)
    out = Counter()
    for S, w in acc.items(): out[len(S)] += Fr(w, len(PS)) ** 2   # independence: E[N_S(P1)N_S(P2)] = (E N_S)^2
    return [out[k] for k in range(max(out) + 1)]
for n, L in [(3, 2), (4, 2), (5, 2), (4, 3)]:
    assert fcm_pairings(n, L) == fcm(n, L), (n, L)
print('0. f_CM = E prod_e (1+u m1 m2) exact  OK', round(time.time() - T0))

# ---- 1. GWS product bounds (Lemma GWS-split); assert on a grid
print('1.  n  L  rho(fCM)L/n  rho(g)N^2L/n  rho(p)/N^2  bound1 L/n   rho(q)/N  rho(h1)L^2  bound2 L/n')
grid = [(n, 2) for n in (6, 8, 12, 16, 24, 32)] + [(n, 3) for n in (6, 8, 12, 16, 24)] + [(n, 4) for n in (6, 8, 12, 16)] + [(10, 5), (12, 6), (8, 1)]
def kp(n, L): return Fr(1) / (L ** 4 + 4 * (n - 2) * L ** 3)   # e * (KP radius of g): 1/(e(Delta+1)), Delta+1 <= L^4+4(n-2)L^3
tab = {}
for n, L in grid:
    N = n * L; W = W_dp(n, L); D = N // 2
    assert len(W) == D + 1   # g has full degree D (an L-regular simple graph exists)
    rf = rho(fcm(n, L)); rg = rho(W); rp = rho(p_N(N)); rq = rho(q_N(N)); rh = rho([c(N, k) * W[k] for k in range(D + 1)])
    b1, b2 = rg * rp, rq * rh
    eps = 1 - mp.mpf(10) ** -30
    assert rf >= b1 * eps and rf >= b2 * eps, (n, L)
    assert rh >= rq * rg * eps and rp >= rq ** 2 * eps   # GWS again on h1 = c_k (.) W_k and p_N = c_k (.) c_k
    assert rg >= mp.mpf(kp(n, L).numerator) / kp(n, L).denominator / mp.e   # Kotecky-Preiss disc for the hard-core gas on Gamma (theorem; sanity check)
    tab[(n, L)] = [float(x) for x in (rf * L / n, rg * N * N * L / n, rp / N ** 2, b1 * L / n, rq / N, rh * L * L, b2 * L / n)]
    print('   %3d %2d ' % (n, L) + '  '.join('%.4f' % x for x in tab[(n, L)]), flush=True)
print('   GWS bounds hold on the grid', round(time.time() - T0))

# ---- 1b. g = hard-core partition function on Gamma (hyperedges = (pair uv, A- and B-slot at u, A- and B-slot at v);
#      adjacent iff same vertex pair, or same (vertex, A-slot), or same (vertex, B-slot)); exact count by size
def Z_gamma(n, L):
    H = [((u, v), a, b, a2, b2) for u, v in itertools.combinations(range(n), 2)
         for a in range(L) for b in range(L) for a2 in range(L) for b2 in range(L)]
    def keys(h):
        (u, v), a, b, a2, b2 = h; return {('p', u, v), ('A', u, a), ('B', u, b), ('A', v, a2), ('B', v, b2)}
    K = [keys(h) for h in H]; out = Counter()
    def rec(i, used, k):
        out[k] += 1
        for j in range(i, len(H)):
            if not (K[j] & used): rec(j + 1, used | K[j], k + 1)
    rec(0, frozenset(), 0)
    return [out[k] for k in range(max(out) + 1)]
for n, L in [(3, 2), (4, 2), (3, 1), (5, 1)]:
    assert Z_gamma(n, L) == W_dp(n, L), (n, L)
print('1b. g = Z_Gamma (hard-core on slot conflict graph) exact OK', round(time.time() - T0))

# ---- 1c. q_N is the exact L=1 pgf at n=N (so rho(q_N) >= N/10 by r92c 6.4); check identity and the bound
for N in (4, 6, 8, 10, 20):
    m = [math.comb(N, 2 * k) * math.prod(range(2 * k - 1, 0, -2)) for k in range(N // 2 + 1)]   # k-matchings of K_N
    assert [m[k] * c(N, k) ** 2 for k in range(N // 2 + 1)] == q_N(N)
    if N == 8: assert fcm(8, 1) == q_N(8)
for N in range(4, 81, 2): assert rho(q_N(N)) >= mp.mpf(N) / 10
# Theorem r128-A constant: f_CM(1+u) != 0 for |u| < (N/10)^2 /(e(L^4+4(n-2)L^3)) = n^2/(100 e L (L+4n-8))
for n, L in grid:
    R_A = mp.mpf(n * L) ** 2 / 100 * kp(n, L).numerator / kp(n, L).denominator / mp.e
    assert R_A <= tab[(n, L)][0] * n / L and R_A * L / n >= 1 / (500 * mp.e)
print('1c. q_N = L=1 pgf; rho(q_N)>=N/10 (N<=80); Theorem A radius below true rho(f_CM) on grid OK', round(time.time() - T0))

# ---- 1d. the same GWS split for the EXACT f: f(1+u) = sum c_k^2 W^Psi_k u^k, W^Psi_k = E C(T,k)/c_k^2; rho(f) >= rho(p_N) rho(g_Psi)
print('1d.  (n,L)  rho(f)L/n  rho(g_Psi)N^2L/n  rho(g)N^2L/n  [g_Psi = g with weights (p(S)/c_k)^2]')
for n, L in [(6, 2), (8, 2), (8, 3)]:
    N = n * L; f = exact_f_u(n, L); D = N // 2; assert len(f) == D + 1
    WP = [f[k] / c(N, k) ** 2 for k in range(D + 1)]; rgp = rho(WP); rf = rho(f)
    assert rf >= rho(p_N(N)) * rgp * (1 - mp.mpf(10) ** -30)
    print('    (%d,%d)  %.4f  %.4f  %.4f' % (n, L, rf * L / n, rgp * N * N * L / n, tab[(n, L)][1] if (n, L) in tab else float('nan')))

# ---- 2. the explicit factor: rho(p_N)/N^2 and rho(q_N)/N for large N
print('2.  N   rho(p_N)/N^2   rho(q_N)/N')
pq = {}
for N in (8, 16, 32, 64, 128):
    mp.mp.dps = max(60, N); a, b = rho(p_N(N)) / N ** 2, rho(q_N(N)) / N; pq[N] = (float(a), float(b))
    print('   %4d   %.5f   %.5f' % (N, a, b), flush=True)
mp.mp.dps = 60
assert all(0.1 < a < 0.15 and 0.25 < b < 0.35 and a >= b * b * (1 - 1e-12) for a, b in pq.values())
assert abs(pq[128][0] - pq[64][0]) < 0.002 and abs(pq[128][1] - pq[64][1]) < 0.005   # settling: rho(p_N) = Theta(N^2)

# ---- 3. exact first two factorial cumulants of f (nu_L) and f_CM, and delta1, delta2
def m12_nuL(n, L):   # E T, E C(T,2): pair probabilities of nu_L are fixed by symmetry and |F| = nL/2, deg = L
    p = Fr(L, n - 1); padj = Fr(L - 1, n - 2); pdis = Fr(n * L, 2) - 1 - 2 * (L - 1)
    pdis = pdis / math.comb(n - 2, 2)
    return math.comb(n, 2) * p ** 2, n * math.comb(n - 1, 2) * (p * padj) ** 2 + 3 * math.comb(n, 4) * (p * pdis) ** 2
def m12_cm(n, L):
    N = n * L; W1 = math.comb(n, 2) * L ** 4; W2 = 3 * math.comb(n, 4) * L ** 8 + n * math.comb(n - 1, 2) * L ** 6 * (L - 1) ** 2
    return c(N, 1) ** 2 * W1, c(N, 2) ** 2 * W2
def kap(m1, m2): return m1, 2 * m2 - m1 * m1   # factorial cumulants kappa_[1], kappa_[2]
for n, L in [(6, 2), (8, 2), (8, 3)]:
    f = exact_f_u(n, L); assert (f[1], f[2]) == m12_nuL(n, L), (n, L)
for n, L in [(6, 2), (12, 3), (16, 4)]:
    h = fcm(n, L); assert (h[1], h[2]) == m12_cm(n, L)
def deltas(n, L):
    a, b = kap(*m12_nuL(n, L)), kap(*m12_cm(n, L)); return a[0] - b[0], a[1] - b[1]
for n, L in [(10, 2), (50, 3), (1000, 7)]:   # closed form of delta1
    d1 = deltas(n, L)[0]
    assert d1 == Fr(n * L * L * (L - 1) * (2 * n * L - L - 1), 2 * (n - 1) * (n * L - 1) ** 2)
print('3.  delta1*n/(L(L-1)), delta2*n^2/L^2 (u-coefficients of log f - log f_CM):')
for L in (2, 3, 5, 10, 30):
    row = []
    for n in (10 ** 4, 10 ** 6):
        d1, d2 = deltas(n, L); row.append('n=%g: %.4f %.4f' % (n, float(d1 * n / (L * (L - 1))), float(d2 * n * n / L ** 2)))
    print('    L=%2d  ' % L + '   '.join(row))
d1, d2 = deltas(10 ** 6, 30); assert abs(float(d1 * 10 ** 6 / 870) - 1) < 1e-3

# ---- 4. Rouche ratio on |u| = c n/L: plain f_CM (r103) vs h = f_CM exp(delta1 u + delta2 u^2/2)
th = np.linspace(0, 2 * np.pi, 1441)
def ev(cf, u): return sum(float(a) * u ** k for k, a in enumerate(cf))
print('4.  max_{|u|=cn/L} |f/f_CM - 1|  and  |f/h - 1|,  h = f_CM e^{d1 u + d2 u^2/2}')
R4 = {}
for n, L in [(6, 2), (8, 2), (6, 3), (8, 3)]:
    f, h0 = exact_f_u(n, L), fcm(n, L); d1, d2 = (float(x) for x in deltas(n, L)); row = []
    for cc in (0.1, 0.2, 0.3):
        u = cc * n / L * np.exp(1j * th); F = np.array([ev(f, x) for x in u]); H = np.array([ev(h0, x) for x in u])
        r0 = np.max(np.abs(F / H - 1)); r1 = np.max(np.abs(F / (H * np.exp(d1 * u + d2 * u * u / 2)) - 1))
        R4[(n, L, cc)] = (r0, r1); row.append('c=%.1f: %.2f -> %.2f' % (cc, r0, r1))
    print('    (%d,%d)  ' % (n, L) + '   '.join(row) + '   d1|u|(c=.2)=%.2f' % (d1 * 0.2 * n / L))
for k in R4:
    if k[2] <= 0.2: assert R4[k][1] < R4[k][0]   # moment matching removes the bulk of the mismatch at c<=0.2
assert R4[(8, 3, 0.2)][1] < 0.5 * R4[(8, 3, 0.2)][0]
print('PASS', round(time.time() - T0))

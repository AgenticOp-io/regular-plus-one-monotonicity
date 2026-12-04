"""r119: (Z_R) via stable polynomials.  Run: python -I v2/scripts/r119_zr_stable.py"""
import ast, os, itertools, math, time
from fractions import Fraction as Fr
from collections import Counter
import numpy as np, mpmath as mp
mp.mp.dps = 60
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '..', '..', 'scripts', 'r98_stability.py')).read()
keep = [x for x in ast.parse(src).body if isinstance(x, (ast.Import, ast.ImportFrom, ast.FunctionDef))]
g = {}; exec(compile(ast.Module(keep, []), 'r98', 'exec'), g)
pms, exact_f_u, fcm, W_dp = g['pms'], g['exact_f_u'], g['fcm'], g['W_dp']
T0 = time.time()

def nu_support(n, L):
    """ordered L-tuples of disjoint PMs of K_n -> multiset of edge sets (frozenset), as in nu_L."""
    P = [frozenset(m) for m in pms(n)]; out = Counter()
    def rec(k, used):
        if k == L: out[used] += 1; return
        for m in P:
            if not (m & used): rec(k + 1, used | m)
    rec(0, frozenset()); return out

# ---- 1. specialisation: f(1+u) = N^-2 sum_{F1} P(w^{F1}),  P(w)=sum_{F2} prod_{e in F2} w_e,  w_e = 1+u*1[e in F1]
def f_via_P(n, L):
    S = nu_support(n, L); tot = sum(S.values()); cnt = Counter()
    for F1, a in S.items():
        for F2, b in S.items(): cnt[len(F1 & F2)] += a * b
    return [Fr(cnt[k], tot * tot) for k in range(max(cnt) + 1)], S
def tocoef(c):  # E x^T = sum p_k x^k  ->  coefficients in u = x-1
    return [sum(c[k] * math.comb(k, j) for k in range(j, len(c))) for j in range(len(c))]
for n, L in [(4, 1), (6, 1), (6, 2)]:
    p, S = f_via_P(n, L); assert tocoef(p) == exact_f_u(n, L), (n, L)
print('1. E x^T = N^-2 sum_F1 P(1+u 1_F1): matches r98 exact_f_u', round(time.time() - T0, 1))

# ---- 2. edge-variable real stability is impossible: a real stable multiaffine polynomial with 0/1 coefficients has
# matroid-basis support (Choe-Oxley-Sokal-Wagner).  Test the exchange axiom on the support of P.
def exchange_ok(bases):
    B = list(bases)
    for A in B:
        for C in B:
            for e in A - C:
                if not any((A - {e}) | {f} in bases for f in C - A): return False
    return True
for n, L in [(4, 1), (6, 1), (6, 2)]:
    assert not exchange_ok(set(nu_support(n, L))), (n, L)
print('2. support of P (PMs of K4, K6; 2-factors of K6) violates the matroid exchange axiom => P is not real stable', round(time.time() - T0, 1))

# ---- 3. sector (Lee-Yang-free) bound: every term x^T of N^2 f has T<=N/2, so |arg x|<pi/N => all terms in an open half plane
# => f != 0.  Only a sector of opening ~1/N around the positive axis; never a disc around x=1 with radius > sin(pi/N)~pi/N.
for n, L in [(6, 2), (8, 2)]:
    p, _ = f_via_P(n, L); N = n * L; th = 0.999 * math.pi / N
    assert min(abs(sum(float(c) * (r * np.exp(1j * t)) ** k for k, c in enumerate(p))) for r in np.linspace(.01, 5, 400) for t in np.linspace(-th, th, 9)) > 0
print('3. sector |arg x|<pi/N is zero-free (useless: disc radius ~ pi/N, need n/L)')

# ---- 4. L=1 is a Gaussian mixture: f_1(1+u) = E_g (g^2+u)^m / E g^{2m},  m=n/2 (hafnian of J+uA).
def f1_coef(n):
    m = n // 2; df = lambda k: math.prod(range(1, 2 * k, 2)) if k > 0 else 1   # (2k-1)!!
    return [Fr(math.comb(m, j) * df(m - j), df(m)) for j in range(m + 1)]
for n in (4, 6, 8, 10): assert f1_coef(n) == exact_f_u(n, 1)
def nearest(c):
    r = mp.polyroots([mp.mpf(x.numerator) / x.denominator for x in c[::-1]], maxsteps=2000, extraprec=300)
    z = min(r, key=abs); return z, max(abs(mp.im(x)) / abs(x) for x in r)
# prediction: saddles s^2=2m-u give (2m/e)^m e^{u/2}; the s=0 endpoint gives u^m; zeros where |u|=a m with a e^{a/2}=2/e,
# i.e. rho/n -> W(1/e) = 0.27846 (u real negative).
pred = float(mp.lambertw(1 / mp.e))
res = {}
for n in (20, 40, 80, 120):
    z, im = nearest(f1_coef(n)); res[n] = (float(abs(z)) / n, float(mp.arg(z)), float(im))
    print(f'4. L=1 n={n}: rho/n={res[n][0]:.5f} arg={res[n][1]:.3f}   (pred W(1/e)={pred:.5f})')
assert abs(res[120][0] - pred) < 0.006 and abs(res[120][0] - pred) < abs(res[20][0] - pred)
assert abs(res[120][1]) > abs(res[20][1]) > 2.5  # nearest zero is a conjugate pair whose angle tends to pi (not real at any finite n)
print('   L=1: rho/n -> W(1/e) confirmed; 1/(n/L)-scaling holds for L=1 with constant 0.2785')

# ---- 5. f_CM nearest zero rho*L/n for L>=2 at larger n (DP, exact), n/L vs n/L^2
def nz(n, L):
    c = fcm(n, L); r = mp.polyroots([mp.mpf(x.numerator) / x.denominator for x in c[::-1]], maxsteps=2000, extraprec=300)
    k = min(range(len(r)), key=lambda i: abs(r[i])); return abs(r[k]), float(mp.arg(r[k]))
tab = {}
for L, ns in [(2, (8, 16, 24, 32, 40)), (3, (9, 15, 21, 27)), (4, (8, 12, 16, 20)), (5, (10,))]:
    for n in ns:
        t = time.time()
        if L >= 5 and n > 12 and time.time() - T0 > 500: continue
        z, a = nz(n, L); tab[(n, L)] = float(z)
        print(f'5. f_CM n={n} L={L}: rho={float(z):.3f}  rho*L/n={float(z)*L/n:.3f}  rho*L^2/n={float(z)*L*L/n:.3f}  arg={a:.2f}  ({time.time()-t:.0f}s)')
# decide: does rho*L/n stay bounded below as L grows at comparable n/L^2?
for L in (2, 3, 4):
    ks = sorted(n for (n, l) in tab if l == L)
    assert tab[(ks[-1], L)] * L / ks[-1] > 0.25, L   # n/L radius not contradicted on this data
print('   no collapse of rho*L/n for L=2,3,4 at n<=40; L^2-scaling would show rho*L/n ~ 1/L, it does not (see table)')
print('PASS', round(time.time() - T0, 1))

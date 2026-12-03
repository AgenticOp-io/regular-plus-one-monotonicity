"""r98: vertex part g(u)=sum_{S in K_n, Delta(S)<=L} u^|S| prod_v ((L)_{d_v})^2 and the CM model
f_CM(1+u)=sum_k u^k c_k^2 W_k  (c_k=(N-2k-1)!!/(N-1)!!, N=nL).  Run: python -I scripts/r98_stability.py"""
import itertools, math, random, time
from fractions import Fraction as Fr
from collections import Counter, defaultdict
import numpy as np
import mpmath as mp
mp.mp.dps = 60
T0 = time.time()

def ff(L, d):  # falling factorial (L)_d
    return math.perm(L, d) if d <= L else 0

def W_dp(n, L, pw=2):
    """exact W_k = sum_{|S|=k, Delta<=L} prod_v ((L)_{d_v})^pw, vertex-by-vertex DP over degree-class counts."""
    # state: (counts of vertices per current degree 0..L) ; value: {k: weight}
    st = {(1,) + (0,) * L: {0: 1}}
    for _ in range(1, n):
        new = defaultdict(lambda: defaultdict(int))
        for c, poly in st.items():
            def rec(j, c2, ways, a_tot, newdeg_edges):
                if j > L:
                    nc = list(c2); nc[a_tot] += 1  # the new vertex has degree a_tot
                    for k, w in poly.items():
                        new[tuple(nc)][k + a_tot] += w * ways
                    return
                for a in range(0, c[j] + 1):
                    if a_tot + a > L or (a and j + 1 > L): break
                    c3 = list(c2); c3[j] -= a
                    if a: c3[j + 1] += a
                    rec(j + 1, c3, ways * math.comb(c[j], a), a_tot + a, 0)
            rec(0, list(c), 1, 0, 0)
        st = new
    W = defaultdict(int)
    for c, poly in st.items():
        wt = 1
        for d in range(L + 1): wt *= ff(L, d) ** (pw * c[d])
        for k, w in poly.items(): W[k] += w * wt
    D = max(W); return [W[k] for k in range(D + 1)]

def W_brute(n, L, pw=2):
    E = list(itertools.combinations(range(n), 2)); W = Counter()
    for mask in range(1 << len(E)):
        deg = [0] * n; k = 0
        for i, (a, b) in enumerate(E):
            if mask >> i & 1: deg[a] += 1; deg[b] += 1; k += 1
        if max(deg) <= L:
            wt = 1
            for d in deg: wt *= ff(L, d) ** pw
            W[k] += wt
    return [W[k] for k in range(max(W) + 1)]

def cdf(N, k):  # c_k = (N-2k-1)!!/(N-1)!! = prod_{i<k} 1/(N-1-2i)
    r = Fr(1)
    for i in range(k): r /= (N - 1 - 2 * i)
    return r

def fcm(n, L):
    W = W_dp(n, L); N = n * L
    return [Fr(W[k]) * cdf(N, k) ** 2 for k in range(len(W))]

def roots(c):
    return mp.polyroots([mp.mpf(x.numerator) / x.denominator if isinstance(x, Fr) else mp.mpf(x) for x in c[::-1]],
                        maxsteps=2000, extraprec=400)

def stats(c):
    r = roots(c); k = min(range(len(r)), key=lambda i: abs(r[i]))
    maxim = max(abs(mp.im(z)) / abs(z) for z in r)
    return abs(r[k]), mp.arg(r[k]), maxim

# ---- 1. exact DP vs brute force
for n, L in [(4, 2), (5, 2), (5, 3), (6, 2), (6, 3), (5, 1)]:
    assert W_dp(n, L) == W_brute(n, L), (n, L)
print('DP == brute force OK', round(time.time() - T0, 1))

# ---- 2. multivariate stability in VERTEX variables (Heilmann-Lieb / Wagner formulation)
# P(z) = sum_{S, Delta<=L} prod_v w_{d_v} z_v^{L-d_v}.  (Edge-variable multiaffine stability is the WRONG test: even the
# matching polynomial is not Rayleigh in edge variables.)  Stable <=> for all a in R^n, b in R_+^n, t -> P(a+bt) real-rooted.
def degseq_counts(n, L):
    E = list(itertools.combinations(range(n), 2)); cnt = Counter()
    for mask in range(1 << len(E)):
        deg = [0] * n
        for i, (a, b) in enumerate(E):
            if mask >> i & 1: deg[a] += 1; deg[b] += 1
        if max(deg) <= L: cnt[tuple(deg)] += (-1) ** (sum(deg) // 2)  # edge weight -1 (HL sign)
    return cnt

def line_poly(cnt, n, L, w, a, b):
    P = np.zeros(n * L + 1)
    for deg, c in cnt.items():
        q = np.array([float(c)])
        for v, d in enumerate(deg):
            wd = w(d)
            if wd == 0: q = None; break
            lin = np.array([b[v], a[v]])           # b t + a  (highest first)
            for _ in range(L - d): q = np.polymul(q, lin)
            q = q * wd
        if q is None: continue
        P[-len(q):] += q
    return P

def worst_nonreal(n, L, w, trials=60, seed=3):
    cnt = degseq_counts(n, L); rng = np.random.default_rng(seed); worst = 0.0
    for _ in range(trials):
        a = rng.normal(size=n) * rng.choice([0.2, 1, 5]); b = rng.uniform(0.05, 2, size=n)
        P = line_poly(cnt, n, L, w, a, b); P = np.trim_zeros(P, 'f')
        if len(P) < 2: continue
        r = np.roots(P); worst = max(worst, np.max(np.abs(r.imag) / (np.abs(r) + 1e-12)))
    return worst

tests = {
    'L=1 w=(1,1)  (matchings; HL, must be stable) K5': (5, 1, lambda d: 1),
    'L=2 w=(1,1,1) K5': (5, 2, lambda d: 1),
    'L=2 w=(L)_d=(1,2,2) K5': (5, 2, lambda d: ff(2, d)),
    'L=2 w=(L)_d^2=(1,4,4) K5': (5, 2, lambda d: ff(2, d) ** 2),
    'L=3 w=(L)_d^2=(1,9,36,36) K5': (5, 3, lambda d: ff(3, d) ** 2),
    'L=3 w=(L)_d=(1,3,6,6) K5': (5, 3, lambda d: ff(3, d)),
    'L=3 w=C(L,d)^2 K5': (5, 3, lambda d: math.comb(3, d) ** 2),
    'L=2 w=1/d!: (1,1,1/2) K5': (5, 2, lambda d: 1 / math.factorial(d)),
}
stab = {}
for name, (n, L, w) in tests.items():
    v = worst_nonreal(n, L, w); stab[name] = v
    print(f'  max |Im root|/|root| over random lines: {v:.2e}   {name}')
assert stab['L=1 w=(1,1)  (matchings; HL, must be stable) K5'] < 1e-6
print('stability tests', round(time.time() - T0, 1))
assert max(v for k, v in stab.items() if 'w=(1,1,1)' not in k) < 1e-6   # stable cases
assert stab['L=2 w=(1,1,1) K5'] > 0.05                                   # control: test has power

# ---- 3. key polynomial  K(t)=sum_d C(n-1,d)((L)_d)^2 t^d  real-rooted (symbol of the vertex operator)
for n in [4, 8, 30, 100]:
    for L in [2, 3, 5, 8]:
        if L > n - 1: continue
        r = roots([math.comb(n - 1, d) * ff(L, d) ** 2 for d in range(min(L, n - 1) + 1)])
        assert max(abs(mp.im(z)) for z in r) < 1e-30 and all(mp.re(z) < 0 for z in r), (n, L)
print('key polynomial real-rooted OK', round(time.time() - T0, 1))

# ---- 4. g(u) real-rooted, negative zeros, nearest zero scaled: rho*L/(n) with u rescaled by N^2 (N=nL)
print('  g(u): n L  deg  max|Im|/|z|   rho_min*L/n   (g zeros * N^2)   p2-bound   argmin-zero-of-f_CM  rho_fcm*L/n')
res = {}
for L in [2, 3, 4]:
    for n in ([6, 8, 12, 16, 24, 32] if L < 4 else [6, 8, 12, 16, 24]):
        W = W_dp(n, L); N = n * L
        r = roots(W); im = max(abs(mp.im(z)) / abs(z) for z in r)
        assert im < 1e-20 and all(mp.re(z) < 0 for z in r), (n, L)   # NUMERICS: real-rooted, negative
        rho = min(abs(z) for z in r) * N ** 2   # f_CM(u)=sum W_k c_k^2 u^k ~ g(u/N^2): zeros scale by N^2
        p2 = (Fr(W[1]) ** 2 - 2 * W[2])  # sum 1/rho_i^2 (u units) = W1^2-2W2 (W0=1)
        bound = float(1 / mp.sqrt(mp.mpf(p2.numerator) / p2.denominator)) * N ** 2
        assert bound <= rho * 1.0000001
        fc = fcm(n, L); sf, af, imf = stats(fc)
        res[(n, L)] = (rho * L / n, float(sf) * L / n, float(af), float(imf))
        print(f'   {n:3d} {L} {len(W) - 1:3d}  {float(im):.1e}  {float(rho) * L / n:.3f}  p2-bound*L/n={bound * L / n:.3f}   '
              f'f_CM: rho*L/n={float(sf) * L / n:.3f} (u units) arg={float(af):.3f} max|Im|/|z|={float(imf):.3f}')
print('g real-rooted for all tested (n,L); time', round(time.time() - T0, 1))

# ---- 5. exact f(1+u) (iid nu_L, small n) vs f_CM, nearest zero  (rho*L/n, u units)
def pms(n):
    def rec(rest):
        if not rest: yield []; return
        a = rest[0]
        for b in rest[1:]:
            for m in rec([x for x in rest if x not in (a, b)]): yield [(a, b)] + m
    return list(rec(list(range(n))))
def exact_f_u(n, L):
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
    return [out[k] for k in range(max(out) + 1)]
for n, L in [(6, 2), (8, 2), (6, 3), (8, 3)]:
    cu = exact_f_u(n, L); s1, a1, im1 = stats(cu); s2, a2, im2 = stats(fcm(n, L))
    print(f'  (n,L)=({n},{L}) exact f: rho*L/n={float(s1)*L/n:.3f} arg={float(a1):.3f}   f_CM: {float(s2)*L/n:.3f} arg={float(a2):.3f}')
    assert abs(float(s1) / float(s2) - 1) < 0.25   # CM main part captures the zero to ~25% at these sizes
print('done', round(time.time() - T0, 1))

# ---- 6. is M_k = k! c_k^2 W_k a Stieltjes moment sequence (needed for a Beta-type mixture f_CM(1+u)=E e_D(u*Lambda))?
# test: Hankel matrices (M_{i+j}) and (M_{i+j+1}) positive definite (exact Fractions, leading minors by Bareiss-free elimination)
def pd(Mx):
    A = [row[:] for row in Mx]; m = len(A)
    for i in range(m):
        if A[i][i] <= 0: return False
        for j in range(i + 1, m):
            f = A[j][i] / A[i][i]
            for k in range(i, m): A[j][k] -= f * A[i][k]
    return True
def stieltjes_ok(n, L):
    W = W_dp(n, L); N = n * L; D = len(W) - 1
    M = [math.factorial(k) * cdf(N, k) ** 2 * W[k] for k in range(D + 1)]
    h0 = D // 2 + 1; h1 = (D - 1) // 2 + 1
    return pd([[M[i + j] for j in range(h0)] for i in range(h0)]), pd([[M[i + j + 1] for j in range(h1)] for i in range(h1)]), M[1]
for n, L in [(6, 1), (10, 1), (8, 2), (12, 2), (20, 2), (8, 3), (12, 3), (16, 4)]:
    a, b, m1 = stieltjes_ok(n, L)
    print(f'  Stieltjes Hankel PD (H0,H1) = ({a},{b})  n={n} L={L}  M_1={float(m1):.4f}  (L^2 n/(2(n-1)) = {L*L*n/(2*(n-1)):.4f})')
print('end', round(time.time() - T0, 1))

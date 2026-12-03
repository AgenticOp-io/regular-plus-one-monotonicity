"""r90b: zero-free discs for f(x)=E x^T (gap 4 of R2*).
Run: python -I scripts/r90b_zeros.py   (asserts must pass)

A. Theorem A checks (single uniform PM M of K_n, any graph H of max degree d):
   q_k = E[(2S)^{-k}]/(m)_k exactly; e_m zero-free on |z|<=m/4; zeros of R_H(w)=sum nu_k(H) w^k/(m)_k
   have |w|>=m/(16d) (Szego composition + Heilmann-Lieb) on random H; the closing inequality for m>=5.
B. L=2 exact for n up to 36: nu_2(H) ~ 2^{c(H)} on 2-factors with even cycles; p(S)=P(S in H2) from the closed
   EGF exp(-x^2/2-2C)((1-2B-2C)^2-(x+2A)^2)^{-1/2}; kappa1, kappa2 closed forms and r90's n<=10 rho values
   reproduced; nearest zero rho of f(1+u) in u (mpmath) for n<=36."""
import math, random, itertools
from fractions import Fraction as Fr
from functools import lru_cache
import mpmath as mp

mp.mp.dps = 60

# ---------------- A. Theorem A ----------------
print('== A: single-PM lemma (Theorem A)')
# (i) q_k = 1/prod_{i<k}(n-2i-1) equals E[(2S)^{-k}]/(m)_k, E S^{-k} = prod_{i<k}(m-i)/(m-1/2-i), S~Beta(m+1/2,1/2)
for m in range(1, 30):
    n = 2*m
    for k in range(m+1):
        q = Fr(1, math.prod(n-2*i-1 for i in range(k)))
        ES = math.prod((Fr(m-i)/(Fr(2*m-1-2*i, 2)) for i in range(k)), start=Fr(1))
        assert q == ES/2**k/math.prod(range(m-k+1, m+1)), (m, k)
# (ii) e_m(z) != 0 on |z|<=m/4: |e^z-e_m| <= (te)^{m+1}/(1-t) < e^{-tm}, t=1/4  <=>  (t e^{1+t})^m * te/(1-t) < 1
t = 0.25
assert t*math.exp(1+t) < 1 and t*math.e/(1-t) < 1
for m in (1, 2, 3, 5, 10, 40):   # direct root check
    rts = mp.polyroots([mp.mpf(1)/math.factorial(k) for k in range(m, -1, -1)], maxsteps=300, extraprec=300) if m > 1 else [-1]
    assert min(abs(r) for r in rts) > m/4, m
# (iii) zeros of R_H(w) = sum_k nu_k(H) w^k/(m)_k satisfy |w| >= m/(16 d)  (random H, exact matching counts)
def matching_counts(n, E):
    cnt = [0]*(n//2+1)
    def rec(i, used, k):
        cnt[k] += 1
        for j in range(i, len(E)):
            a, b = E[j]
            if not (used >> a & 1 or used >> b & 1): rec(j+1, used | 1 << a | 1 << b, k+1)
    rec(0, 0, 0); return cnt
rng = random.Random(901)
worst = 9.0
for trial in range(60):
    n = rng.choice([8, 10, 12, 14]); m = n//2; d = rng.choice([1, 2, 3, 4, 6])
    deg = [0]*n; E = []
    allE = list(itertools.combinations(range(n), 2)); rng.shuffle(allE)
    for a, b in allE:
        if deg[a] < d and deg[b] < d and rng.random() < 0.8: E.append((a, b)); deg[a] += 1; deg[b] += 1
    dd = max(deg)
    nu = matching_counts(n, E)
    coef = [mp.mpf(nu[k])/math.prod(range(m-k+1, m+1)) for k in range(m+1)]
    while coef and coef[-1] == 0: coef.pop()
    if len(coef) < 2: continue
    rts = mp.polyroots(list(reversed(coef)), maxsteps=400, extraprec=400)
    r = min(abs(z) for z in rts)
    assert r >= m/(16*dd), (n, dd, r)
    worst = min(worst, float(r*dd/m))
print(f' q_k identity exact (m<30); e_m zero-free |z|<=m/4; R_H zeros: min |w|*d/m = {worst:.3f} (claim >= 1/16)')
# (iv) closing inequality of Theorem A: e^{-m/4}(2-sqrt2-2eps) > 2^{1-m} sqrt((m+1)/pi) e^{e m/64}, eps <= 2^{1-m}sqrt((m+1)/pi)
def closes(m):   # log form: float 2**(1-m), exp(m/4) over/underflow for m > ~1000
    lerr = (1-m)*math.log(2) + 0.5*math.log((m+1)/math.pi)
    if lerr > -1e-9: return False
    lhs = -m/4 + math.log(2-math.sqrt(2)-2*math.exp(lerr))
    return lhs > lerr + math.e*m/64
assert not closes(4) and all(closes(m) for m in range(5, 20001))
# n<=8: trivial, |f(1+u)-1| <= (1+n/128)^{n/2}-1 < 1
assert all((1+n/128)**(n//2) - 1 < 1 for n in range(2, 9, 2))
print(' closing inequality holds for all m in [5, 20000] (ratio increasing beyond); n<=8 trivial')

# ---------------- B. L=2 exact ----------------
print('\n== B: L=2 exact, nearest zero of f(1+u)')

@lru_cache(None)
def g2(r, p):   # [y^r P^p] ((1-2P)^2 - y^2)^{-1/2}
    if r % 2: return Fr(0)
    s = r//2
    return Fr(math.comb(2*s, s), 4**s) * math.comb(2*s+p, p) * 2**p

@lru_cache(None)
def W(f, a, b, c):
    """sum over 2-factors with even cycles >=4 on f free vertices + a paths (even #edges), b paths (odd >=3), c single
    edges (all paths labelled, forced) of 2^{#cycles}"""
    tot = Fr(0)
    for j in range(f//2+1):
        r = f-2*j+a
        cj = Fr((-1)**j, 2**j*math.factorial(j)) * math.comb(r, a) * 2**a
        for cp in range(c+1):
            tot += cj * Fr((-2)**(c-cp), math.factorial(c-cp)) * math.comb(b+cp, b) * g2(r, b+cp)
    v = tot*math.factorial(f)*math.factorial(a)*math.factorial(b)*math.factorial(c)
    assert v.denominator == 1
    return int(v)

assert W(4, 0, 0, 0) == 6 and W(2, 0, 0, 1) == 4

def run_type(r):  # path with r edges -> (a,b,c) increment
    return (1, 0, 0) if r % 2 == 0 else ((0, 0, 1) if r == 1 else (0, 1, 0))

@lru_cache(None)
def lin(mm):
    """edge subsets of a path with mm edges: {(k,a,b,c,pv): count}"""
    if mm <= 0: return {(0, 0, 0, 0, 0): 1}
    out = dict(lin(mm-1))   # first edge absent
    for r in range(1, mm+1):
        ta, tb, tc = run_type(r)
        rest = lin(mm-r-1) if r < mm else {(0, 0, 0, 0, 0): 1}
        for (k, a, b, c, pv), w in rest.items():
            key = (k+r, a+ta, b+tb, c+tc, pv+r+1)
            out[key] = out.get(key, 0) + w
    return out

@lru_cache(None)
def cyc(l):
    """edge subsets of a cycle C_l: {(k,a,b,c,vtot): weight}; a full cycle has weight 2 (it is a component of H2)"""
    out = {}
    for (k, a, b, c, pv), w in lin(l-1).items():     # sum_S (l-|S|) mono(S) = l * lin(l-1)
        q, rem = divmod(w*l, l-k); assert rem == 0
        out[(k, a, b, c, pv)] = out.get((k, a, b, c, pv), 0) + q
    out[(l, 0, 0, 0, l)] = 2
    return out

def mul(P, Q):
    R = {}
    for (k, a, b, c, v), w in P.items():
        for (k2, a2, b2, c2, v2), w2 in Q.items():
            key = (k+k2, a+a2, b+b2, c+c2, v+v2)
            R[key] = R.get(key, 0) + w*w2
    return R

def parts(n, mn):  # partitions of n into parts >= mn (non-increasing)
    if n == 0: yield (); return
    for p in range(min(n, 10**9), mn-1, -1):
        for rest in parts(n-p, mn):
            if not rest or rest[0] <= p: yield (p,) + rest

def L2_coeffs(n):
    """a_k = E C(T,k), k=0..n, exact"""
    Wt = W(n, 0, 0, 0)
    a = [Fr(0)]*(n+1); Ptot = Fr(0)
    for half in parts(n//2, 2):
        lam = [2*h for h in half]
        mult = {}
        for l in lam: mult[l] = mult.get(l, 0) + 1
        cnt = math.factorial(n)
        den = math.prod(2*l for l in lam) * math.prod(math.factorial(v) for v in mult.values())
        P = Fr(cnt*2**len(lam), den*Wt); Ptot += P
        poly = {(0, 0, 0, 0, 0): 1}
        for l in lam: poly = mul(poly, cyc(l))
        row = [0]*(n+1)
        for (k, A, B, C, v), w in poly.items():
            row[k] += w*W(n-v, A, B, C)
        for k in range(n+1): a[k] += P*Fr(row[k], Wt)
    assert Ptot == 1
    return a

def kappa2_closed(n, L):
    p_adj = Fr(L*(L-1), (n-1)*(n-2))
    p_dis = Fr(math.comb(n*L//2, 2) - n*math.comb(L, 2), 3*math.comb(n, 4))
    EC2 = n*math.comb(n-1, 2)*p_adj**2 + 3*math.comb(n, 4)*p_dis**2
    return 2*EC2 - Fr(n*L*L, 2*(n-1))**2

r90_rho = {6: 1.339, 8: 1.754, 10: 2.004}   # r90 brute force (exact enumeration)
print('  n   rho      rho/n    arg(zero)/pi   kappa3')
rows = []
for n in range(6, 37, 2):
    a = L2_coeffs(n)
    assert a[0] == 1 and a[1] == Fr(2*n, n-1)                       # kappa1 = nL^2/(2(n-1))
    assert 2*(a[2] - a[1]**2/2) == kappa2_closed(n, 2)              # kappa2 closed form
    k3 = 6*(a[3] - a[1]*a[2] + a[1]**3/3)                           # 3rd factorial cumulant
    rts = mp.polyroots([mp.mpf(x.numerator)/x.denominator for x in reversed(a)], maxsteps=600, extraprec=600)
    z = min(rts, key=abs); rho = float(abs(z))
    if n in r90_rho: assert abs(rho - r90_rho[n]) < 1e-3, (n, rho)
    rows.append((n, rho))
    print(f' {n:3d} {rho:8.4f} {rho/n:8.4f}   {float(mp.arg(z)/mp.pi):+.4f}     {float(k3):.5f}')
# rho grows linearly in n at fixed L=2 (no O(L) barrier); rho/n increasing toward ~0.2 here
assert all(r2 > r1 for (_, r1), (_, r2) in zip(rows, rows[1:]))
assert rows[-1][1]/rows[-1][0] > 0.15
print('\nALL ASSERTS PASSED')

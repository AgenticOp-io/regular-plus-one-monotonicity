"""r90: R2* gap 4 -- factorial cumulants kappa_k of T=|F1 cap F2|, F1,F2 iid nu_L.
Run: python -I scripts/r90_gap4.py   (asserts must pass; ~1 min)

A. exact nu_L enumeration (n<=10), exact law of T (Fractions), all factorial cumulants k<=K;
   exact checks of kappa1 and of the kappa2 closed form.
B. Caratheodory bound (PROVED lemma, r90 sec 2) checked: |kappa_k|/k! <= 2A/R^k and the R2* tail bound,
   with R<rho (rho = nearest zero of E x^T, numpy roots = NUMERICS) and A = log E(1+R)^T.
C. L=1 exact for all n: E C(T,k) = E[(1/(2S))^k]/k!, S~Beta(m+1/2,1/2), so kappa_k = cumulants of 1/(2S);
   asymptotics kappa_k ~ (k-1)!/(2 n^k), nearest zero rho/n (mpmath)."""
import math
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp

K = 14

def pms_masks(n):
    idx = {}; c = 0
    for a in range(n):
        for b in range(a+1, n):
            idx[(a, b)] = c; c += 1
    out = []
    def rec(avail, m):
        if not avail: out.append(m); return
        a = avail[0]
        for b in avail[1:]:
            rec([v for v in avail if v != a and v != b], m | (1 << idx[(a, b)]))
    rec(list(range(n)), 0)
    return out, idx

def nu(n, L):
    """multiset {union graph mask: number of ordered L-tuples of pairwise disjoint PMs}"""
    P, idx = pms_masks(n); cnt = {}
    def rec(j, used):
        if j == L: cnt[used] = cnt.get(used, 0) + 1; return
        for m in P:
            if m & used == 0: rec(j+1, used | m)
    rec(0, 0)
    return cnt, idx

def cycle_type(mask, idx):
    adj = {}
    for (a, b), i in idx.items():
        if mask >> i & 1: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    seen = set(); out = []
    for s in adj:
        if s in seen: continue
        stack = [s]; seen.add(s); size = 0
        while stack:
            v = stack.pop(); size += 1
            for w in adj[v]:
                if w not in seen: seen.add(w); stack.append(w)
        out.append(size)
    return tuple(sorted(out))

def T_law(cnt, idx, L):
    keys = list(cnt); A = np.array(keys, dtype=np.uint64); c = np.array([cnt[k] for k in keys], dtype=np.int64)
    tmax = max(bin(k).count('1') for k in keys); hist = [0]*(tmax+1)
    if L == 2:  # S_n-classes of 2-regular graphs = cycle types (complete invariant); E x^T is class-invariant in F1
        cls = {}
        for k in keys: cls.setdefault(cycle_type(k, idx), []).append(k)
        for members in cls.values():
            w = sum(cnt[k] for k in members)
            row = np.bitwise_count(np.uint64(members[0]) & A)
            for t in range(tmax+1): hist[t] += w*int(c[row == t].sum())
    else:
        for s in range(0, len(A), 512):
            B = np.bitwise_count(A[s:s+512, None] & A[None, :]); cs = c[s:s+512]
            for t in range(tmax+1): hist[t] += int(cs @ ((B == t).astype(np.int64) @ c))
    Z = sum(hist)
    return [Fr(h, Z) for h in hist]

def log_coeffs(a, K):
    """a = coefficients of f(1+u) in u (a0=1); returns l_k=[u^k] log f(1+u)=kappa_k/k!"""
    l = [Fr(0)]*(K+1)
    for k in range(1, K+1):
        l[k] = a[k] - sum((j*l[j]*a[k-j] for j in range(1, k)), Fr(0))/k
    return l

def fm(dist, K):  # E C(T,k)
    return [sum(p*math.comb(t, k) for t, p in enumerate(dist)) for k in range(K+1)]

def kappa2_closed(n, L):
    """any S_n-invariant law of L-regular graphs: adjacent-pair and disjoint-pair probabilities are forced"""
    p_adj = Fr(L*(L-1), (n-1)*(n-2))
    p_dis = Fr(math.comb(n*L//2, 2) - n*math.comb(L, 2), 3*math.comb(n, 4))
    EC2 = n*math.comb(n-1, 2)*p_adj**2 + 3*math.comb(n, 4)*p_dis**2
    k1 = Fr(n*L*L, 2*(n-1))
    return 2*EC2 - k1**2

print('== A/B: exact nu_L x nu_L, factorial cumulants, nearest zero, Caratheodory checks')
print(' n  L  #graphs  P(T=0)        rho      rho*L/n   max_k |l_k| n^(k-1)/L^(k+1) (k=3..8)')
summary = []
for n, L in [(6, 2), (6, 3), (8, 1), (8, 2), (8, 3), (8, 4), (10, 1), (10, 2)]:
    cnt, idx = nu(n, L)
    assert all(bin(k).count('1') == n*L//2 for k in cnt)
    dist = T_law(cnt, idx, L)
    assert sum(dist) == 1
    a = fm(dist, K); l = log_coeffs(a, K)
    assert l[1] == Fr(n*L*L, 2*(n-1)), (n, L)                    # kappa1 exact
    assert 2*l[2] == kappa2_closed(n, L), (n, L)                  # kappa2 closed form exact
    roots = np.roots([float(p) for p in reversed(dist)])
    rho = float(min(abs(roots - 1)))
    # Caratheodory: Re log f <= A on |u|=R, f zero-free on |u|<=R  =>  |l_k| <= 2A/R^k  (lemma C)
    for frac in (0.5, 0.9):
        R = frac*rho
        A = math.log(sum(float(p)*(1+R)**t for t, p in enumerate(dist)))   # >= log max_{|u|=R}|f(1+u)|
        for k in range(1, K+1):
            assert abs(float(l[k])) <= 2*A/R**k*(1+1e-9), (n, L, k, frac)
        for s in (0.25, 0.5):           # tail of R2*: log f(1+u)-u l1-u^2 l2 at real u=s*R
            u = s*R
            tail = math.log(sum(float(p)*(1+u)**t for t, p in enumerate(dist))) - u*float(l[1]) - u*u*float(l[2])
            assert abs(tail) <= 2*A*s**3/(1-s)*(1+1e-9), (n, L, frac, s)
    ratio = [float(abs(l[k]))*n**(k-1)/L**(k+1) for k in range(3, 9)]
    summary.append((n, L, rho))
    print(f'{n:2d} {L:2d} {len(cnt):7d}  {float(dist[0]):.3e}  {rho:7.4f}  {rho*L/n:7.4f}   {max(ratio):.3g}')
    if L >= 2:
        print('      kappa3 =', l[3]*6, '=', f'{float(l[3]*6):.5f}', '; 5L^4/n^2 =', f'{5*L**4/n**2:.4f}')
# small-n: nearest zero sits at 0.3..0.5 n/L (or at x=0 when P(T=0)=0, i.e. 2*nL/2 > C(n,2) forces overlap)
for n, L, rho in summary:
    assert 0.3*n/L <= rho <= 0.5*n/L + 1e-9 or abs(rho - 1) < 1e-9, (n, L, rho)

print('\n== C: L=1 exact (one matching each)')
def L1_fm(n, K):
    m = n//2; out = []
    for k in range(K+1):
        r = Fr(1)
        for i in range(k): r *= Fr(n-2*i, n-2*i-1)
        out.append(r/(2**k*math.factorial(k)) if k <= m else Fr(0))
    return out
for n in (6, 8, 10):          # against enumeration
    cnt, idx = nu(n, 1); dist = T_law(cnt, idx, 1)
    assert fm(dist, n//2) == L1_fm(n, n//2), n
# Beta identity: prod_{i<k}(n-2i)/(n-2i-1) = E S^{-k}, S~Beta(m+1/2,1/2)  (checked by quadrature, n=10)
m = 5
for k in range(1, m):   # k=m has an integrable endpoint singularity; it is the same Gamma identity
    q = mp.quad(lambda v: 2*(1-v*v)**(m-0.5-k), [0, 1])/mp.beta(m+0.5, 0.5)   # s=1-v^2
    exact = 1
    for i in range(k): exact *= (10-2*i)/(10-2*i-1)
    assert abs(q - exact) < 1e-10, k
print(' E C(T,k) formula matches enumeration n=6,8,10; Beta identity ok')
print(' kappa_k * 2 n^k/(k-1)!  (-> 1 means kappa_k ~ (k-1)!/(2n^k)):')
for n in (50, 100, 200, 400):
    l = log_coeffs(L1_fm(n, 8), 8)
    rr = [float(l[k]*math.factorial(k))*2*n**k/math.factorial(k-1) for k in range(2, 9)]
    print(f'  n={n:3d}', ' '.join(f'{x:.4f}' for x in rr))
    if n == 400: assert all(0.9 < x < 1.3 for x in rr)
mp.mp.dps = 60
print(' nearest zero of E x^T, L=1:')
for n in (20, 40, 80):
    c = [mp.mpf(x.numerator)/x.denominator for x in L1_fm(n, n//2)]   # coefficients in u=x-1
    rts = mp.polyroots(list(reversed(c)), maxsteps=400, extraprec=400)
    rho = min(abs(r) for r in rts)
    print(f'  n={n:3d} rho={float(rho):.4f} rho/n={float(rho)/n:.4f}')
    assert 0.25*n < rho < 0.6*n
print('\n== D: Lemma P (all k): E C(T,k) <= (eL^2/2)^k/k! / P(D);  A(R) <= e R L^2/2 + log 1/P(D)')
# (i) q_s=1/((n-1)(n-3)..(n-2s+1)) <= (e/n)^s for all s<=n/2: worst s is n/2 (factors decrease)
for n in range(2, 2001, 2):
    lg = sum(math.log(n-2*j-1) for j in range(n//2))
    assert lg >= (n//2)*(math.log(n) - 1), n
# (ii) Dirac-greedy: PM(K_n - U) >= prod_{r=2i+2,step 2}^{n}(r-i) for U of max degree <= i-1 (brute force)
import itertools, random
rng = random.Random(90)
def pm_count(n, forb):
    def rec(av):
        if not av: return 1
        a = av[0]; return sum(rec([v for v in av if v not in (a, b)]) for b in av[1:] if (a, b) not in forb)
    return rec(list(range(n)))
for n in (6, 8, 10):
    for i in (1, 2, 3):
        if 2*i > n: continue
        for _ in range(20):
            deg = [0]*n; forb = set(); E = list(itertools.combinations(range(n), 2)); rng.shuffle(E)
            for a, b in E:
                if deg[a] < i-1 and deg[b] < i-1: forb.add((a, b)); deg[a] += 1; deg[b] += 1
            lb = math.prod(r-i for r in range(2*i+2, n+1, 2))
            assert pm_count(n, forb) >= lb, (n, i)
# (iii) the bound on log 1/P(D) and Lemma P on the exact small cases
def logPD_bound(n, L):  # sum_i [(i-1)(log(n/2i)+2) + log (2i-1)!!]  <= L(L+1)/2 log n + L(L-1)
    return sum((i-1)*(math.log(n/(2*i))+2) + math.log(math.prod(range(1, 2*i, 2))) for i in range(1, L+1))
for n, L in [(6, 2), (8, 2), (8, 3), (8, 4), (10, 2)]:
    cnt, idx = nu(n, L); dist = T_law(cnt, idx, L)
    dfact = math.prod(range(1, n, 2))
    PD = Fr(sum(cnt.values()), dfact**L)
    assert -math.log(PD) <= logPD_bound(n, L) <= L*(L+1)/2*math.log(n) + L*(L-1)
    a = fm(dist, n*L//2)
    for k in range(1, n*L//2+1):
        assert a[k] <= Fr(1)/PD * Fr(math.e*L*L/2)**k / math.factorial(k)
    for R in (0.5, 1.0, 2.0, 5.0):
        A = math.log(sum(float(p)*(1+R)**t for t, p in enumerate(dist)))
        assert A <= math.e*R*L*L/2 - math.log(PD)
    print(f' n={n} L={L}: log1/P(D)={-math.log(PD):.3f} <= bound {logPD_bound(n, L):.3f}; Lemma P holds all k')

print('\nALL ASSERTS PASSED')

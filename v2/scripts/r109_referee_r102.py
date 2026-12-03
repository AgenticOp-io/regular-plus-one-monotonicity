"""r109: adversarial referee of r102.   python -I v2/scripts/r109_referee_r102.py   (assert-pass, exact Fractions)
 1. W(S) = #{(M1,M2) ordered, S in M1 u M2}: brute force vs the claimed generating-function formula (own implementation:
    truncated multivariate series with Fractions).  n=6 all S; n=8 all S; n=10 sampled S (all types) with numpy.
 2. the 11 type transitions with multiplicities, checked on actual S (new-type multiset over all e not in S).
 3. p(S)>0  <=>  type valid (even cycles, max deg<=2): n=6 exhaustive.
 4. identities (2),(3),(4) in exact rationals on (6,2),(6,3),(8,2), u in {1/3,1,2}; same R definition as r96 (LSQ in mu_u).
 5. L=1 closed form Lambda(N)."""
import itertools, math, random
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
random.seed(1)

def pms(n):
    idx = {(a, b): k for k, (a, b) in enumerate((a, b) for a in range(n) for b in range(a+1, n))}
    out = []
    def rec(av, m):
        if not av: out.append(m); return
        a = av[0]
        for b in av[1:]: rec([v for v in av if v != a and v != b], m | (1 << idx[(a, b)]))
    rec(list(range(n)), 0); return out, idx
pc = lambda x: bin(x).count('1')

def type_of(S, inv, n):
    adj = [[] for _ in range(n)]
    for k in range(len(inv)):
        if S >> k & 1: a, b = inv[k]; adj[a].append(b); adj[b].append(a)
    if any(len(x) > 2 for x in adj): return None
    seen = [0]*n; t = [0]*5
    for v in range(n):
        if seen[v]: continue
        comp = [v]; seen[v] = 1; st = [v]
        while st:
            x = st.pop()
            for y in adj[x]:
                if not seen[y]: seen[y] = 1; st.append(y); comp.append(y)
        ne = sum(len(adj[x]) for x in comp)//2
        if ne == len(comp):
            if ne % 2: return None
            t[4] += 1
        elif ne == 0: t[0] += 1
        elif ne % 2 == 0: t[1] += 1
        elif ne == 1: t[2] += 1
        else: t[3] += 1
    return tuple(t)

# ---- claimed formula: W = 2^c i! e! o1! o3! [x_I^i x_E^e x_O1^o1 x_O3^o3] ((1-b)^2-a^2)^(-1/2) exp(-b - xI^2/2 + 2 xO3)
def W_formula(t):
    i, e, o1, o3, c = t; cap = (i, e, o1, o3)
    def mul(A, B):
        R = {}
        for ka, va in A.items():
            for kb, vb in B.items():
                k = tuple(x+y for x, y in zip(ka, kb))
                if all(x <= y for x, y in zip(k, cap)): R[k] = R.get(k, 0) + va*vb
        return R
    def add(A, B, s=1):
        R = dict(A)
        for k, v in B.items(): R[k] = R.get(k, 0) + s*v
        return R
    one = {(0, 0, 0, 0): Fr(1)}
    xI, xE, x1, x3 = ({tuple(1 if j == q else 0 for j in range(4)): Fr(1)} for q in range(4))
    def sc(A, s): return {k: v*s for k, v in A.items()}
    a = add(xI, sc(xE, 2)); b = sc(add(x1, x3), 2)
    def series(z, coef):         # sum_k coef(k) z^k, z has no constant term
        tot, pw = dict(one), dict(one)
        for k in range(1, sum(cap)+1):
            pw = mul(pw, z)
            if not pw: break
            tot = add(tot, sc(pw, coef(k)))
        return tot
    z = add(add(sc(b, 2), mul(b, b), -1), mul(a, a))          # 1-(1-b)^2+a^2 ... = 2b-b^2+a^2 ; ((1-b)^2-a^2) = 1 - z
    G = series(z, lambda k: Fr(math.comb(2*k, k), 4**k))      # (1-z)^(-1/2)
    ex = add(add(sc(b, -1), sc(mul(xI, xI), Fr(-1, 2))), sc(x3, 2))
    EX = series(ex, lambda k: Fr(1, math.factorial(k)))
    co = mul(G, EX).get(cap, Fr(0))
    v = co*math.factorial(i)*math.factorial(e)*math.factorial(o1)*math.factorial(o3)*2**c
    return v

from functools import lru_cache
@lru_cache(maxsize=None)
def Wp(t):
    # NB support of p is NOT just 'valid type': e.g. n=6, a 4-cycle + 2 isolated vertices is valid but uncompletable (W=0)
    return t is not None and min(t) >= 0 and W_formula(t) > 0
def moves(t):
    i, e, o1, o3, c = t
    return [(i*(i-1)//2, (i-2, e, o1+1, o3, c)), (2*i*e, (i-1, e-1, o1, o3+1, c)), (2*i*o1, (i-1, e+1, o1-1, o3, c)),
            (2*i*o3, (i-1, e+1, o1, o3-1, c)), (2*e*(e-1), (i, e-2, o1, o3+1, c)), (4*e*o1, (i, e, o1-1, o3, c)),
            (4*e*o3, (i, e, o1, o3-1, c)), (2*o1*(o1-1), (i, e, o1-2, o3+1, c)), (4*o1*o3, (i, e, o1-1, o3, c)),
            (2*o3*(o3-1), (i, e, o1, o3-1, c)), (o3, (i, e, o1, o3-1, c+1))]

# ---- 1-3. brute force over ordered disjoint pairs
def pairs_F(n):
    P, idx = pms(n)
    Fs = [m1 | m2 for m1 in P for m2 in P if m1 & m2 == 0]
    return Fs, idx
def table(Fs):
    tab = Counter()
    for F in Fs:
        bits = [1 << k for k in range(F.bit_length()) if F >> k & 1]
        sub = [0]
        for b in bits: sub += [s | b for s in sub]
        tab.update(sub)
    return tab

for n in (6, 8):
    Fs, idx = pairs_F(n); inv = {k: e for e, k in idx.items()}; E = len(idx)
    tab = table(Fs); W0 = len(Fs); bytype = {}
    for S, w in tab.items():
        t = type_of(S, inv, n); assert t is not None
        bytype.setdefault(t, set()).add(w)
    for t, ws in bytype.items():
        assert len(ws) == 1; assert W_formula(t) == ws.pop(), (n, t)
    print(f'n={n}: W formula == brute force for all {len(tab)} S ({len(bytype)} types), total pairs {W0}')
    # transitions on every S
    for S, w in tab.items():
        t = type_of(S, inv, n); got = Counter()
        for k in range(E):
            if S >> k & 1: continue
            t2 = type_of(S | 1 << k, inv, n)
            assert Wp(t2) == ((S | 1 << k) in tab)
            if Wp(t2): got[t2] += 1
        want = Counter()
        for m, t2 in moves(t):
            if m > 0 and Wp(t2): want[t2] += m
        assert got == want, (n, t, got, want)
    print(f'n={n}: 11-move multiplicities exact on all S (support = valid type and W>0)')
    if n == 6:
        unc = 0   # p>0 <=> valid type, exhaustive over all 2^15 subsets
        for S in range(1 << E):
            t = type_of(S, inv, n); assert Wp(t) == (S in tab), S
            if t is not None and S not in tab: unc += 1
        print(f'n=6: support of p == {{valid type and W>0}} over all 2^15 subsets; {unc} valid-type S are uncompletable (W=0)')

# n=10 sampled, vectorised
n = 10; Fs, idx = pairs_F(n); inv = {k: e for e, k in idx.items()}; E = len(idx)
Fa = np.array(Fs, dtype=np.uint64); print(f'n=10: {len(Fs)} ordered disjoint pairs')
def Wbf(S): return int(np.count_nonzero((Fa & np.uint64(S)) == np.uint64(S)))
# sample S as subsets of random F (so they are in the support), several per type
samples = {}
for _ in range(3000):
    F = random.choice(Fs); es = [k for k in range(E) if F >> k & 1]
    S = sum(1 << k for k in random.sample(es, random.randint(0, 10)))
    t = type_of(S, inv, n); samples.setdefault(t, []).append(S)
for t, L_ in samples.items():
    for S in L_[:2]:
        assert Wbf(S) == W_formula(t), (t, S)
    S = L_[0]; got = Counter()
    for k in range(E):
        if S >> k & 1: continue
        t2 = type_of(S | 1 << k, inv, n)
        assert Wp(t2) == (Wbf(S | 1 << k) > 0)
        if Wp(t2): got[t2] += 1
    want = Counter()
    for m, t2 in moves(t):
        if m > 0 and Wp(t2): want[t2] += m
    assert got == want
print(f'n=10: W formula, type-invariance and moves checked on {len(samples)} types')

# ---- 4. identities, exact rationals, r96/r99 definitions
def nu(n, L):
    P, idx = pms(n); cnt = Counter()
    def rec(j, used):
        if j == L: cnt[used] += 1; return
        for m in P:
            if m & used == 0: rec(j+1, used | m)
    rec(0, 0); return cnt, idx
for (n, L) in [(6, 2), (6, 3), (8, 2)]:
    cnt, idx = nu(n, L); tab = table_ = Counter()
    for F, w in cnt.items():
        bits = [1 << k for k in range(F.bit_length()) if F >> k & 1]; sub = [0]
        for b in bits: sub += [s | b for s in sub]
        for s in sub: tab[s] += w
    Z = sum(cnt.values()); E = n*(n-1)//2
    p = {s: Fr(v, Z) for s, v in tab.items()}
    a = Counter()
    for s, v in p.items(): a[pc(s)] += v*v
    for u in (Fr(1, 3), Fr(1), Fr(2)):
        keys = list(p); wt = [u**pc(s)*p[s]**2 for s in keys]; tot = sum(wt); wt = [x/tot for x in wt]
        N = [pc(s) for s in keys]
        lam = [u*sum((p.get(s | 1 << e, 0)/p[s])**2 for e in range(E) if not s >> e & 1) for s in keys]
        EX = lambda f: sum(w*f(i) for i, w in enumerate(wt))
        m = EX(lambda i: N[i]); assert m == EX(lambda i: lam[i])                      # GNZ mean
        vN = EX(lambda i: (N[i]-m)**2); c = -EX(lambda i: (lam[i]-m)*(N[i]-m))/vN     # LSQ slope: Lam = lam0 - c N + R
        lam0 = m + c*m; R = [lam[i]-lam0+c*N[i] for i in range(len(keys))]
        assert EX(lambda i: R[i]) == 0 and EX(lambda i: R[i]*(N[i]-m)) == 0
        h = [(N[i]-m)**2-N[i] for i in range(len(keys))]; Eh = EX(lambda i: h[i])
        # (2)
        for k in set(N):
            ws = sum(wt[i] for i in range(len(keys)) if N[i] == k)
            cm = sum(wt[i]*lam[i] for i in range(len(keys)) if N[i] == k)/ws
            assert cm == u*(k+1)*a[k+1]/a[k]
        # (3) Cov(R,h)=Cov(E[R|N],h)
        cond = {}
        for k in set(N):
            ws = sum(wt[i] for i in range(len(keys)) if N[i] == k)
            cond[k] = sum(wt[i]*R[i] for i in range(len(keys)) if N[i] == k)/ws
        assert EX(lambda i: R[i]*(h[i]-Eh)) == EX(lambda i: cond[N[i]]*(h[i]-Eh))
        # (4) kappa_[3] identity, plus the intermediate steps
        f2 = EX(lambda i: N[i]*(N[i]-1)); f3 = EX(lambda i: N[i]*(N[i]-1)*(N[i]-2))
        k2 = f2-m*m; k3f = f3-3*f2*m+2*m**3
        assert k2 == EX(lambda i: (lam[i]-m)*(N[i]-m)) == -c*m/(1+c)
        assert k3f == EX(lambda i: (lam[i]-m)*(h[i]-Eh))                              # Cov(Lam,h) (r96 s2)
        covRh = EX(lambda i: R[i]*(h[i]-Eh))
        assert k3f == (2*c*c*m/(1+c)+covRh)/(1+c)
        if (n, L, u) == (8, 2, Fr(1, 3)):   # same c as r96 s3: c_pair = u[2(L-1)(n-1)-L^2]/((n-1)(n-3)); r96 quotes LSQ .0865 vs .0857
            cp = u*(2*(L-1)*(n-1)-L*L)/Fr((n-1)*(n-3)); assert abs(float(c/cp)-1) < 0.02, (float(c), float(cp))
    print(f'(n,L)=({n},{L}): identities (2),(3),(4) and kappa_[2]=-cm/(1+c) hold exactly for u=1/3,1,2')

# ---- 5. L=1
for n in (8, 12):
    K = n//2; u = Fr(2, 3); aN = []; pN = Fr(1); mN = 1
    for k in range(K+1):
        aN.append(mN*pN*pN); mN = mN*math.comb(n-2*k, 2)//(k+1); pN = pN/(n-2*k-1) if k < K else pN
    w = [aN[k]*u**k for k in range(K+1)]
    for k in range(K): assert w[k+1]*(k+1) == w[k]*u*Fr(n-2*k, 2*(n-2*k-1))             # GNZ with claimed Lambda(N)
print('L=1: Lambda(N)=u(n-2N)/(2(n-2N-1)) satisfies GNZ exactly')
print('ALL ASSERTS PASSED')

"""r102: test of r96/r99's (Lam) on the S-gas mu_u(S) ~ u^|S| p(S)^2.   python -I v2/scripts/r102_lam.py
A. L=2 exact "type-vector" formula for p(S) (closed EGF), checked against brute-force nu_2 at n=4,6,8 (all S) and
   against direct Lambda(S) at n=6,8.
B. Exact identities (all L): E[Lambda|N] = u E(T)_{N+1}/E(T)_N;  Cov(R,h) = Cov(E[R|N],h);
   kappa_[3] = (2c^2 m/(1+c) + Cov(R,h))/(1+c).  Checked on brute-force tables (6,2),(6,3),(8,2).
C. L=2, n up to 320 (float evaluation of the exact formula): sd(R)/c^2 grows ~ sqrt(n) -> (Lam) is false;
   sd(E[R|N]) n^2/L^2 and kappa_[3] n^2 stay bounded.
D. L=1 (exact rationals): Lambda is a function of N, sd(R)/c^2 grows ~ n; sd(R) n^2 -> 0."""
import math, itertools
from fractions import Fraction as Fr
from functools import lru_cache
import numpy as np

# ---------------------------------------------------------------- brute force (as r96)
def pms(n):
    idx = {}; c = 0
    for a in range(n):
        for b in range(a+1, n): idx[(a, b)] = c; c += 1
    out = []
    def rec(av, m):
        if not av: out.append(m); return
        a = av[0]
        for b in av[1:]: rec([v for v in av if v != a and v != b], m | (1 << idx[(a, b)]))
    rec(list(range(n)), 0)
    return out, idx

def nu(n, L):
    P, idx = pms(n); cnt = {}
    def rec(j, used):
        if j == L: cnt[used] = cnt.get(used, 0) + 1; return
        for m in P:
            if m & used == 0: rec(j+1, used | m)
    rec(0, 0)
    return cnt, idx

def ptable(cnt, exact=False):
    Z = sum(cnt.values()); tab = {}
    for F, w in cnt.items():
        bits = [1 << i for i in range(F.bit_length()) if F >> i & 1]
        sub = [0]
        for b in bits: sub += [s | b for s in sub]
        for s in sub: tab[s] = tab.get(s, 0) + w
    return {s: (Fr(v, Z) if exact else v/Z) for s, v in tab.items()}, Z

pc = lambda x: bin(x).count('1')

# ---------------------------------------------------------------- L=2 type vector
# F = union of 2 disjoint PMs = 2-factor with even cycles, weight 2^{#cycles}.  S (max deg<=2, no odd cycle) has
# type (i,e,o1,o3,c): i isolated vertices, e paths of even length>=2, o1 single edges, o3 paths of odd length>=3,
# c (even) cycles.  W(S) = #ordered disjoint PM pairs with S in M1 u M2 = 2^c i! e! o1! o3! [x_I^i x_E^e x_O1^o1 x_O3^o3] exp(C),
#   exp(C) = ((1-b)^2-a^2)^{-1/2} exp(-b - x_I^2/2 + 2 x_O3),  a = x_I + 2 x_E,  b = 2(x_O1 + x_O3)   (derivation in note).
def type_of(S, idx, n):
    inv = {i: e for e, i in idx.items()}
    adj = [[] for _ in range(n)]
    for i in range(len(inv)):
        if S >> i & 1:
            a, b = inv[i]; adj[a].append(b); adj[b].append(a)
    if any(len(x) > 2 for x in adj): return None
    seen = [False]*n; t = [0, 0, 0, 0, 0]
    for v in range(n):
        if seen[v]: continue
        comp = []; st = [v]; seen[v] = True
        while st:
            x = st.pop(); comp.append(x)
            for y in adj[x]:
                if not seen[y]: seen[y] = True; st.append(y)
        ne = sum(len(adj[x]) for x in comp)//2
        if ne == len(comp):                      # cycle
            if ne % 2: return None
            t[4] += 1
        elif ne == 0: t[0] += 1
        elif ne % 2 == 0: t[1] += 1
        elif ne == 1: t[2] += 1
        else: t[3] += 1
    return tuple(t)

def make_W(n, smax, num=float):
    """returns Wseg(i,e,o1,o3) (number type `num`; exact if num=Fr) for i<=n, o1+o3<=smax"""
    jmax = (n + smax)//2 + 2
    fact = [math.factorial(k) for k in range(n + smax + 3)]
    # phi[j][s] = [b^s] (1-b)^{-2j-1} e^{-b}
    phi = [[sum(num(math.comb(2*j+q, q)*(-1)**(s-q))/fact[s-q] for q in range(s+1)) for s in range(smax+1)] for j in range(jmax+1)]
    @lru_cache(maxsize=None)
    def Opart(j, o1, o3):
        return sum(num(2**r)/fact[r]*phi[j][o1+o3-r]*num(2**(o1+o3-r)*math.comb(o1+o3-r, o1)) for r in range(o3+1))
    @lru_cache(maxsize=None)
    def coef(i, e, o1, o3):
        tot = num(0)
        for t in range((i+e)//2 + 1):
            twoj = i + e - 2*t
            if twoj % 2 or twoj < e: continue
            j = twoj//2
            if num is float:   # same term, overflow-safe
                tot += math.comb(2*j, j)/4**j*float(math.comb(2*j, e)*2**e)*(-1)**t*math.exp(-t*math.log(2)-math.lgamma(t+1))*Opart(j, o1, o3)
            else:
                tot += num(math.comb(2*j, j))/num(4**j)*num(math.comb(2*j, e)*2**e)*num((-1)**t)/num(2**t*fact[t])*Opart(j, o1, o3)
        return tot
    return coef, fact

def W2_exact(tp, n):
    i, e, o1, o3, c = tp
    coef, fact = make_W(n, o1+o3+2, Fr)
    v = coef(i, e, o1, o3)*fact[i]*fact[e]*fact[o1]*fact[o3]*2**c
    assert v.denominator == 1
    return int(v)

# transitions: (count(t), new type) for every edge e not in S with p(S+e)>0
def moves(t):
    i, e, o1, o3, c = t
    return [(i*(i-1)//2, (i-2, e, o1+1, o3, c)), (2*i*e, (i-1, e-1, o1, o3+1, c)), (2*i*o1, (i-1, e+1, o1-1, o3, c)),
            (2*i*o3, (i-1, e+1, o1, o3-1, c)), (2*e*(e-1), (i, e-2, o1, o3+1, c)), (4*e*o1, (i, e, o1-1, o3, c)),
            (4*e*o3, (i, e, o1, o3-1, c)), (2*o1*(o1-1), (i, e, o1-2, o3+1, c)), (4*o1*o3, (i, e, o1-1, o3, c)),
            (2*o3*(o3-1), (i, e, o1, o3-1, c)), (o3, (i, e, o1, o3-1, c+1))]

print('== A. L=2 type-vector formula vs brute force')
for n in (4, 6, 8):
    cnt, idx = nu(n, 2); Z = sum(cnt.values())
    assert W2_exact((n, 0, 0, 0, 0), n) == Z, (n, Z)
    p, _ = ptable(cnt)
    byt = {}
    for s, v in p.items():
        tp = type_of(s, idx, n); assert tp is not None
        byt.setdefault(tp, set()).add(round(v*Z))
    for tp, vals in byt.items():
        assert len(vals) == 1 and vals.pop() == W2_exact(tp, n), (n, tp)
    print(f'n={n}: W(empty)={Z}, {len(byt)} types, p(S) = W(type)/W(empty) exact for all {len(p)} S')

# direct Lambda vs type Lambda (n=6,8)
for n in (6, 8):
    cnt, idx = nu(n, 2); p, Z = ptable(cnt); E = n*(n-1)//2
    Wt = {}
    def Wf(t):
        if min(t) < 0: return 0
        if t not in Wt: Wt[t] = W2_exact(t, n)
        return Wt[t]
    for s, v in p.items():
        t = type_of(s, idx, n)
        lam_dir = sum((p.get(s | 1 << e, 0.0)/v)**2 for e in range(E) if not s >> e & 1)
        lam_typ = sum(k*(Wf(t2)/Wf(t))**2 for k, t2 in moves(t) if k > 0)
        assert abs(lam_dir-lam_typ) <= 1e-9*lam_dir, (n, t, lam_dir, lam_typ)
    print(f'n={n}: Lambda(S)/u from type transitions == direct, all S')

# ---------------------------------------------------------------- B. exact identities on brute-force tables
def stats_from(wt, N, lam):
    """weighted LSQ lam = lam0 - c N + R, and everything else"""
    m = wt@N; vN = wt@(N-m)**2
    c = -(wt@((lam-wt@lam)*(N-m)))/vN; lam0 = wt@lam + c*m
    R = lam-lam0+c*N
    h = (N-m)**2-N; hc = h-wt@h
    m2 = wt@(N*(N-1)); m3 = wt@(N*(N-1)*(N-2)); k3 = m3-3*m2*m+2*m**3
    Ns = np.unique(N); condR = np.zeros_like(R)
    for k in Ns:
        sel = N == k; condR[sel] = (wt[sel]@R[sel])/wt[sel].sum()
    return dict(m=m, c=c, sdR=math.sqrt(wt@R**2), sdRc=math.sqrt(wt@condR**2), covRh=wt@(R*hc),
                covRch=wt@(condR*hc), k3=k3, sdh=math.sqrt(wt@hc**2), condR=condR, R=R)

print('\n== B. exact identities (brute-force tables)')
for (n, L) in [(6, 2), (6, 3), (8, 2)]:
    cnt, idx = nu(n, L); E = n*(n-1)//2; p, Z = ptable(cnt)
    a = np.zeros(E+1)
    for s, v in p.items(): a[pc(s)] += v*v                 # a_k = E C(T,k)
    for u in (0.3, 1.0, 2.0):
        keys = list(p); wt = np.array([u**pc(s)*p[s]**2 for s in keys]); wt /= wt.sum()
        N = np.array([pc(s) for s in keys], float)
        lam = np.array([u*sum((p.get(s | 1 << e, 0.0)/p[s])**2 for e in range(E) if not s >> e & 1) for s in keys])
        st = stats_from(wt, N, lam)
        # E[Lambda | N=k] = u (k+1) a_{k+1}/a_k = u E(T)_{k+1}/E(T)_k
        for k in np.unique(N).astype(int):
            sel = N == k; cm = (wt[sel]@lam[sel])/wt[sel].sum()
            assert abs(cm-u*(k+1)*a[k+1]/a[k]) < 1e-9*(1+cm), (n, L, u, k)
        assert abs(st['covRh']-st['covRch']) < 1e-12
        c, m = st['c'], st['m']
        assert abs(st['k3']-(2*c*c*m/(1+c)+st['covRh'])/(1+c)) < 1e-10*(1+abs(st['k3']))
    print(f'(n,L)=({n},{L}): E[Lambda|N]=u E(T)_(N+1)/E(T)_N, Cov(R,h)=Cov(E[R|N],h), kappa_[3]=(2c^2m/(1+c)+Cov(R,h))/(1+c)  OK')

# ---------------------------------------------------------------- C. L=2 at large n
def gas_L2(n, u, Nmax, num=float):
    smax = Nmax + 3
    coef, fact = make_W(n, smax, num)
    lf = [math.lgamma(k+1) for k in range(n+smax+3)]
    W0 = coef(n, 0, 0, 0)
    def logW(t):    # log(W(t)/W(empty))
        i, e, o1, o3, c = t
        if min(t) < 0: return None
        v = coef(i, e, o1, o3)
        if v <= 0: return None
        return math.log(v/W0) + lf[i]+lf[e]+lf[o1]+lf[o3]-lf[n] + c*math.log(2)
    # labelled structure counts: V![y^V] y-EGFs, V = non-isolated vertices <= 2 Nmax + 2
    Vm = 2*Nmax + 2
    # shortcut: float EGF products (relative error ~1e-15 per term); exact counts checked against brute force in part A
    PE = np.zeros(Vm+1); PO3 = np.zeros(Vm+1); PO1 = np.zeros(Vm+1); CY = np.zeros(Vm+1)
    for l in range(1, Vm):
        if l % 2 == 0: PE[l+1] = 0.5
        elif l == 1: PO1[2] = 0.5
        else: PO3[l+1] = 0.5
    for k in range(4, Vm+1, 2): CY[k] = 1/(2*k)
    mul = lambda A, B: np.convolve(A, B)[:Vm+1]
    def powers(base, kmax):
        out = [np.eye(1, Vm+1)[0]]
        for _ in range(kmax): out.append(mul(out[-1], base))
        return out
    pE, pO1, pO3, pC = powers(PE, Nmax), powers(PO1, Nmax), powers(PO3, Nmax), powers(CY, Nmax)
    lfV = [math.lgamma(V+1) for V in range(Vm+1)]
    states = []
    for o1 in range(Nmax+1):
        for e in range((Nmax-o1)//2+1):
            A1 = mul(pO1[o1], pE[e])
            for o3 in range((Nmax-o1-2*e)//3+1):
                A2 = mul(A1, pO3[o3])
                for c in range((Nmax-o1-2*e-3*o3)//4+1):
                    poly = mul(A2, pC[c])
                    lden = math.lgamma(e+1)+math.lgamma(o1+1)+math.lgamma(o3+1)+math.lgamma(c+1)
                    for V in range(min(Vm, n)+1):
                        if poly[V] <= 0: continue
                        N = V - e - o1 - o3
                        if N > Nmax: continue
                        lcnt = math.log(poly[V]) + lfV[V] - lden + math.lgamma(n+1)-math.lgamma(V+1)-math.lgamma(n-V+1)
                        states.append(((n-V, e, o1, o3, c), N, lcnt))
    lw = []; lam = []; Ns = []
    for t, N, cs in states:
        lg = logW(t)
        if lg is None: continue
        lw.append(cs + N*math.log(u) + 2*lg)
        s = 0.0
        for k, t2 in moves(t):
            if k > 0:
                l2 = logW(t2)
                if l2 is not None: s += k*math.exp(2*(l2-lg))
        lam.append(u*s); Ns.append(N)
    lw = np.array(lw); wt = np.exp(lw-lw.max()); wt /= wt.sum()
    N = np.array(Ns, float); lam = np.array(lam)
    top = wt[N == Nmax].sum()
    # GNZ check below the truncation level: E[N g(N-1)] = E[Lambda g(N)] with g = 1[N=k]
    for k in range(min(6, Nmax-1)):
        assert abs(wt[N == k+1].sum()*(k+1) - wt[N == k]@lam[N == k]) < 1e-9, (n, u, k)
    return wt, N, lam, top

print('\n== C. L=2, exact formula evaluated in floats, truncated at N<=Nmax (tail mass printed)')
# whole pipeline (counts, weights, Lambda) vs brute force at n=6,8 (no truncation: Nmax = nL/2)
for n in (6, 8):
    cnt, idx = nu(n, 2); E = n*(n-1)//2; p, Z = ptable(cnt)
    for u in (0.3, 1.0, 2.0):
        keys = list(p); wt = np.array([u**pc(s)*p[s]**2 for s in keys]); wt /= wt.sum()
        N = np.array([pc(s) for s in keys], float)
        lam = np.array([u*sum((p.get(s | 1 << e, 0.0)/p[s])**2 for e in range(E) if not s >> e & 1) for s in keys])
        A = stats_from(wt, N, lam); w2, N2, l2, _ = gas_L2(n, u, n)
        B = stats_from(w2, N2, l2)
        for key in ('m', 'c', 'sdR', 'sdRc', 'k3', 'covRh'):
            assert abs(A[key]-B[key]) < 1e-9*(1+abs(A[key])), (n, u, key, A[key], B[key])
print('type-vector gas == brute-force gas at n=6,8 (m, c, sd(R), sd(E[R|N]), kappa_[3], Cov(R,h))')
L = 2
rows = []
for u in (0.5, 1.0, 2.0):
    for n in (20, 40, 80, 160, 320):
        Nmax = 22 if u < 2 else 30
        wt, N, lam, top = gas_L2(n, u, Nmax)
        assert top < 1e-12
        st = stats_from(wt, N, lam); c = st['c']
        rows.append((u, n, st))
        print(f'u={u} n={n:4d} m={st["m"]:.4f} c={c:.3e} c*n/(2u(L-1))={c*n/(2*u):.3f} sd(R)/c^2={st["sdR"]/c**2:8.3f} '
              f'sd(R)n^1.5={st["sdR"]*n**1.5:.4f} sd(E[R|N])/c^2={st["sdRc"]/c**2:.4f} k3*n^2={st["k3"]*n*n:.4f} '
              f'Cov(R,h)n^2={st["covRh"]*n*n:.4f} tail={top:.1e}')
    # growth exponent of sd(R)/c^2 between the last two n
    r1 = [s for (uu, nn, s) in rows if uu == u]
    ex = math.log((r1[-1]['sdR']/r1[-1]['c']**2)/(r1[-2]['sdR']/r1[-2]['c']**2))/math.log(2)
    print(f'   u={u}: d log(sd(R)/c^2)/d log n (n=160->320) = {ex:.3f}')
    assert 0.4 < ex < 0.6          # (Lam) fails: ratio ~ sqrt(n)
    assert r1[-1]['sdRc']/r1[-1]['c']**2 < 2*r1[-2]['sdRc']/r1[-2]['c']**2   # conditional part does not blow up

# float vs exact rational at n=20 (cancellation check of the float W evaluation)
worst = 0.0
for n in (20, 80, 320):
    coefF, f1 = make_W(n, 14, float); coefX, f2 = make_W(n, 14, Fr)
    for t in [(n, 0, 0, 0), (n-6, 0, 3, 0), (n-9, 1, 3, 0), (n-12, 2, 1, 1), (n-12, 0, 3, 2), (n-8, 0, 4, 0), (n-26, 2, 6, 3), (n-24, 0, 12, 0)]:
        if t[0] < 0 or t[0]+3*t[1]+2*t[2]+4*t[3] > n: continue          # no such S
        a, b = coefF(*t), float(coefX(*t)); assert b > 0; worst = max(worst, abs(a-b)/b)
assert worst < 1e-11
print(f'float W evaluation agrees with exact rationals at n=20,80,320 (worst rel. err {worst:.1e})')

# ---------------------------------------------------------------- D. L=1 exact
print('\n== D. L=1 (exact rationals): Lambda(N) = u (n-2N)/(2(n-2N-1)), a_N = #N-matchings * p_N^2')
for u in (Fr(1, 2), Fr(1), Fr(2)):
    prev = None
    for n in (20, 40, 80, 160):
        K = n//2; a = []; pN = Fr(1); mN = 1
        for k in range(K+1):
            a.append(mN*pN*pN)
            mN = mN*math.comb(n-2*k, 2)//(k+1); pN = pN/(n-2*k-1) if k < K else pN
        w = [a[k]*u**k for k in range(K+1)]; Zs = sum(w); w = [x/Zs for x in w]
        lamN = [u*Fr(n-2*k, 2*(n-2*k-1)) if n-2*k >= 2 else Fr(0) for k in range(K+1)]
        # GNZ exact
        for k in range(5): assert w[k+1]*(k+1) == w[k]*lamN[k]
        Nn = np.array([float(k) for k in range(K+1)]); wt = np.array([float(x) for x in w]); lm = np.array([float(x) for x in lamN])
        st = stats_from(wt, Nn, lm); c = st['c']
        print(f'u={float(u)} n={n:4d} c*n^2={c*n*n:.4f} sd(R)/c^2={st["sdR"]/c**2:9.3f} sd(R)*n^2={st["sdR"]*n*n:.3e} k3*n^2={st["k3"]*n*n:.3e}')
        if prev: assert st['sdR']/c**2 > 1.3*prev       # grows (~ linear in n once n >> u)
        prev = st['sdR']/c**2
print('ALL ASSERTS PASSED')

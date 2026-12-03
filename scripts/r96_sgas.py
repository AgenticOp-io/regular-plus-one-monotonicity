"""r96: gap 4 (T3) as a third-cumulant bound for the positive gas mu_u(S) ~ u^|S| p(S)^2.  python -I scripts/r96_sgas.py
A. exact p(S) tables (n,L)=(6,2),(6,3),(8,2); identities: (log f)''' = kappa_[3](N)/u^3, GNZ/Papangelou identity,
   kappa_[3](N) = Cov(Lambda, (N-m)^2 - N), exact p_adj/p_dis, pair-level c.
B. NUMERICS: Lambda = lam0 - c N + R, sizes of c, sd(R); non-FKG check.
C. x=1: ell_3 = kappa3/6 as an exact function of n, L and tau=E[#triangles of F] (sympy), checked vs tables; scaling."""
import math, itertools, random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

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

def ptable(cnt):
    """p(S) = P(S subset F) for all S (as masks), floats"""
    Z = sum(cnt.values()); tab = {}
    for F, w in cnt.items():
        bits = [1 << i for i in range(F.bit_length()) if F >> i & 1]
        sub = [0]
        for b in bits: sub += [s | b for s in sub]
        for s in sub: tab[s] = tab.get(s, 0) + w
    return {s: v/Z for s, v in tab.items()}, Z

pc = lambda x: bin(x).count('1')
def tri_count(F, idx, n):
    adj = [set() for _ in range(n)]
    for (a, b), i in idx.items():
        if F >> i & 1: adj[a].add(b); adj[b].add(a)
    return sum(1 for a in range(n) for b in adj[a] if b > a for c in adj[a] & adj[b] if c > b)

def gas(p, E, u):
    """Mu_u on all S with p>0: returns dict S->weight(normalised), Xi, Lambda(S)"""
    keys = list(p); w = np.array([u**pc(s)*p[s]**2 for s in keys]); Xi = w.sum()
    lam = np.empty(len(keys))
    for j, s in enumerate(keys):
        t = 0.0
        for e in range(E):
            if not s >> e & 1: t += (p.get(s | 1 << e, 0.0)/p[s])**2
        lam[j] = u*t
    N = np.array([pc(s) for s in keys], float)
    return keys, w/Xi, Xi, lam, N

def fcum3(N, wt):
    m1 = wt@N; m2 = wt@(N*(N-1)); m3 = wt@(N*(N-1)*(N-2))
    return m1, m2, m3, m3-3*m2*m1+2*m1**3

print('== A/B: exact gas tables')
res = {}
for (n, L) in [(6, 2), (6, 3), (8, 2)]:
    cnt, idx = nu(n, L); E = n*(n-1)//2
    assert all(pc(F) == n*L//2 for F in cnt)
    p, Z = ptable(cnt)
    # exact one/two-point values
    pe = L/(n-1); padj = L*(L-1)/((n-1)*(n-2))
    pdis = (L/(n-1))**2*(1+(2*(n-1)/L-2)/((n-2)*(n-3)))     # derived from sum_f 1[f in F] = nL/2 (PROVED, see note)
    for s, v in p.items():
        if pc(s) == 1: assert abs(v-pe) < 1e-12
    pr = {}
    for s, v in p.items():
        if pc(s) == 2:
            es = [i for i in range(E) if s >> i & 1]; ed = [k for k, i in idx.items() if i in es]
            kind = 'adj' if set(ed[0]) & set(ed[1]) else 'dis'; pr.setdefault(kind, set()).add(round(v, 13))
    assert pr['adj'] == {round(padj, 13)} and pr['dis'] == {round(pdis, 13)}, (pr, padj, pdis)
    for u in (0.3, 1.0, 2.0):
        keys, wt, Xi, lam, N = gas(p, E, u)
        # f(1+u) = Xi and (log f)''' = kappa_[3](N)/u^3 (finite-difference-free: polynomial derivatives of Xi)
        a = np.zeros(E+1)
        for s, v in p.items(): a[pc(s)] += v*v
        P = np.polynomial.Polynomial(a); d1, d2, d3 = P.deriv(1), P.deriv(2), P.deriv(3)
        Xv = P(u); g3 = d3(u)/Xv-3*d1(u)*d2(u)/Xv**2+2*(d1(u)/Xv)**3
        assert abs(Xv-Xi) < 1e-9*Xi
        m1, m2, m3, k3 = fcum3(N, wt)
        assert abs(g3-k3/u**3) < 1e-8*max(1, abs(g3)), (g3, k3/u**3)
        # GNZ: E[N g(N-1)] = E[Lambda g(N)]
        for g in (lambda x: 1+0*x, lambda x: x, lambda x: x*x, lambda x: (x-1)*(x-2)):
            assert abs(wt@(N*g(N-1))-wt@(lam*g(N))) < 1e-9*(1+abs(wt@(N*g(N-1)))), (n, L, u)
        assert abs(wt@lam-m1) < 1e-9
        # kappa_[3] = Cov(Lambda, (N-m)^2 - N)
        cov = wt@((lam-m1)*((N-m1)**2-N))
        assert abs(cov-k3) < 1e-9*(1+abs(k3)), (cov, k3)
        # Lambda = lam0 - c N + R  (weighted LSQ)
        A = np.vstack([np.ones_like(N), N]).T*np.sqrt(wt)[:, None]
        coef = np.linalg.lstsq(A, lam*np.sqrt(wt), rcond=None)[0]; lam0, c = coef[0], -coef[1]
        R = lam-lam0+c*N; sdR = math.sqrt(wt@R**2)
        # pair-level c:  u*(sum_e p(e)^2 - sum_{e!=f} p(e,f)^2/p(f)^2)
        npair = u*(E*pe**2-(2*(n-2)*padj**2+math.comb(n-2, 2)*pdis**2)/pe**2)
        assert abs(npair-u*(2*(L-1)*(n-1)-L*L)/((n-1)*(n-3))) < 1e-12   # closed form of the pair-level c (PROVED)
        h = (N-m1)**2-N; h = h-wt@h; sdE = math.sqrt(wt@h**2)
        lin = -c*(wt@((N-m1)*h)); rem = wt@(R*h)       # kappa_[3] = -c Cov(N,h) + Cov(R,h) exactly (LSQ residual has mean 0)
        assert abs(lin+rem-k3) < 1e-9*(1+abs(k3)) and abs(rem) <= sdR*sdE*(1+1e-9)+1e-12
        res[(n, L, u)] = (m1, k3, c, npair, sdR, sdE)
        print(f'n={n} L={L} u={u}: m={m1:.4f} kappa[3]={k3:.3e}  c(LSQ)={c:.4f} c(pair)={npair:.4f}  2c^2 m={2*c*c*m1:.3e}  sd(R)={sdR:.2e}  sd(R)/c^2={sdR/c**2:.2f}')
    # non-FKG: both signs of p(S+e)p(S+f)-p(S)p(S+e+f) occur
    sg = set(); ks = list(p); random.seed(1)
    for _ in range(4000):
        s = random.choice(ks); e, f = random.sample(range(E), 2)
        if s >> e & 1 or s >> f & 1: continue
        a1, a2, a3 = p.get(s | 1 << e, 0), p.get(s | 1 << f, 0), p.get(s | 1 << e | 1 << f, 0)
        if a1*a2 > 0: sg.add(np.sign(round(a3*p[s]-a1*a2, 12)))
    print('   FKG-type sign of p(S)p(S+e+f)-p(S+e)p(S+f):', sorted(sg)); assert 1 in sg and -1 in sg   # no lattice property

print('\n== C: x=1, ell_3 via patterns and tau = E[#triangles in F]')
n_, L_, tau = sp.symbols('n L tau')
C = sp.binomial
def ell3(nn, LL, tt):
    m = nn*LL/2; E = nn*(nn-1)/2
    star = nn*LL*(LL-1)*(LL-2)/6; tri = tt; P4 = m*(LL-1)**2-3*tt
    P3K2 = nn*LL*(LL-1)/2*(m-3*LL+2)+3*tt; dis3 = m*(m-1)*(m-2)/6-star-tri-P4-P3K2
    adj = nn*LL*(LL-1)/2; dis2 = m*(m-1)/2-adj
    M = dict(star=nn*(nn-1)*(nn-2)*(nn-3)/6, tri=nn*(nn-1)*(nn-2)/6, P4=nn*(nn-1)*(nn-2)*(nn-3)/2,
             P3K2=nn*(nn-1)*(nn-2)/2*(nn-3)*(nn-4)/2, dis3=E*(nn-2)*(nn-3)/2*(nn-4)*(nn-5)/2/6)
    Mp = dict(adj=nn*(nn-1)*(nn-2)/2, dis2=nn*(nn-1)*(nn-2)*(nn-3)/8)
    a1 = m**2/E
    a2 = adj**2/Mp['adj']+dis2**2/Mp['dis2']
    a3 = star**2/M['star']+tri**2/M['tri']+P4**2/M['P4']+P3K2**2/M['P3K2']+dis3**2/M['dis3']
    return a3-a1*a2+a1**3/3
for (n, L) in [(6, 2), (6, 3), (8, 2)]:
    cnt, idx = nu(n, L); p, Z = ptable(cnt)
    t = sum(w*tri_count(F, idx, n) for F, w in cnt.items())/Z
    a = [0.0]*4
    for s, v in p.items():
        if 1 <= pc(s) <= 3: a[pc(s)] += v*v
    l3 = a[3]-a[1]*a[2]+a[1]**3/3
    f = ell3(n, L, Fr(t).limit_denominator(10**6)); assert abs(float(f)-l3) < 1e-10, (n, L, float(f), l3)
    print(f'n={n} L={L}: tau={t:.4f}  ell_3 direct={l3:.6e}  pattern formula={float(f):.6e}  OK')
# scaling: exact rational in n; monomials L^a/n^b with a <= 2b  <=>  O(L^4/n^2) when L <= sqrt n
ex = sp.together(sp.simplify(ell3(n_, L_, tau)))
d_tau = sp.simplify(sp.diff(ex, tau))
print('d ell_3/d tau at tau=0, n->inf, L fixed, leading:', sp.limit(d_tau*n_**3, n_, sp.oo))
e0 = sp.simplify(ex.subs(tau, 0))
lead = sp.series(e0.subs(n_, 1/sp.Symbol('h')), sp.Symbol('h'), 0, 5).removeO()
print('ell_3(tau=0) series in h=1/n:', sp.factor(sp.collect(sp.expand(lead), sp.Symbol('h'))))
assert sp.simplify(sp.expand(lead).coeff(sp.Symbol('h'), 0)) == 0 and sp.expand(lead).coeff(sp.Symbol('h'), 1) == 0
for (nn, LL) in [(100, 2), (400, 2), (1600, 2), (400, 5), (1600, 5), (1600, 20), (10**4, 50), (10**4, 90)]:
    v0 = float(e0.subs({n_: nn, L_: LL})); vt = float(ex.subs({n_: nn, L_: LL, tau: sp.Rational((LL-1)**3, 6)}))
    vm = float(ex.subs({n_: nn, L_: LL, tau: sp.Rational(nn*LL*LL, 6)}))
    print(f'n={nn:6d} L={LL:3d}  6*ell3*n^2/L^4: tau=0 {6*v0*nn**2/LL**4:8.3f}   tau=(L-1)^3/6 {6*vt*nn**2/LL**4:8.3f}   tau=nL^2/6 {6*vm*nn**2/LL**4:8.3f}')
print('ALL ASSERTS PASSED')

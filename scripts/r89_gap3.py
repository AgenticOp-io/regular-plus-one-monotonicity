"""r89: (R2*) gap 3 -- error propagation through the r36 backward recursion.  Run: python -I scripts/r89_gap3.py
P1 exact exposure identity (Fraction, brute force n=8, 3 sequential PMs)
P2 tilted switching bound P_y(uv in M) <= kappa/(n-2-4L')  (Fraction, brute force n=8,10)
P3 second-order model: closed form, slope of uniform model, increment bound delta_gen for arbitrary overlap vectors (Fraction)
P4 constants of Theorem G3 (Fraction, rational bounds for exp)
P5 numerics: backward recursion at 60 digits (Decimal), leading vs second-order slopes, compared with r46 and the bound."""
from fractions import Fraction as Fr
from decimal import Decimal as D, getcontext
import itertools, random
random.seed(89)

# ---------------- P1 / P2: perfect matchings ----------------
def pms(verts, U):
    if not verts: yield (); return
    v = verts[0]
    for i in range(1, len(verts)):
        w = verts[i]
        if frozenset((v, w)) in U: continue
        rest = verts[1:i] + verts[i+1:]
        for M in pms(rest, U): yield (frozenset((v, w)),) + M

def rand_graph(n, maxdeg, p):
    E = set(); deg = [0]*n
    for v, w in itertools.combinations(range(n), 2):
        if deg[v] < maxdeg and deg[w] < maxdeg and random.random() < p:
            E.add(frozenset((v, w))); deg[v] += 1; deg[w] += 1
    return E

def P1():
    n, Ls, x = 8, 3, Fr(2)
    F = rand_graph(n, 3, 0.6)
    r = {1: Fr(1), 2: Fr(7, 9), 3: Fr(5, 4)}        # r_k = e^{gamma_k(y_k)}: any deterministic numbers
    Gt = {1: Fr(3, 2), 2: Fr(2, 3), 3: Fr(5, 7)}     # e^{g_j(y_j)}: any deterministic numbers
    y = {Ls: x}
    for j in range(Ls-1, 0, -1): y[j] = y[j+1]*r[j+1]
    V = list(range(n)); lhs = Fr(0); rhs = Fr(0)
    def rec(i, U, prob, qprob, T, eprod, m):
        nonlocal lhs, rhs
        if i > Ls:
            lhs += prob*x**T; rhs += qprob*eprod; return
        Ms = list(pms(V, U)); N = len(Ms)
        Z = sum(y[i]**len(set(M) & F) for M in Ms)/N
        E = Z/(Gt[i]*r[i]**m)                        # e^{eps_i}: G_i(y_i;U_i)=g_i+gamma_i m_i+eps_i
        for M in Ms:
            X = len(set(M) & F)
            rec(i+1, U | set(M), prob/N, qprob*y[i]**X/(N*Z), T+X, eprod*E, m+X)
    rec(1, frozenset(), Fr(1), Fr(1), 0, Fr(1), 0)
    G = Gt[1]*Gt[2]*Gt[3]
    assert lhs == G*rhs, (lhs, G*rhs)
    print("P1 exposure identity E[x^T] = prod e^{g_j(y_j)} * E_Q[prod e^{eps_j}]: exact, |F|=%d" % len(F))

def P2():
    cnt = 0; worst = Fr(0)
    for n in (8, 10):
        V = list(range(n))
        for _ in range(6 if n == 10 else 20):
            Lp = random.choice((0, 1)) if n == 10 else random.choice((0, 1))
            U = frozenset(rand_graph(n, Lp, 0.5)); F = rand_graph(n, 3, 0.5)
            Lp = max([sum(1 for e in U if v in e) for v in V] + [0])
            den = n-2-4*Lp
            Ms = [set(M) for M in pms(V, U)]
            for y in (Fr(1, 2), Fr(2), Fr(3)):
                kap = max(y, 1/y)**2
                w = [y**len(M & F) for M in Ms]; Z = sum(w)
                for e in itertools.combinations(V, 2):
                    e = frozenset(e)
                    if e in U: continue
                    p = sum(wi for wi, M in zip(w, Ms) if e in M)/Z
                    assert p*den <= kap, (n, y, p, den)
                    worst = max(worst, p*den/kap); cnt += 1
                EX = sum(wi*len(M & F) for wi, M in zip(w, Ms))/Z
                assert EX/y <= kap*len(F)/(y*den)
    print("P2 tilted switching: %d (U,F,y,uv) instances, max P_y*(n-2-4L')/kappa = %.3f <= 1" % (cnt, float(worst)))

# ---------------- P3: second-order model (r36 s2 / r46) ----------------
def q12(n): return Fr(1, n-1), Fr(1, (n-1)*(n-3))
def Phi_vec(n, L, u, a, o):            # o = per-vertex overlap vector, sum even
    q1, q2 = q12(n); d = q2-q1*q1; m = Fr(sum(o), 2)
    s = [a*(L-ov)-u for ov in o]; W1 = sum(s)/2
    Q2 = a*a*(Fr(n*L, 2)-m)+Fr(n*u, 2)
    return q1*W1+d*W1*W1/2-q2*(sum(si*si for si in s)/2-Q2/2)
def lnZ_r46(n, L, u, m, a):           # verbatim r46 formula (uniform overlap)
    q1, q2 = q12(n); nF = Fr(n*L, 2); nU = Fr(n*u, 2)
    W1 = a*(nF-m)-nU; Q2 = a*a*(nF-m)+nU; o = 2*m/n; s = a*(L-o)-u
    P2 = n*(s*s-(a*a*(L-o)+u))/2
    return q1*W1+(q2-q1*q1)*W1**2/2-q2*(Q2/2+P2)
def Phi_closed(n, L, u, m, a):
    o = Fr(2*m, n); s = a*(L-o)-u
    return Fr(n, 2*(n-1))*s-Fr(n*(n-2), 4*(n-1)**2*(n-3))*s*s+Fr(n, 4*(n-1)*(n-3))*(a*a*(L-o)+u)
def gamma2(n, L, u, m, a):            # d/dm of the uniform model, exact
    o = Fr(2*m, n); s = a*(L-o)-u; q1, q2 = q12(n)
    return -a*q1+q2*(a*s*Fr(n-2, n-1)-a*a/2)

def P3():
    k = 0
    for n in (12, 50, 1000):
        for L in (2, 3, 5):
            for u in range(0, L):
                for a in (Fr(-1, 2), Fr(1, 3), Fr(1), Fr(203, 100)):
                    for m in (Fr(0), Fr(1), Fr(7, 2), Fr(n*min(L, u), 4)):
                        A = lnZ_r46(n, L, u, m, a)
                        assert A == Phi_closed(n, L, u, m, a)
                        if 2*m == int(2*m) and (2*m) % n == 0 and 2*m/n <= min(L, u):   # uniform integer o: vector form agrees
                            assert A == Phi_vec(n, L, u, a, [int(2*m/n)]*n)
                        h = Fr(1, 3)                         # model is quadratic in m: central difference is exact
                        assert (lnZ_r46(n, L, u, m+h, a)-lnZ_r46(n, L, u, m-h, a))/(2*h) == gamma2(n, L, u, m, a)
                        k += 1
    # increment bound for arbitrary overlap vectors: |Phi(o)-Phi(0)+a q1 m| <= delta_gen m, and per unit increment
    worst = Fr(0); t = 0
    for n in (12, 40):
        for L in (3, 5):
            for u in range(1, L):
                for a in (Fr(-101, 200), Fr(1, 2), Fr(1), Fr(203, 100)):
                    q1, q2 = q12(n); A = abs(a); sig = max(Fr(1), a, 1-a)
                    dgen = q2*(A*L*(sig+2*A)+Fr(3, 2)*A*A)
                    for _ in range(15):
                        o = [0]*n; P0 = Phi_vec(n, L, u, a, o); prev = P0
                        for step in range(random.randint(1, n*min(L, u)//2)):
                            c = [v for v in range(n) if o[v] < min(L, u)]
                            if len(c) < 2: break
                            v, w = random.sample(c, 2); o[v] += 1; o[w] += 1
                            cur = Phi_vec(n, L, u, a, o); inc = cur-prev+a*q1
                            assert abs(inc) <= dgen; worst = max(worst, abs(inc)/dgen); prev = cur; t += 1
                        m = Fr(sum(o), 2)
                        assert abs(prev-P0+a*q1*m) <= dgen*m
    print("P3 model algebra: %d exact identities; %d unit increments, max |inc+a q1|/delta_gen = %.3f" % (k, t, float(worst)))

# ---------------- P4: constants of Theorem G3 ----------------
H = Fr(1, 100); N0 = 40000; SQ0 = 200
EH = 1+H+H*H/(2*(1-H))                 # >= e^h
EMH = 1-H                              # <= e^{-h}
Q0 = Fr(N0*N0, (N0-1)*(N0-3))          # sup_{n>=n0} n^2 q2
RHO0 = Fr(N0, N0-2*SQ0+2)              # sup n/(n-2 sqrt n+2)
def consts(x):
    ymax = x*EH; ymin = x*EMH
    A = max(ymax-1, 1-ymin); sig = max(Fr(1), ymax-1, 2-ymin)
    kap = max(ymax, 1/ymin**3)
    t = ymax*SQ0/(2*(N0-1)); G = 1/(1-t)            # >= exp(ymax L/(n-1))
    B = A*(sig+2*A)+Fr(3, 4)*A*A                     # delta <= q2 L B for L>=2
    C = kap*ymax*RHO0*Q0*G*B/4
    reg = A*SQ0/(2*(N0-1))+Q0*B/(4*N0)               # >= (L-1) sup|gamma~|
    return dict(ymax=ymax, A=A, sig=sig, kap=kap, B=B, C=C, reg=reg, Cunif=kap*ymax*RHO0*Q0*G*(A*sig+A*A/4)/4)
def P4():
    c3 = consts(Fr(3)); assert c3['reg'] <= H, float(c3['reg'])   # A, sigma, B maximal at x=3 on [1/2,3]
    print("P4 regime check: (L-1) sup|gamma~| <= %.5f <= eta=0.01 for all x in [1/2,3], n>=4e4, L<=sqrt(n)/2" % float(c3['reg']))
    for x in (Fr(1, 2), Fr(1), Fr(3, 2), Fr(2), Fr(5, 2), Fr(3)):
        c = consts(x); print("   x=%-4s C(x)=%7.3f  C_unif(x)=%7.3f  (kappa^=%.3f A=%.4f sigma=%.4f)" %
                             (x, float(c['C']), float(c['Cunif']), float(c['kap']), float(c['A']), float(c['sig'])))
    # global constant: factorwise sups over x in [1/2,3]
    ym = 3*EH; A = ym-1; kap = max(ym, 1/(Fr(1, 2)*EMH)**3); B = A*(A+2*A)+Fr(3, 4)*A*A
    G = 1/(1-ym*SQ0/(2*(N0-1))); Cst = kap*ym*RHO0*Q0*G*B/4
    for x in (Fr(1, 2), Fr(2), Fr(3)): assert consts(x)['C'] <= Cst
    print("   global C_* = %.2f (all x in [1/2,3])" % float(Cst))
    return consts(Fr(2))['C'], consts(Fr(2))['Cunif']

# ---------------- P5: numerics of the recursion ----------------
getcontext().prec = 60
def Dq(n): return D(1)/(n-1), D(1)/((n-1)*(n-3))
def phiD(n, L, u, m, a):
    o = D(2)*m/n; s = a*(L-o)-u
    return D(n)/(2*(n-1))*s-D(n*(n-2))/(4*(n-1)**2*(n-3))*s*s+D(n)/(4*(n-1)*(n-3))*(a*a*(L-o)+u)
def g2D(n, L, u, m, a):
    o = D(2)*m/n; s = a*(L-o)-u; q1, q2 = Dq(n)
    return -a*q1+q2*(a*s*D(n-2)/(n-1)-a*a/2)
def recursion(n, L, x, gam):
    y = {L: x}; acc = D(0)
    for j in range(L-1, 0, -1):
        acc += gam(j+1, y[j+1]); y[j] = x*acc.exp()
    return y
def P5(C2, C2u):
    x = D(2)
    print("P5  n        L   dS*n^2/L^4 (model g)  r46-proxy dS*n^2/L^4   coherent delta_unif   bound C_unif(2) / C(2)")
    for n in (40000, 10**6, 10**8):
        for L in (10, 30, 100, 300, 1000, 3000):
            if 4*L*L > n: continue
            lead = lambda k, y: -(y-1)/(n-1)
            sec = lambda k, y: g2D(n, L, k-1, D((k-1)*L)/2, y-1)
            q1, q2 = Dq(n)
            coh = lambda k, y: -(y-1)/(n-1)+q2*(abs(y-1)*max(1, y-1, 2-y)*L+(y-1)**2/2)
            y0, y2, yc = recursion(n, L, x, lead), recursion(n, L, x, sec), recursion(n, L, x, coh)
            S = lambda yy: sum(phiD(n, L, j-1, 0, yy[j]-1)-phiD(n, L, j-1, 0, D(0)) for j in range(1, L+1))
            dS = S(y2)-S(y0); dP = sum(j*(y2[j]-y0[j]) for j in range(1, L+1)); dC = S(yc)-S(y0)
            sc = D(n*n)/L**4
            assert abs(dS) <= D(float(C2u))/sc and abs(dC) <= D(float(C2u))/sc
            print("   %-8d %-4d %9.4f %20.4f %20.4f %14.3f / %.3f" % (n, L, dS*sc, dP*sc, dC*sc, float(C2u), float(C2)))

if __name__ == "__main__":
    P1(); P2(); P3(); C2, C2u = P4(); P5(C2, C2u)
    print("ALL ASSERTS PASS")

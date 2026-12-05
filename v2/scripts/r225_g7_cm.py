"""r225 G7: c_m = K4/4 - T3/12 - T1/4 from the state laws pi_m, exactly (sympy, no floats).
Checks: (1) c_1,c_2,c_3 equal the closed forms of lem:cumulant-constant;
(2) the edge covariances gamma from Q_n^{-1}; (3) Var X and E W limits of thm:mllt Step 5.
Run: python -I v2/scripts/r225_g7_cm.py"""
import itertools, sympy as sp
a, l, n = sp.symbols('a lambda n', positive=True)

def laws():
    h = a**2/l
    yield 1, {(1,): l, (0,): 1-l}
    yield 2, {(1,1): a, (0,1): l-a, (0,0): 1-l}
    yield 3, {(1,1,1): h, (1,0,1): a-h, (0,1,1): a-h, (0,0,1): l-2*a+h, (0,0,0): 1-l}

def cm(m, law):
    t = sp.symbols('t0:%d' % m)
    M = sum(p*sp.exp(sum(ti*si for ti, si in zip(t, s))) for s, p in law.items())
    K = sp.log(M)
    z = {ti: 0 for ti in t}
    def der(idx):
        e = K
        for i in idx: e = sp.diff(e, t[i])
        return sp.simplify(e.subs(z))
    R = range(m)
    S = sp.Matrix(m, m, lambda i, j: der((i, j)))
    P = S.inv()
    k3 = {i: der(i) for i in itertools.product(R, repeat=3)}
    k4 = {i: der(i) for i in itertools.product(R, repeat=4)}
    K4 = sum(k4[(A,B,C,D)]*P[A,B]*P[C,D] for A,B,C,D in k4)
    w = [sum(k3[(A,B,C)]*P[A,B] for A in R for B in R) for C in R]
    T1 = sum(w[C]*P[C,F]*w[F] for C in R for F in R)
    T3 = sum(k3[(A,B,C)]*k3[(D,E,F)]*P[A,D]*P[B,E]*P[C,F] for A,B,C in k3 for D,E,F in k3)
    return sp.factor(sp.cancel(sp.together(K4/4 - T3/12 - T1/4))), K4, T3, T1

Lam = l*(1-l)
closed = {
 1: -sp.Rational(1,6) - 1/(12*Lam),
 2: -(5*a**2*l-6*a**2-5*a*l**2+6*a*l-l**2+l)/(12*a*(a-l)*(l-1)),
 3: -(8*a**2*l**2-10*a**2*l+a**2-8*a*l**3+10*a*l**2-a*l-2*l**3+2*l**2)/(12*a*l*(a-l)*(l-1))}
res = {}
for m, law in laws():
    assert sp.simplify(sum(law.values()) - 1) == 0
    c, K4, T3, T1 = cm(m, law)
    assert sp.cancel(sp.together(c - closed[m])) == 0, m
    res[m] = (K4, T3, T1)
    if m == 3:  # the model's own tensors feed Var X below
        pass
print("c_m = K4/4 - T3/12 - T1/4 matches lem:cumulant-constant for m=1,2,3")

# (2) covariances of u_P = Theta_j + Theta_k under Q_n^{-1} = (I - J/(2n-2))/(n-2), n=7 and symbolic
Q = lambda N: ((N-2)*sp.eye(N) + sp.ones(N, N)).inv()
for N in (6, 7, 9):
    q = Q(N)
    e = lambda *ix: sp.Matrix([1 if i in ix else 0 for i in range(N)])
    g_eq = (e(0,1).T*q*e(0,1))[0]; g_sh = (e(0,1).T*q*e(0,2))[0]; g_di = (e(0,1).T*q*e(2,3))[0]
    assert g_eq == sp.Rational(2, N-1)
    assert g_sh == sp.Rational(N-3, (N-1)*(N-2))
    assert g_di == -sp.Rational(2, (N-1)*(N-2))
print("edge covariances gamma verified exactly at n=6,7,9")

# (3) Var X, E W exact in n then n->oo, with X = -(1/6) sum_P k3(u_P), W = (1/24) sum_P k4(u_P)
ge, gs, gd = 2/(n-1), (n-3)/((n-1)*(n-2)), -2/((n-1)*(n-2))
N_eq, N_sh, N_di = n*(n-1)/2, n*(n-1)*(n-2), n*(n-1)/2*(n-2)*(n-3)/2   # ordered pairs (P,P')
for m in (1, 2, 3):
    K4, T3, T1 = res[m]
    cov = lambda gc, gself: 6*gc**3*T3 + 9*gself**2*gc*T1   # Cov(k3(u),k3(u')), self-cov gself (Wick count)
    VarSum = N_eq*cov(ge, ge) + N_sh*cov(gs, ge) + N_di*cov(gd, ge)
    sh = sp.limit(sp.simplify(N_sh*cov(gs, ge)), n, sp.oo)
    di = sp.limit(sp.simplify(N_di*cov(gd, ge)), n, sp.oo)
    eq = sp.limit(sp.simplify(N_eq*cov(ge, ge)), n, sp.oo)
    assert sp.simplify(sh - (6*T3 + 36*T1)) == 0 and sp.simplify(di + 18*T1) == 0 and eq == 0
    VarX = sp.limit(sp.simplify(VarSum/36), n, sp.oo)
    assert sp.simplify(VarX - (6*T3 + 18*T1)/36) == 0
    EW = sp.limit(sp.simplify(n*(n-1)/2*sp.Rational(3,24)*ge**2*K4), n, sp.oo)
    assert sp.simplify(EW - K4/4) == 0
print("Var X -> (6 T3 + 18 T1)/36 (shared 6T3+36T1, disjoint -18T1, equal 0); E W -> K4/4; exact")

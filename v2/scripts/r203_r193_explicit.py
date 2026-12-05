# r203: independent re-derivation/check of prop:r193-explicit. Run: python -I v2/scripts/r203_r193_explicit.py
# Delta^2 Psi0 = T log z - q/2 - q/(2n) + O((1+T)^2/n^2).  Psi0 evaluated directly from the definitions
# (IM25 Thm 1.3 beta, no Taylor expansion), mpmath 40 digits; algebra in exact Fractions.
import itertools, random
from fractions import Fraction as Fr
from mpmath import mp, mpf, matrix, lu_solve, det, log, exp
mp.dps = 40

# ---- (1) exact Fractions: Step 4 arithmetic, Step 2/3 coefficient identities
for _ in range(20):
    q, T = Fr(random.randint(1, 99), random.randint(1, 9)), random.randint(0, 50)
    s = q*(q+2)/2
    assert -q/2 - s + 2*q*T - q*T - q*T + s == -q/2            # Step 4
    # Step 2: coefficient of 1/n from f'' and f''' terms (N0 = n(n-1)/2)
    for n in (10, 40, 200):
        N0 = Fr(n*(n-1), 2)
        assert Fr(n*n, 2)/N0 == 1 + Fr(1, n) + Fr(1, n*(n-1))   # n^2/(2 N0)
        assert Fr(n**3)/N0**2 == Fr(4*n, (n-1)**2)              # n^3/N0^2 ~ 4/n
# tr(K0 S_X) = 2m/(n-1) exactly, sum x^2 values, Delta^2 log|Q| pieces
def graphs(n, T):
    F1 = [(2*i, 2*i+1) for i in range(n//2)]
    r = n - 2*T
    F2 = F1[:T] + [(2*T+(2*i+1) % r, 2*T+(2*i+2) % r) for i in range(r//2)] if r else F1
    return F1, F2
def Smat(n, X):
    S = [[Fr(0)]*n for _ in range(n)]
    for j, k in X:
        S[j][j] += 1; S[k][k] += 1; S[j][k] += 1; S[k][j] += 1
    return S
for n, T in ((8, 0), (8, 2), (10, 3), (12, 1)):
    F1, F2 = graphs(n, T)
    assert len(set(F1) & set(F2)) == T
    U = sorted(set(F1) | set(F2))
    for X, m, sx2 in ((U, n-T, 4*n-6*T), (F1, n//2, n), ([], 0, 0)):
        S = Smat(n, X); x = [sum(1 for e in X if j in e) for j in range(n)]
        assert len(X) == m and sum(t*t for t in x) == sx2
        K0 = [[(Fr(i == j) - Fr(1, 2*n-2))/(n-2) for j in range(n)] for i in range(n)]
        tr = sum(K0[i][k]*S[k][i] for i in range(n) for k in range(n))
        assert tr == Fr(2*m, n-1)
        assert sum(S[i][j] for i in range(n) for j in range(n)) == 4*m
# ---- (2) brute force overlap law: E C(T,t) = a_t exactly, all matchings, n=6,8,10
def pms(vs):
    if not vs: yield []; return
    a = vs[0]
    for i in range(1, len(vs)):
        for rest in pms(vs[1:i]+vs[i+1:]): yield [(a, vs[i])]+rest
for n in (6, 8, 10):
    P = [frozenset(p) for p in pms(list(range(n)))]; F = P[0]  # by symmetry fix F1
    cnt = {}
    for G in P: t = len(F & G); cnt[t] = cnt.get(t, 0)+1
    for t in range(n//2+1):
        EC = sum(Fr(c, len(P))*Fr(__import__('math').comb(k, t)) for k, c in cnt.items())
        a = Fr(1, 2**t*__import__('math').factorial(t))
        for i in range(t): a *= 1 + Fr(1, n-2*i-1)
        assert EC == a, (n, t)
# ---- (3) Psi0 from definitions
def Psi0(n, D, X):
    m = len(X); x = [0]*n
    for j, k in X: x[j] += 1; x[k] += 1
    XS = set(X) | {(k, j) for j, k in X}
    lam = mpf(n*D-2*m)/(n*(n-1)-2*m)
    g = [n-1-t for t in x]; d = [D-t for t in x]
    Q = matrix(n, n)
    for j in range(n):
        Q[j, j] = g[j]
        for k in range(n):
            if j != k and (j, k) not in XS: Q[j, k] = 1
    xb = mpf(2*m)/n
    v = matrix([t-xb for t in x])
    eta = -lu_solve(Q, v)/lam if m else matrix(n, 1)
    b = log(lam/(1-lam))/2
    beta = [b+eta[j] for j in range(n)]
    W = matrix(n, n); logM = -sum(d[j]*beta[j] for j in range(n))
    for j in range(n):
        for k in range(j+1, n):
            if (j, k) in XS: continue
            s = beta[j]+beta[k]; logM += log(1+exp(s)); l = 1/(1+exp(-s)); L = l*(1-l)
            W[j, j] += L; W[k, k] += L; W[j, k] += L; W[k, j] += L
    return logM - log(det(W))/2
res = {}
for n in (12, 16, 24, 32):
    D = round(0.4*n); lam0 = mpf(D)/(n-1); z = 1/lam0; q = z-1
    for T in (0, 1, 3):
        F1, F2 = graphs(n, T); U = sorted(set(F1) | set(F2))
        d2 = Psi0(n, D, U)-Psi0(n, D, F1)-Psi0(n, D, F2)+Psi0(n, D, [])
        R = d2 - T*log(z) + q/2 + q/(2*n)           # claim: O((1+T)^2/n^2)
        c1 = n*(d2 - T*log(z) + q/2)                 # claim: -> -q/2
        res[n, T] = (n*n*R/(1+T)**2, c1+q/2)
        print(n, T, 'n^2 R/(1+T)^2 =', mp.nstr(res[n, T][0], 6), ' n*(D2-Tlogz+q/2)+q/2 =', mp.nstr(res[n, T][1], 6))
        pass
for T in (0, 1, 3):   # bounded and not growing between n=24 and 32 (genuine O(n^-2), not just O(n^-1))
    assert abs(res[32, T][0]) <= 1.2*abs(res[24, T][0]) + 0.05
    assert abs(res[32, T][1]) < abs(res[12, T][1])    # c1 + q/2 -> 0 : coefficient is -q/2
print('ok')

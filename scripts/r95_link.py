"""r95: the r41 s2 / r36 s3 link from (R2*) (law nu_L x nu_L) to the sequential model of r87-r94, and the assembly.
Run: python -I scripts/r95_link.py   (all asserts must pass; ~1 min)
P1 nu_L = Seq reweighted by prod_j zeta(U_j)  (exact, Fractions, n=6,8, L=2,3); zeta(U) is NOT constant on
   (j-1)-regular U (so r36 s3's "cancel exactly" is false); |ln E_nu - ln E_Seq| <= 2 sum_j osc_j checked
P2 kappa1, kappa2 closed forms vs exact nu_L x nu_L (n=6,8,10)                                    [Fractions]
P3 psi_j closed form == F2(F u U#) - F2(U#) computed from explicit hosts; B = -beta L^2/2 + n q2 L/4   [Fractions]
P4 D1 = c_lin - kappa1, D2 = c_quad - kappa2/2 closed forms (sympy), and |D1|<=L^4/(12n^2)*1.0001, |D2|<=L^4/(3n^2)*1.0001
P5 NUMERICS (mpmath 50 digits): Psi(x)-P2(x) and E_Psi vs the proved bound C_Psi(x) L^4/n^2 on a grid
P6 r94 Lemma I constant re-evaluated (c = A'L^2/n^2 <= 33.2/n, not <= 1/n) and final assembly constants
"""
import itertools, math, random
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp

def key(u, v): return (u, v) if u < v else (v, u)

def pms(vs):
    if not vs: yield []; return
    a = vs[0]
    for i in range(1, len(vs)):
        rest = vs[1:i] + vs[i+1:]
        for m in pms(rest): yield [key(a, vs[i])] + m

def masks(n):
    E = [key(u, v) for u in range(n) for v in range(u + 1, n)]
    idx = {e: i for i, e in enumerate(E)}
    P = [sum(1 << idx[e] for e in m) for m in pms(list(range(n)))]
    return E, idx, P

def tuples(P, L):
    """ordered L-tuples of pairwise disjoint PMs (as masks)"""
    def rec(U, t):
        if len(t) == L: yield tuple(t); return
        for M in P:
            if M & U == 0: yield from rec(U | M, t + [M])
    yield from rec(0, [])

popc = lambda x: bin(x).count("1")

# ---------------- P1: the link identity ----------------
def P1():
    for n, L in [(6, 2), (6, 3), (8, 2), (8, 3)]:
        E, idx, P = masks(n)
        phi = {}
        def Phi(U):
            if U not in phi: phi[U] = sum(1 for M in P if M & U == 0)
            return phi[U]
        T = list(tuples(P, L)); N = len(T)
        # Seq probability of a tuple, and the claimed density prod_j Phi(U_j)
        dens = set()
        for t in T:
            U = 0; pseq = Fr(1); w = 1
            for M in t:
                pseq /= Phi(U); w *= Phi(U); U |= M
            dens.add(pseq * w)            # nu = 1/N; nu/Seq = 1/(N pseq) must be prop. to w  <=>  pseq*w const
        assert len(dens) == 1, (n, L)
        # zeta(U) over (j-1)-regular U reachable: osc_j
        osc = []
        for j in range(2, L + 1):
            vals = set(Phi(sum(t[:j - 1])) for t in tuples(P, j - 1))
            osc.append(math.log(max(vals)) - math.log(min(vals)))
        if (n, L) == (8, 3): assert osc[1] > 0, "zeta must vary on 2-regular U at n=8 (C8 vs 2C4)"
        # |ln E_nu x^T - ln E_Seq x^T| <= 2 sum osc  for a fixed F (= first tuple's union), x in {1/2,2,3}
        F = sum(T[0])
        for x in [Fr(1, 2), Fr(2), Fr(3)]:
            Enu = sum(x ** popc(sum(t) & F) for t in T) / N
            Es = Fr(0)
            for t in T:
                U = 0; p = Fr(1)
                for M in t: p /= Phi(U); U |= M
                Es += p * x ** popc(U & F)
            d = abs(math.log(Enu) - math.log(Es))
            assert d <= 2 * sum(osc) + 1e-12, (n, L, x, d, osc)
        print(f"P1 n={n} L={L}: {N} tuples, nu=Seq*prod zeta exact; osc_j={[round(o,4) for o in osc]}")

# ---------------- P2: kappa1, kappa2 closed forms ----------------
def k12(n, L):
    n, L = Fr(n), Fr(L)
    Ed = n * L / 2; p1 = L / (n - 1); padj = L * (L - 1) / ((n - 1) * (n - 2))
    nd = Ed * (Ed - 1) - n * L * (L - 1)
    pdis = nd * 4 / (n * (n - 1) * (n - 2) * (n - 3))
    k1 = Ed * p1
    return k1, n * L * (L - 1) * padj + nd * pdis - k1 ** 2

def P2():
    for n, L in [(6, 2), (6, 3), (8, 2), (8, 3), (10, 2)]:
        E, idx, P = masks(n)
        T = list(tuples(P, L)); N = len(T)
        cnt = {}
        for t in T:
            U = sum(t); cnt[U] = cnt.get(U, 0) + 1
        m = len(E)
        p = [Fr(0)] * m
        for U, c in cnt.items():
            for i in range(m):
                if U >> i & 1: p[i] += Fr(c, N)
        # E(T)_2 = sum_{e != f} P(e,f in F)^2 (F1, F2 iid)
        pp = {}
        for U, c in cnt.items():
            on = [i for i in range(m) if U >> i & 1]
            for a in on:
                for b in on:
                    if a != b: pp[(a, b)] = pp.get((a, b), 0) + Fr(c, N)
        k1 = sum(x * x for x in p); ET2 = sum(v * v for v in pp.values())
        K1, K2 = k12(n, L)
        assert k1 == K1 and ET2 - k1 ** 2 == K2, (n, L)
        print(f"P2 n={n} L={L}: kappa1={k1}, kappa2={K2} exact match")

# ---------------- P3: psi_j closed form ----------------
def F2host(n, Ew):
    """F2 = c1 q1 + c2 q2 + (q2-q1^2) c1^2/2 from an explicit weighted host {edge: w}"""
    q1 = Fr(1, n - 1); q2 = Fr(1, (n - 1) * (n - 3))
    c1 = sum(Ew.values(), Fr(0)); s = [Fr(0)] * n
    for (u, v), w in Ew.items(): s[u] += w; s[v] += w
    c2 = -sum(x * x for x in s) / 2 + sum((w * w for w in Ew.values()), Fr(0)) / 2
    return c1 * q1 + c2 * q2 + (q2 - q1 ** 2) * c1 ** 2 / 2

def coeffs(n, L):
    n = Fr(n); q1 = 1 / (n - 1); q2 = 1 / ((n - 1) * (n - 3)); kap = q2 - q1 ** 2
    a0 = n * L / (2 * (n - 1)); beta = n * q2 - kap * n ** 2 / 4
    B = -(n / 2) * q2 * L ** 2 + (n / 4) * q2 * L + (kap * n ** 2 / 8) * L ** 2
    return a0, beta, B, q2

def psi(n, L, j, a):
    a0, beta, B, _ = coeffs(n, L)
    return (a0 + beta * L * (j - 1)) * a + B * a * a

def P3():
    rng = random.Random(95)
    for n in [12, 16, 20]:
        vs = list(range(n))
        for trial in range(6):
            L = rng.randint(1, 3); j = rng.randint(1, 4); a = Fr(rng.randint(-2, 8), 4)
            # F = L disjoint random PMs, U# = j-1 further disjoint PMs (rejection)
            while True:
                mats = []; used = set(); ok = True
                for _ in range(L + j - 1):
                    for _try in range(200):
                        perm = vs[:]; rng.shuffle(perm)
                        M = {key(perm[2 * i], perm[2 * i + 1]) for i in range(n // 2)}
                        if not (M & used): break
                    else: ok = False; break
                    mats.append(M); used |= M
                if ok: break
            F = set().union(*mats[:L]); U = set().union(*mats[L:]) if j > 1 else set()
            H = {e: a for e in F}; H.update({e: Fr(-1) for e in U})
            lhs = F2host(n, H) - F2host(n, {e: Fr(-1) for e in U})
            assert lhs == psi(n, L, j, a), (n, L, j, a)
    for n in [8, 100, 10**6]:
        for L in [1, 2, 7, 300]:
            a0, beta, B, q2 = coeffs(n, L)
            assert B == -beta * L * L / 2 + Fr(n) * q2 * L / 4 and abs(B) <= beta * L * L / 2
            assert beta == Fr(n * (n - 2), 2 * (n - 1) ** 2 * (n - 3))
    print("P3 psi_j closed form == F2(F u U#)-F2(U#) on explicit hosts; B, beta identities and |B|<=beta L^2/2 ok")

# ---------------- P4: coefficient comparison (symbolic) ----------------
def P4():
    n, L = sp.symbols('n L', positive=True)
    eps = 1 / (n - 1); q1 = 1 / (n - 1); q2 = 1 / ((n - 1) * (n - 3)); kap = q2 - q1 ** 2
    a0 = n * L / (2 * (n - 1)); beta = n * q2 - kap * n ** 2 / 4
    B = -(n / 2) * q2 * L ** 2 + (n / 4) * q2 * L + (kap * n ** 2 / 8) * L ** 2
    SA = a0 * L + beta * L * L * (L - 1) / 2                      # sum_j A_j
    SAL = a0 * L * (L - 1) / 2 + beta * L * L * (L - 1) * (L - 2) / 6   # sum_j A_j (L-j)
    Ed = n * L / 2; p1 = L / (n - 1); padj = L * (L - 1) / ((n - 1) * (n - 2))
    nd = Ed * (Ed - 1) - n * L * (L - 1); pdis = nd * 4 / (n * (n - 1) * (n - 2) * (n - 3))
    k1 = Ed * p1; k2 = n * L * (L - 1) * padj + nd * pdis - k1 ** 2
    D1 = sp.simplify(SA - eps * SAL - k1); D2 = sp.simplify(L * B - eps * SAL - k2 / 2)
    D1c = -L**2 * n * (L - 1) * (L * n - 2 * L - 5 * n + 7) / (12 * (n - 3) * (n - 1)**3)
    D2c = -L**2 * n * (L - 2) * (L - 1) * (4 * n - 5) / (12 * (n - 3) * (n - 1)**3)
    assert sp.simplify(D1 - D1c) == 0 and sp.simplify(D2 - D2c) == 0
    # the Sigma-sums used for SA, SAL are exact: check against explicit sums
    for nn in [10, 1000]:
        for LL in [1, 2, 5, 9]:
            a0v, bv, _, _ = coeffs(nn, LL)
            A = [a0v + bv * LL * (jj - 1) for jj in range(1, LL + 1)]
            assert sum(A) == Fr(str(SA.subs({n: nn, L: LL})))
            assert sum(A[jj - 1] * (LL - jj) for jj in range(1, LL + 1)) == Fr(str(SAL.subs({n: nn, L: LL})))
    # bounds |D1| <= 1.0001 L^4/(12 n^2), |D2| <= 1.0001 L^4/(3 n^2) on n>=1e6, 1<=L<=sqrt(n)/3 (exact grid; proof in note)
    for nn in [10**6, 4 * 10**6, 10**8, 10**12]:
        for LL in [1, 2, 3, 4, 5, 6, 10, 100, int(math.isqrt(nn) // 3)]:
            d1 = Fr(str(D1c.subs({n: nn, L: LL}))); d2 = Fr(str(D2c.subs({n: nn, L: LL})))
            r = Fr(LL ** 4, nn ** 2)
            assert abs(d1) <= Fr(10001, 10000) * r / 12 and abs(d2) <= Fr(10001, 10000) * r / 3
    print("P4 D1 =", D1c, "\n   D2 =", D2c, "\n   |D1|<=1.0001 L^4/(12n^2), |D2|<=1.0001 L^4/(3n^2) on grid")

# ---------------- P5: Psi vs P2, NUMERICS on a proved bound ----------------
mp.mp.dps = 50
def Psi_parts(n, L, x):
    n = mp.mpf(n); x = mp.mpf(x); u = x - 1; eps = 1 / (n - 1)
    q1 = eps; q2 = 1 / ((n - 1) * (n - 3)); kap = q2 - q1 ** 2
    a0 = n * L / (2 * (n - 1)); beta = n * q2 - kap * n ** 2 / 4
    B = -(n / 2) * q2 * L ** 2 + (n / 4) * q2 * L + (kap * n ** 2 / 8) * L ** 2
    b = [mp.mpf(0)] * (L + 1); S = mp.mpf(0)          # b[j] = y_j - 1, S = sum_{k>j} b_k
    for jj in range(L, 0, -1):
        b[jj] = x * mp.e ** (-eps * S) - 1; S += b[jj]
    A = [None] + [a0 + beta * L * (jj - 1) for jj in range(1, L + 1)]
    Psi = sum(A[jj] * b[jj] + B * b[jj] ** 2 for jj in range(1, L + 1))
    SA = sum(A[1:]); SAL = sum(A[jj] * (L - jj) for jj in range(1, L + 1))
    main = u * SA - (u + u * u) * eps * SAL + u * u * L * B
    ys = [1 + b[jj] for jj in range(1, L + 1)]
    return Psi, main, ys

def C_Psi(x):
    """proved constant (note s3): |Psi(x)-P2(x)| <= C_Psi(x) L^4/n^2 for n>=1e6, 1<=L<=sqrt n/3, x in [1/2,3]"""
    u = abs(x - 1)
    return 0.0836 * x * x * u + 0.0837 * x * u * u + 0.2506 * x * u * u + 1e-4 * x * x * u * u + 0.0834 * u + 0.3334 * u * u

def C_E(x):
    u = abs(x - 1)   # T1+T2+T3+T4 of note s3
    return 0.0836 * x * x * u + 0.0837 * x * u * u + 0.2506 * x * u * u + 1e-4 * x * x * u * u

def P5():
    worst = 0
    for n in [10**6, 10**8]:
        for L in [2, 3, 10, 100, int(math.isqrt(n) // 3)]:
            K1, K2 = k12(n, L)
            for x in [0.5, 0.8, 1.2, 1.5, 2, 2.5, 3]:
                Psi, main, ys = Psi_parts(n, L, x)
                assert all(min(x, 1) <= y <= max(x, 1) for y in ys)          # y_j stay in [min(x,1),max(x,1)]
                P2 = (x - 1) * mp.mpf(K1.numerator) / K1.denominator + (x - 1) ** 2 * mp.mpf(K2.numerator) / K2.denominator / 2
                r = mp.mpf(L) ** 4 / mp.mpf(n) ** 2
                EPsi = abs(Psi - main) / r; tot = abs(Psi - P2) / r
                assert tot <= C_Psi(x) and EPsi <= C_E(x), (n, L, x, tot, EPsi)
                worst = max(worst, float(tot / C_Psi(x)))
                if L == int(math.isqrt(n) // 3) and x in (2, 3):
                    print(f"P5 n={n:.0e} L={L} x={x}: |Psi-P2| n^2/L^4 = {float(tot):.4f}, E_Psi part {float(EPsi):.4f}, C_Psi={C_Psi(x):.3f}")
    print(f"P5 max ratio |Psi-P2|/(C_Psi L^4/n^2) = {worst:.3f} (<=1 asserted)")

# ---------------- P6: constants ----------------
def P6():
    K = lambda w: 125 * w ** 3 + 50 * w ** 2 * math.exp(2 * w ** 2)
    n = 10**6; L = math.isqrt(n) // 3; Ap = 298.01
    c = Ap * L * L / n ** 2
    assert c > 1 / n and c <= 33.2 / n             # r94 "c <= 1/n" is a slip
    h = math.expm1(c); assert 4 * h < 1 / 3000 and (n / 4) * math.log(4 * h) < -n
    lemI = 9 * (h / c) * n / (n - 8 * L) * Ap       # coefficient of L^4/n^2 in ln E_Q e^{cT}
    assert lemI <= 2690, lemI
    for w, lab in [(1, "x in [1/2,2]"), (2, "x in [1/2,3]")]:
        CR = 35 * K(w) + 2 * K(1) + 2690
        Ctot = CR + K(1) + (15 * K(w) + K(1)) / 4 + C_Psi(3 if w == 2 else 2)
        print(f"P6 {lab}: K(1)={K(1):.2f}, K({w})={K(w):.4g}, C_R={CR:.5g}, link K(1), F-avg {(15*K(w)+K(1))/4:.5g}, total C={Ctot:.5g}")
    print(f"P6 r94 Lemma I: c = A'L^2/n^2 = {c*n:.2f}/n (not <=1/n); 9(h/c) n/(n-8L) A' = {lemI:.2f} <= 2690 still holds")

if __name__ == "__main__":
    P3(); P4(); P2(); P5(); P6(); P1()
    print("ALL r95 CHECKS PASSED")

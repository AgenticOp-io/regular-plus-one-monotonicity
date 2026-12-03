"""r94: the m=0 reference ln Z(F0,U) -- exact checks of Lemma Ref and Lemma I (v2/notes/r94_ref.md).
Run: python -I scripts/r94_ref.py   (all asserts must pass)
P1 Z(F0,U) (r88 normalisation) == sum over matchings S of host of prod w_e q_|S| (r63 normalisation)   [Fractions]
P2 c1 = sum w, c2 = -1/2 sum_v s_v^2 + 1/2 sum w^2 from the exact log-series of Xi(tw)                [Fractions]
P3 F2 four-term difference == -(a^2 q2/2)(sum d_F0^2 - sum d_F^2), |that diff| <= 14 L m, r88-admissibility [Fractions]
P4 tilted switching P_y(S in M) <= prod kappa/(n-2i-2-4L')  for |S|<=2                                   [Fractions]
P5 NUMERICS (floats, bitmask DP, n=12..16): true F0-dependence vs the predicted a^2 q2/2 * Delta sum d^2
P6 constants of Lemma Ref / Lemma I evaluated exactly
"""
import random, math
from fractions import Fraction as Fr
from functools import lru_cache

def key(u, v): return (u, v) if u < v else (v, u)

def pms(vs):
    if not vs: yield []; return
    a = vs[0]
    for i in range(1, len(vs)):
        rest = vs[1:i] + vs[i+1:]
        for m in pms(rest): yield [key(a, vs[i])] + m

def q(n, k):
    r = Fr(1)
    for i in range(1, k + 1): r /= (n + 1 - 2 * i)
    return r

def deg(n, E):
    d = [0] * n
    for u, v in E: d[u] += 1; d[v] += 1
    return d

def rand_pm(n, forb, rng):
    """random perfect matching of K_n - forb (backtracking); None if none"""
    def rec(free):
        if not free: return []
        a = free[0]; cand = [b for b in free[1:] if key(a, b) not in forb]; rng.shuffle(cand)
        for b in cand:
            r = rec([x for x in free if x != a and x != b])
            if r is not None: return [key(a, b)] + r
        return None
    return rec(list(range(n)))

def reg_union(n, k, forb, rng):
    """k edge-disjoint PMs avoiding forb: a k-regular graph (Dirac-greedy for large n)"""
    U = set()
    for _ in range(k):
        P = rand_pm(n, forb | U, rng)
        if P is None: return None
        U |= set(P)
    return U

def rand_F(n, L, rng, size):
    E = [key(u, v) for u in range(n) for v in range(u + 1, n)]; rng.shuffle(E)
    d = [0] * n; F = set()
    for u, v in E:
        if len(F) >= size: break
        if d[u] < L and d[v] < L: F.add((u, v)); d[u] += 1; d[v] += 1
    return F

def r88_F0(n, L, F, U, rng, prefer=None):
    """F0=(F\\U) u G, |G|=m, G outside F u U, Delta(F0)<=2L (r88 greedy). prefer: 'low'/'high' degree targeting"""
    Fm = F - U; m = len(F & U); d = deg(n, Fm); G = set()
    E = [key(u, v) for u in range(n) for v in range(u + 1, n) if key(u, v) not in F | U]; rng.shuffle(E)
    if prefer == 'high': E.sort(key=lambda e: -(d[e[0]] + d[e[1]]))
    if prefer == 'low': E.sort(key=lambda e: d[e[0]] + d[e[1]])
    for u, v in E:
        if len(G) == m: break
        if d[u] < 2 * L and d[v] < 2 * L: G.add((u, v)); d[u] += 1; d[v] += 1
    return (Fm | G) if len(G) == m else None

def Z_direct(n, F0, U, y):
    tot = Fr(0); cnt = 0
    for M in pms(list(range(n))):
        cnt += 1; Ms = set(M)
        if not Ms & U: tot += Fr(y) ** len(Ms & F0)
    return tot / cnt

def match_poly(H):  # p_k = sum over k-matchings of prod w ; H: list of (edge, w)
    p = {}
    def rec(i, used, k, pr):
        if i == len(H): p[k] = p.get(k, 0) + pr; return
        rec(i + 1, used, k, pr)
        (u, v), w = H[i]
        if u not in used and v not in used: rec(i + 1, used | {u, v}, k + 1, pr * w)
    rec(0, frozenset(), 0, Fr(1)); return p

def host(F0, U, a): return [(e, Fr(a)) for e in sorted(F0)] + [(e, Fr(-1)) for e in sorted(U)]

def c12(n, H):
    s = [Fr(0)] * n
    for (u, v), w in H: s[u] += w; s[v] += w
    c1 = sum(w for _, w in H)
    c2 = -sum(x * x for x in s) / 2 + sum(w * w for _, w in H) / 2
    return c1, c2

def F2(n, H):
    c1, c2 = c12(n, H); q1, q2 = q(n, 1), q(n, 2)
    return c1 * q1 + c2 * q2 + (q2 - q1 * q1) * c1 * c1 / 2

def instance(n, L, j, rng, prefer=None):
    for _ in range(200):
        F = rand_F(n, L, rng, rng.randint(1, n * L // 2))
        U = reg_union(n, j - 1, set(), rng)
        Us = reg_union(n, j - 1, set(F), rng)
        if U is None or Us is None: continue
        F0 = r88_F0(n, L, F, U, rng, prefer)
        if F0 is None: continue
        return F, U, Us, F0
    raise RuntimeError("no instance")

def P1_P2(rng):
    cnt = 0
    for n in (8, 10):
        for _ in range(12):
            L = rng.choice((1, 2)); j = rng.choice((1, 2, 3)); y = rng.choice((Fr(1, 2), Fr(2), Fr(3), Fr(5, 4)))
            F, U, Us, F0 = instance(n, L, j, rng)
            H = host(F0, U, y - 1); p = match_poly(H)
            Zm = sum(pk * q(n, k) for k, pk in p.items())
            assert Zm == Z_direct(n, F0, U, y)                      # P1
            assert Z_direct(n, F, U, y) == Z_direct(n, F - U, U, y)  # Z(F,U)=Z(F\U,U)
            c1, c2 = c12(n, H)
            assert c1 == p.get(1, 0) and c2 == p.get(2, 0) - p.get(1, 0) ** 2 / 2  # P2
            cnt += 1
    print("P1,P2 ok:", cnt, "instances (n=8,10)")

def P3(rng):
    cnt = 0; worst = 0
    for n in (10, 12, 16, 20, 30):
        for _ in range(40):
            L = rng.randint(1, 3); j = rng.randint(1, L); a = rng.choice((Fr(-1, 2), Fr(1), Fr(2), Fr(1, 4)))
            F, U, Us, F0 = instance(n, L, j, rng, rng.choice((None, 'low', 'high')))
            m = len(F & U)
            assert not F0 & U and len(F0) == len(F) and max(deg(n, F0)) <= 2 * L and F - U <= F0 and not Us & F
            assert all(x == j - 1 for x in deg(n, U)) and all(x == j - 1 for x in deg(n, Us))
            dS = sum(x * x for x in deg(n, F0)) - sum(x * x for x in deg(n, F))
            lhs = F2(n, host(F0, U, a)) - F2(n, host(set(), U, a)) - F2(n, host(F, Us, a)) + F2(n, host(set(), Us, a))
            assert lhs == -a * a * q(n, 2) / 2 * dS
            assert F2(n, host(set(), U, a)) == F2(n, host(set(), Us, a))
            assert abs(dS) <= 14 * L * m
            if m: worst = max(worst, Fr(abs(dS), L * m))
            cnt += 1
    print("P3 ok:", cnt, "instances; max |Delta sum d^2|/(L m) =", float(worst), "(bound 14)")

def P4(rng):
    cnt = 0
    for n in (10, 12):
        for _ in range(6):
            L = 2; F = rand_F(n, L, rng, n); U = reg_union(n, 1, set(), rng)
            y = rng.choice((Fr(1, 2), Fr(3))); kap = max(y, 1 / y) ** 2; Lp = 1
            Ms = [set(M) for M in pms(list(range(n))) if not set(M) & U]
            wt = [y ** len(M & F) for M in Ms]; Zt = sum(wt)
            E = [key(u, v) for u in range(n) for v in range(u + 1, n) if key(u, v) not in U]
            for e in E:
                p1 = sum(w for M, w in zip(Ms, wt) if e in M) / Zt
                assert p1 <= kap / (n - 2 - 4 * Lp)
            for _ in range(40):
                e, f = rng.sample(E, 2)
                if set(e) & set(f): continue
                p2 = sum(w for M, w in zip(Ms, wt) if e in M and f in M) / Zt
                assert p2 <= kap / (n - 2 - 4 * Lp) * kap / (n - 4 - 4 * Lp); cnt += 1
    print("P4 ok:", cnt, "pair checks")

def lnZ_dp(n, F0, U, y):
    W = [[1.0] * n for _ in range(n)]
    for u, v in F0: W[u][v] = W[v][u] = y
    for u, v in U: W[u][v] = W[v][u] = 0.0
    @lru_cache(None)
    def f(mask):
        if mask == 0: return 1.0
        a = (mask & -mask).bit_length() - 1; rest = mask & ~(1 << a); s = 0.0; r = rest
        while r:
            b = (r & -r).bit_length() - 1; r &= r - 1
            if W[a][b]: s += W[a][b] * f(rest & ~(1 << b))
        return s
    return math.log(f((1 << n) - 1)) - sum(math.log(k) for k in range(n - 1, 0, -2))

def P5(rng):
    print("P5 NUMERICS: two r88-admissible F0 for the same (F,U): true ln Z(F0a,U)-ln Z(F0b,U) vs -(a^2 q2/2)(Sd_a-Sd_b)")
    for n in (12, 14, 16):
        for y in (0.5, 2.0, 3.0):
            for _ in range(3):
                L = 2; j = 2
                for _t in range(100):
                    F = rand_F(n, L, rng, n * L // 2); U = reg_union(n, j - 1, set(), rng)
                    if len(F & U) >= 2: break
                Fa = r88_F0(n, L, F, U, rng, 'low'); Fb = r88_F0(n, L, F, U, rng, 'high')
                if Fa is None or Fb is None: continue
                dS = sum(x * x for x in deg(n, Fa)) - sum(x * x for x in deg(n, Fb))
                true = lnZ_dp(n, Fa, U, y) - lnZ_dp(n, Fb, U, y)
                pred = -(y - 1) ** 2 / ((n - 1) * (n - 3)) / 2 * dS
                print(f"  n={n} y={y} m={len(F & U)} dSd2={dS:+d}  true={true:+.3e}  pred={pred:+.3e}")

def P6():
    K = lambda w: 125 * w ** 3 + 50 * w ** 2 * math.exp(2 * w ** 2)
    n = 10 ** 6
    alpha = {w: 35 * K(w) + 2 * K(1) for w in (1, 1.5, 2)}
    Ap = 270 + 28 * n * n / ((n - 1) * (n - 3))
    c = Ap / (9 * n); h = math.expm1(c)
    lam_fac = 1 / (1 - 8 / (3 * math.sqrt(n)))               # nL/(n-8L) <= L*lam_fac for L<=sqrt(n)/3, n>=1e6
    CI = 9 * lam_fac * h / c * Ap                            # ln E e^{cT} <= CI L^4/n^2 + L e^{-n}
    assert 4 * h < 1 / 3000 and lam_fac < 1.0027 and Ap < 298.01 and CI < 2690
    for w, a_ in alpha.items(): print(f"P6: omega={w}: alpha={a_:.4g}, C_R=alpha+CI={a_ + CI:.4g}")
    print(f"P6: A'={Ap:.5f}, CI={CI:.2f}")
    assert alpha[2] < 2.091e7 and alpha[1] < 18300

if __name__ == "__main__":
    rng = random.Random(94)
    P1_P2(rng); P3(rng); P4(rng); P5(rng); P6()
    print("ALL ASSERTS PASSED")

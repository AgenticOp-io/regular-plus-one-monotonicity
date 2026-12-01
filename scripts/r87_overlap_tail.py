"""r87: gap 1 (overlap tail). Part A: exact brute-force of the switching bound.
Part B: constants of the tail theorem (float, log-scale). Run: python -I scripts/r87_overlap_tail.py"""
import itertools, math, random

def pms(n, forb):
    def rec(avail):
        if not avail: yield (); return
        a = avail[0]
        for b in avail[1:]:
            if (a, b) in forb: continue
            rest = [v for v in avail if v != a and v != b]
            for m in rec(rest): yield ((a, b),) + m
    return list(rec(list(range(n))))

def rand_graph(n, maxdeg, rng, tries=200):
    deg = [0]*n; E = set()
    for _ in range(tries):
        a, b = sorted(rng.sample(range(n), 2))
        if (a, b) in E or deg[a] >= maxdeg or deg[b] >= maxdeg: continue
        E.add((a, b)); deg[a] += 1; deg[b] += 1
    return E

def matchings(F, k):
    for S in itertools.combinations(sorted(F), k):
        vs = [v for e in S for v in e]
        if len(set(vs)) == 2*k: yield S

rng = random.Random(1); checked = 0
for n in (10, 12):
    for Lp in (1, 2):
        for _ in range(6):
            U = rand_graph(n, Lp, rng)
            Ms = pms(n, U)
            if not Ms: continue
            Ms = [set(m) for m in Ms]; N = len(Ms)
            # Lemma 1: P(S in M) <= (n-2s+1-4L')^{-s}, all matchings S of K_n-U with s<=3
            alle = [e for e in itertools.combinations(range(n), 2) if e not in U]
            for s in (1, 2, 3):
                d = n - 2*s + 1 - 4*Lp
                if d <= 0: continue
                for S in matchings(alle, s):
                    p = sum(1 for m in Ms if set(S) <= m) / N
                    assert p <= d**(-s) + 1e-12, (n, Lp, S, p, d)
                    checked += 1
            # factorial-moment bound for random F, maxdeg<=L=2
            F = rand_graph(n, 2, rng)
            for k in (1, 2, 3):
                d = n - 2*k + 1 - 4*Lp
                if d <= 0: continue
                nk = sum(1 for _ in matchings(F, k))
                EC = sum(math.comb(len(m & F), k) for m in Ms) / N
                assert EC <= nk * d**(-k) + 1e-12
print("A: switching + factorial-moment bounds hold,", checked, "matching instances")

# ---- Part B: tail theorem constants ----
lg = math.lgamma
def consts(n, L, ymin, ymax):
    K1 = n//20; k0 = n//4
    lam = lambda k: n*L/(2*(n-2*k+1-4*L))
    lam1, lam2 = lam(K1), lam(k0)
    lrho = (n/2)*math.log(ymax) + k0*math.log(lam2) - lg(k0+1)            # log rho
    lrho_t = lrho + lam1*math.log(1/ymin)                                    # rho' (tilted prob of X>=k0)
    return lam1, lam2, lrho, lrho_t, K1

def logB(n, L, ymin, ymax, s, c):
    """log of Chernoff bound for P(T_j>=s), j<=L; optimise 1+u over a grid. c=consts."""
    lam1, lam2, lrho, lrho_t, K1 = c
    best = 1e300
    for v in [1+0.1*i for i in range(0, 80)]:
        up = ymax*v - 1; r = math.e*up*lam2/K1
        if r >= 0.9: continue
        R = (K1+1)*math.log(r) - math.log(1-r)
        # (e^{lam1 up'} + R + rho)/D  <=  exp(lam1*g) * (1 + R e^{-lam1 up} + rho e^{-lam1 up})
        extra = math.log1p(math.exp(R) + math.exp(lrho))
        val = L*(lam1*(up + math.log(1/ymin)) + extra) - s*math.log(v)
        best = min(best, val)
    return best

def moments(n, L, ymin, ymax):
    c = consts(n, L, ymin, ymax)
    assert c[2] < -50 and c[3] < -50, ("rho not negligible", n, L, c)
    ltail = math.log(L) + c[3]
    a1 = a2 = 0.0; ds = 0.1*L*L
    s = 0.0
    while s < 14*L*L:
        B = min(1.0, math.exp(ltail) + math.exp(min(0.0, logB(n, L, ymin, ymax, s, c))))
        a1 += B*ds; a2 += 2*s*B*ds; s += ds
    cap = n*L/2*math.exp(ltail)   # contribution of the bad event, T<=nL/2
    return a1/L**2 + cap/L**2, a2/L**4 + cap*n*L/2/L**4

worst = (0, 0)
for (ymin, ymax) in ((0.5, 3.0), (1.0, 3.0)):
    for n in (6*10**4, 10**5, 10**6, 10**8):
        for L in sorted({1, 2, 5, 20, int(n**(1/3)), int(n**0.45), int(n**0.5/2)}):
            if L < 1 or L > n**0.5/2: continue
            m1, m2 = moments(n, L, ymin, ymax)
            worst = (max(worst[0], m1), max(worst[1], m2))
            assert m1 < 6.5 and m2 < 45, (n, L, m1, m2)
print("B: E T_j <= %.2f L^2, E T_j^2 <= %.2f L^4 (y in [1/2,3], n>=6e4, L<=sqrt(n)/2)" % worst)

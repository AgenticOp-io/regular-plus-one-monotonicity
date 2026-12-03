# r97: adversarial numerics for the r95 (R2*) assembly. python -I scripts/r97_review.py
import itertools, math
from collections import Counter
from fractions import Fraction
from decimal import Decimal, getcontext
import numpy as np
getcontext().prec = 60

def pms(n):
    def rec(vs):
        if not vs: yield []; return
        a = vs[0]
        for i in range(1, len(vs)):
            for r in rec(vs[1:i] + vs[i+1:]): yield [(a, vs[i])] + r
    return list(rec(list(range(n))))

def eidx(n): return {e: k for k, e in enumerate(itertools.combinations(range(n), 2))}
def mask(m, ix): return sum(1 << ix[e] for e in m)

def tuples(n, L):
    ix = eidx(n); P = [mask(m, ix) for m in pms(n)]
    out = []
    def rec(t, U):
        if len(t) == L: out.append(tuple(t)); return
        for p in P:
            if not p & U: rec(t + [p], U | p)
    rec([], 0); return out, P

def ln(x): return Decimal(x.numerator) / Decimal(x.denominator) if False else (Decimal(x.numerator) / Decimal(x.denominator)).ln()

# ---- A. exact nu_L x nu_L: Delta(y) = ln E y^T - (y-1)k1 - (y-1)^2 k2/2
def exactA(n, L):
    tp, P = tuples(n, L)
    F = Counter()
    for t in tp:
        m = 0
        for p in t: m |= p
        F[m] += 1
    ms = np.array(list(F), dtype=np.uint64); w = np.array([F[m] for m in F], dtype=np.float64); w /= w.sum()
    hist = np.zeros(n * L // 2 + 1)
    for i in range(0, len(ms), 200):
        c = np.bitwise_count(ms[i:i+200, None] & ms[None, :]).astype(np.int64)
        hist += np.bincount(c.ravel(), weights=(w[i:i+200, None] * w[None, :]).ravel(), minlength=len(hist))[:len(hist)]
    assert abs(hist.sum() - 1) < 1e-9
    t = np.arange(len(hist))
    k1 = (hist * t).sum(); k2 = (hist * t * (t - 1)).sum() - k1**2
    E = n * L / 2
    k1f = n * L * L / (2 * (n - 1))
    padj = L * (L - 1) / ((n - 1) * (n - 2)); Nd = E * (E - 1) - n * L * (L - 1)
    pd = 4 * Nd / (n * (n - 1) * (n - 2) * (n - 3))
    k2f = n * L * (L - 1) * padj + Nd * pd - k1f**2
    assert abs(k1 - k1f) < 1e-9 and abs(k2 - k2f) < 1e-9, (k1, k1f, k2, k2f)
    res = {}
    for y in (0.5, 2.0, 3.0):
        d = math.log((hist * y**t).sum()) - (y - 1) * k1f - (y - 1)**2 * k2f / 2
        res[y] = d
    return res

print("A. exact Delta(y)=lnE y^T - quad  (NUMERICS); scaled by n^2/L^4")
for n, L in [(6, 2), (8, 2), (6, 3), (8, 3)]:
    r = exactA(n, L)
    print(n, L, {y: (round(d, 6), round(d * n**2 / L**4, 3)) for y, d in r.items()})
    assert all(abs(d) * n**2 / L**4 < 50 for d in r.values())

# ---- B. link: nu_L vs Seq at (8,3), fixed F
def linkB(n, L, x):
    tp, P = tuples(n, L)
    def Phi(U): return sum(1 for p in P if not p & U)
    cache = {}
    def phi(U):
        if U not in cache: cache[U] = Phi(U)
        return cache[U]
    F = 0
    for p in tp[0]: F |= p
    sn = sw = nu = Fraction(0); z = 0
    for t in tp:
        U = 0; wseq = Fraction(1)
        for p in t:
            wseq /= phi(U); U |= p
        T = bin(F & U).count("1")
        sn += wseq * x**T; sw += wseq; nu += x**T; z += 1
    Eseq, Enu = sn / sw, nu / z
    # (a): dnu/dSeq ∝ prod zeta(U_j); check E_nu = E_Seq[x^T W]/E_Seq[W]
    num = den = Fraction(0)
    for t in tp:
        U = 0; wseq = Fraction(1); W = Fraction(1)
        for j, p in enumerate(t):
            wseq /= phi(U)
            if j >= 1: W *= Fraction(phi(U), len(P))
            U |= p
        T = bin(F & U).count("1")
        num += wseq * W * x**T; den += wseq * W
    assert num / den == Enu
    return float(Eseq), float(Enu)
print("B. link (a) exact at (8,3); E_Seq vs E_nu of x^T for fixed F, x=2:", linkB(8, 3, Fraction(2)))
a, b = linkB(8, 3, Fraction(2)); assert a != b  # nu_L != Seq

# ---- C. r63 per-factor: (lnZ - F2) n^2/Lam^3 at growing n (scaling shape only)
def Zlog(n, host, w, PM):
    ix = eidx(n); wl = {ix[e]: w for e in host}
    tot = 0.0
    for m in PM:
        p = 1.0
        for e in m:
            k = ix[e]
            if k in wl: p *= 1 + wl[k]
        tot += p
    return math.log(tot / len(PM))
def F2(n, host, w):
    q1 = 1 / (n - 1); q2 = 1 / ((n - 1) * (n - 3)); ka = q2 - q1**2
    c1 = w * len(host); s = Counter()
    for u, v in host: s[u] += w; s[v] += w
    c2 = -0.5 * sum(x * x for x in s.values()) + 0.5 * w * w * len(host)
    return c1 * q1 + c2 * q2 + ka * c1**2 / 2
print("C. r63 shape: (lnZ-F2)*n^2/Lam^3 for circulant hosts")
for lam, offs in [(2, [1]), (4, [1, 2])]:
    for w in (-1.0, 2.0):
        row = []
        for n in (8, 10, 12, 14):
            PM = pms(n)
            host = {tuple(sorted((i, (i + o) % n))) for i in range(n) for o in offs}
            r = (Zlog(n, host, w, PM) - F2(n, host, w)) * n**2 / lam**3
            row.append(round(r, 2))
        print(" Lam", lam, "w", w, row)
        assert all(abs(r) < 200 for r in row)

# ---- D. L=1 exact, large n
def dfact(k): return math.prod(range(1, 2 * k, 2))
def d_(k): return sum((-1)**j * math.comb(k, j) * dfact(k - j) for j in range(k + 1))
def exactD(n, y):
    m = n // 2; tot = dfact(m); y = Fraction(y)
    E = sum(math.comb(m, t) * d_(m - t) * y**t for t in range(m + 1)) / tot
    pm = [math.comb(m, t) * d_(m - t) / tot for t in range(m + 1)]
    k1 = n / (2 * (n - 1)); Ed = n / 2; Nd = Ed * (Ed - 1); pd = 4 * Nd / (n * (n - 1) * (n - 2) * (n - 3))
    k2 = Nd * pd - k1**2
    m1 = sum(t * p for t, p in enumerate(pm)); m2 = sum(t * (t - 1) * p for t, p in enumerate(pm))
    assert abs(m1 - k1) < 1e-9 and abs(m2 - m1**2 - k2) < 1e-9
    yy = float(y)
    return float(ln(E)) - (yy - 1) * k1 - (yy - 1)**2 * k2 / 2
print("D. L=1 exact: Delta*n^2")
for y in (Fraction(1, 2), 2, 3):
    row = [round(exactD(n, y) * n**2, 4) for n in (20, 40, 80)]
    print(" y", y, row)
    assert abs(row[2]) < 5

# ---- E. independent recompute of Psi(x) vs quadratic, n=1e6 (own float code, not r95's)
def psi_gap(n, L, x):
    q1 = 1 / (n - 1); q2 = 1 / ((n - 1) * (n - 3)); ka = q2 - q1**2
    a0 = n * L / (2 * (n - 1)); beta = n * q2 - ka * n**2 / 4; B = -beta * L**2 / 2 + n * q2 * L / 4
    s = 0.0; tot = 0.0
    for j in range(L, 0, -1):
        yj = x * math.exp(-q1 * s)
        a = yj - 1; r = j - 1
        tot += (a0 + beta * L * r) * a + B * a * a
        s += a
    u = x - 1
    k1 = n * L * L / (2 * (n - 1)); E = n * L / 2
    padj = L * (L - 1) / ((n - 1) * (n - 2)); Nd = E * (E - 1) - n * L * (L - 1)
    pd = 4 * Nd / (n * (n - 1) * (n - 2) * (n - 3)); k2 = n * L * (L - 1) * padj + Nd * pd - k1**2
    return (tot - u * k1 - u * u * k2 / 2) * n**2 / L**4
print("E. n^2 (Psi-quad)/L^4 (r95 claims 0.58 at x=2, 3.98 at x=3 for L=sqrt n/3)")
n = 10**6
for x in (2.0, 3.0, 0.5):
    row = [round(psi_gap(n, L, x), 3) for L in (10, 100, 333)]
    print(" x", x, row)
    assert all(abs(v) < 8 for v in row)
print("ALL ASSERTS PASS")

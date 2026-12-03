"""r112: audit of the inputs of prop:peel-cubic-cancels.  Run: python -I v2/scripts/r112_peel.py
Exact Fractions for rational identities; Decimal (80 digits) only for logs."""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
from itertools import combinations
import math
getcontext().prec = 80

def N0(n): return Fr(n * (n - 1), 2)

# ---- 1. psi in closed form: a = m - e, b = N0 - m (constant), psi = (a+b)log(a+b) - a log a - b log b
def derivs(n, D, e):
    m = Fr(D * n, 2); a = m - e; b = N0(n) - m
    lam = a / (a + b)
    d1 = lam                                   # exp(psi')
    d2 = -1 / a + 1 / (a + b)
    d3 = -1 / a**2 + 1 / (a + b)**2
    d4 = -2 / a**3 + 2 / (a + b)**3
    return lam, d2, d3, d4, a, b

for n in (10, 100, 10**4):
    for D in (n // 4, n // 3, n // 2, (2 * n) // 3):
        lam0 = Fr(D, n - 1)
        for e in (0, 3, 17):
            lam, d2, d3, d4, a, b = derivs(n, D, Fr(e))
            assert d2 == -(1 - lam) / (lam * (N0(n) - e))                 # psi''
        lam, d2, d3, d4, a, b = derivs(n, D, Fr(0))
        assert lam == lam0
        assert d3 == -(1 - lam0**2) / (lam0**2 * N0(n)**2)                # psi'''(0)
        assert d2 == -(1 - lam0) / (lam0 * N0(n))

# ---- 2. cubic cancellation, A, B and the lambda polynomial identities
A = lambda l: -(1 - l * l) / (2 * l * l)
B = lambda l: 2 * (1 - l) / l
for l in [Fr(k, 17) for k in range(1, 17)]:
    tot = A(l) + B(l) / (2 * l) - (1 - l)**2 / (2 * l * l)
    assert tot == 0
    # L^4/n^2 identity of rem:peel-kappa3
    P = (Fr(7, 12) * (l - 1) * (l * l + l + 1) + Fr(1, 4) * (l - 1) - 2 * (l - 1)
         + Fr(1, 4) * (l - 8) * (l - 1)**2 - Fr(5, 6) * (l - 1)**3)
    assert P == 0
# degree <= 3 polynomials vanishing at 16 points vanish identically.

# ---- 3. exact kappa_1, kappa_2 of T for any S_n-invariant L-regular law
def kappa(n, L):
    n0 = N0(n); mE = Fr(L * n, 2)
    k1 = mE * mE / n0
    Na = n * (n - 1) * (n - 2)                       # ordered adjacent edge pairs of K_n
    Nd = n0 * (n0 - 1) - Na                          # ordered disjoint pairs
    pa = Fr(n * L * (L - 1), Na)
    pd = (mE * (mE - 1) - n * L * (L - 1)) / Nd
    k2 = Na * pa * pa + Nd * pd * pd - k1 * k1       # E (T)_2 - (E T)^2
    return k1, k2

worst2 = Fr(0)
for n in [10**3, 10**4, 10**6, 10**8]:
    for L in sorted({2, 3, 10, int(n**(1/3)), int(n**0.5 / 6), int(n**0.5 / 2)}):
        if L < 2: continue
        k1, k2 = kappa(n, L)
        assert k1 == Fr(L * L * n, 2 * (n - 1))
        r = abs(k2 - (Fr(-L**3, n) + Fr(L * L, n))) * Fr(n * n, L**4)
        worst2 = max(worst2, r)
assert worst2 < 3, worst2                            # kappa2 = -L^3/n + L^2/n + O(L^4/n^2), const <3 on grid
print("kappa2 error const (grid max):", float(worst2))

# ---- 4. exact assembly: f(L) + (y-1)k1 + (y-1)^2 k2/2 with y = 1/lambda(Ln) is O(L^2/n + L^4/n^2)
def psi(n, D, e):
    m = Decimal(D * n) / 2; e = Decimal(Fr(e).numerator) / Decimal(Fr(e).denominator); a = m - e; b = Decimal(n * (n - 1)) / 2 - Decimal(D * n) / 2
    ln = lambda x: x.ln()
    return (a + b) * ln(a + b) - a * ln(a) - b * ln(b)

worst4 = Decimal(0)
for n in [10**4, 10**6, 10**8]:
    for lam in (Fr(1, 3), Fr(1, 2), Fr(2, 3)):
        D = int(lam * (n - 1))
        lam_ = Fr(D, n - 1)
        for L in sorted({2, 5, int(n**(1/3)), int(n**0.5 / 6), int(n**0.5 / 2)}):
            s = Fr(L * n, 2)
            f = psi(n, D, 2 * s) - 2 * psi(n, D, s) + psi(n, D, 0)
            lamL = (Fr(D * n, 2) - L * n) / (N0(n) - L * n)
            y = 1 / lamL
            k1, k2 = kappa(n, L)
            dec = lambda q: Decimal(q.numerator) / Decimal(q.denominator)
            E = f + dec(y - 1) * dec(k1) + dec(y - 1)**2 * dec(k2) / 2
            scale = Decimal(L * L) / n + Decimal(L**4) / Decimal(n)**2
            worst4 = max(worst4, abs(E) / scale)
            # the cubic order is gone: E*n/L^3 must be << 1 at L=n^{1/3}
assert worst4 < 3, worst4
print("assembly |E|/(L^2/n+L^4/n^2) grid max:", float(worst4))

# ---- 5. L = 1: factorial moments of overlap of two uniform perfect matchings, E(T)_k = prod (n/2-i)/(n-1-2i)
def matchings(vs):
    if not vs: yield (); return
    a = vs[0]
    for i in range(1, len(vs)):
        b = vs[i]; rest = vs[1:i] + vs[i + 1:]
        for m in matchings(rest): yield ((a, b),) + m
for n in (4, 6, 8):
    Ms = [frozenset(m) for m in matchings(tuple(range(n)))]
    for k in range(1, n // 2 + 1):
        tot = sum(math.comb(len(m1 & m2), k) * math.factorial(k) for m1 in Ms for m2 in Ms)
        ex = Fr(tot, len(Ms)**2)
        pred = Fr(1)
        for i in range(k): pred *= Fr(n // 2 - i, n - 1 - 2 * i)
        assert ex == pred, (n, k)
for n in (10**3, 10**6):                                   # E y^T = e^{(y-1)/2}(1+O_y(1/n)) via the exact series
    for y in (Fr(1, 2), Fr(2), Fr(6)):
        S = Decimal(0); t = Decimal(1); fac = Decimal(1)
        for k in range(0, 200):
            if k: t *= Decimal((y - 1).numerator) / Decimal((y - 1).denominator) * Decimal(n // 2 - (k - 1)) / Decimal(n - 1 - 2 * (k - 1)) / k
            S += t
            if n // 2 - k <= 0: break
        err = abs(S / (Decimal((y - 1).numerator) / Decimal((y - 1).denominator) / 2).exp() - 1)
        assert err < Decimal(30) * Decimal(float(y)) / n, (n, y, err)

# ---- 6. y-range: y* in [1/2, Y], Y = 2/c, for n >= n0 and L <= sqrt(n)/(3w), slack 1+x allowed for the O(1/n+L^2/n^2) factor
for c in (Fr(1, 10), Fr(1, 4), Fr(1, 2)):
    Y = 2 / c; w = max(Y - 1, 1)
    n0 = max(10**6, 6 * 10**4 * w * w, 4000 * Y**3); n0 = int(n0) + (int(n0) % 2)
    for n in (n0, 10 * n0):
        L = int(math.sqrt(n) / (3 * float(w)))
        for D in (math.ceil(c * n), n - 1 - math.ceil(c * n)):
            lamL = (Fr(D * n, 2) - L * n) / (N0(n) - L * n)
            assert lamL >= c / 2 + Fr(1, 100) * c / 2 and 1 / lamL >= 1
            assert 1 / lamL <= Y / Fr(1001, 1000)       # room for an extra factor e^{C(1/n+L^2/n^2)}, C(c) <= 1e3*...
print("r112_peel.py: all asserts pass")

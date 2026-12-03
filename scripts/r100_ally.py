"""r100: extend the (R2*) chain to y in [1/2,Y]. Run: python -I scripts/r100_ally.py   (< 2 min)
P1 r88 Theorem R with general Y (Fractions): A0(Y) on a grid.
P2 r63 step-C polynomial constant K_p(w) = 125 w^3 + 294 w^2 in the regime Lam <= sqrt(n)/w (arithmetic of r63 s4(C)).
P3 Lemma Psi (r95 s3) for x in [1/2,Y]: |Psi-P2| <= C_Psi(x) L^4/n^2 with L <= sqrt(n)/(3w); step-0 range check.
P4 r94 Lemma I constant with kappa = Y^2, A' = A0(Y)+7 a^2; final constant C(Y)."""
import math, mpmath as mp
from fractions import Fraction as Fr
import importlib.util, sys, os
spec = importlib.util.spec_from_file_location("r95", os.path.join(os.path.dirname(os.path.abspath(__file__)), "r95_link.py"))
# r95_link has an `if __name__` guard, so import is cheap
r95 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r95)

def omega(Y): return max(Y - 1, 1)
def n0(Y):    return max(10**6, int(6e4 * omega(Y) ** 2), 4000 * Y ** 3)   # r63: n>=6e4 w^2; Lemma I: 4h<1/3000 needs n >~ 3800 Y^3
def Lmax(n, Y): return max(2, int(math.isqrt(n) / (3 * omega(Y))))

# ---------- P1: r88 Theorem R for general Y ----------
def A0(n, L, Y):
    """n^2/L * bound on |dlnZ-(y-1)/(n-1)|, y in [1/2,Y], deg U<=L, deg F1<=2L. kap=Y^2 replaces 9, kap^2 replaces 81."""
    Y = Fr(Y); k = Y * Y; a = Y - 1            # |y-1| <= Y-1 (Y>=3/2)
    L1 = 2 * L; n = Fr(n); L = Fr(L)
    d1 = n - 2 - 2 * L; d2 = n - 4 - 2 * L
    assert d2 > 0
    xbar = k * (n - 2) * L1 / (2 * d2)
    p_cr = k / d1; assert p_cr < Fr(1, 2)
    dmax = (k * k * n * L / (d1 * d2)) / (1 - p_cr)
    sL = n - 2 - 2 * L - 2 * L1 - 2 * xbar
    sU = n - 2 + 2 * (k - 1) * L1 + 2 * xbar
    assert sL > 1
    pU = 1 / (sL + 1 - dmax); pL = (1 - dmax) / (sU + 1); pb = 1 / (n - 1)
    dp = max(pU - pb, pb - pL)
    assert a * pU < Fr(1, 2)
    t2 = a * a * pU * pU / (1 - a * pU)       # |ln(1+t)-t| <= t^2/(1-|t|), |t|<=a pU
    return (a * dp + t2) * n * n / L

def P1():
    out = {}
    for Y in [3, 4, 5, 8, 10, 20, 50, 100]:
        w = omega(Y); worst = 0; arg = None
        for n in sorted({n0(Y), 4 * n0(Y), 10**8, 10**10, 10**14, 10**18}):
            lm = Lmax(n, Y)
            for L in sorted({1, 2, 10, lm // 100 or 1, lm // 10 or 1, lm}):
                if L > lm and L > 2: continue
                v = float(A0(n, L, Y))
                if v > worst: worst, arg = v, (n, L)
        out[Y] = worst
        print(f"P1 Y={Y}: n0={n0(Y):.3g}, max A0 over grid = {worst:.1f} at (n,L)={arg}; A0/Y^2 = {worst/Y**2:.2f}")
        assert worst <= 1.2 * Y ** 5, (Y, worst)     # polynomial claim, A0(Y) <= 1.2 Y^5 on the grid (the Y^5 is kap^2*a from the delta term)
    return out

# ---------- P2: K_p ----------
def K(w):
    try: return 125 * w ** 3 + 50 * w ** 2 * math.exp(2 * w ** 2)       # r63 as stated
    except OverflowError: return float('inf')
def Kp(w): return 125 * w ** 3 + 294 * w ** 2                              # regime Lam <= sqrt(n)/w
def P2():
    g0 = lambda w: math.e ** 2 * w * w / (1 - 0.045)            # r63 s2: g0 <= 7.77 w^2 (rho0<=0.045)
    assert g0(1) <= 7.78
    expo = g0(1) / 4; assert expo <= 1.95                        # A0 l^2 = g0 Lam^2/(4n) <= 1.95 w^2 Lam^2/n <= 1.95 if Lam<=sqrt(n)/w
    assert 107.5 + 1.6 + 4.8 + 8.4 <= 125 and 40.6 * math.exp(1.95) + 7.8 <= 294
    for Y in [3, 10, 100]:
        w = omega(Y); print(f"P2 w={w}: K(w)={K(w):.3g} (e^(2w^2) form)  K_p(w)={Kp(w):.4g}")
    assert Kp(1) <= K(1)

# ---------- P3: Lemma Psi on [1/2,Y] ----------
mp.mp.dps = 50
def CPsi(x): return r95.C_Psi(x)
def P3():
    worst = 0
    for Y in [3, 5, 10, 30, 100]:
        w = omega(Y)
        for n in sorted({n0(Y), 10**8}):
            for L in sorted({2, 3, 10, 100, Lmax(n, Y)}):
                if L > Lmax(n, Y): continue
                K1, K2 = r95.k12(n, L)
                for x in [0.5, 1.2, 2, 3, Y / 2, Y]:
                    Psi, main, ys = r95.Psi_parts(n, L, x)
                    assert all(min(x, 1) <= y <= max(x, 1) for y in ys)        # step 0: y0_j between 1 and x
                    P2v = (x - 1) * mp.mpf(K1.numerator) / K1.denominator + (x - 1) ** 2 * mp.mpf(K2.numerator) / K2.denominator / 2
                    r = mp.mpf(L) ** 4 / mp.mpf(n) ** 2
                    tot = abs(Psi - P2v) / r; E = abs(Psi - main) / r
                    assert tot <= CPsi(x) and E <= r95.C_E(x), (Y, n, L, x, float(tot), CPsi(x))
                    worst = max(worst, float(tot / CPsi(x)))
    print(f"P3 max |Psi-P2|/(C_Psi L^4/n^2) = {worst:.3f} (<=1 asserted), x up to Y=100, L<=sqrt(n)/(3w)")
    # step-0 smallness: x*eps*L <= Y/(3 w sqrt n) <= 5e-4 < 1.0009e-3 used by r95
    for Y in [3, 4, 10, 100, 10**4]:
        assert Y / (3 * omega(Y) * math.sqrt(n0(Y))) <= 5e-4 * 1.0001

# ---------- P4: Lemma I constant and final C(Y) ----------
def P4(A0w):
    rows = []
    for Y in [3, 4, 5, 8, 10, 20, 50, 100]:
        w = omega(Y); a = w if Y >= 2 else 1; kap = Y * Y
        n = n0(Y); L = Lmax(n, Y)
        Ap = A0w[Y] * 1.0 + 7 * (Y - 1) ** 2 * 1.000004       # A' = A0(Y) + 7 a^2 (a = max|y-1| = Y-1)
        c = Ap * L * L / n ** 2; h = math.expm1(c)
        assert 4 * h < 1 / 3000 and (n / 4) * math.log(4 * h) < -n, (Y, 4 * h)
        lemI = kap * (h / c) * n / (n - 8 * L) * Ap                # coefficient of L^4/n^2 in ln E_Q e^{cT}
        CR = 35 * Kp(w) + 2 * Kp(1) + math.ceil(lemI)
        link = Kp(1); favg = (15 * Kp(w) + Kp(1)) / 4
        Ctot = CR + link + favg + CPsi(Y)
        rows.append((Y, Ap, lemI, CR, Ctot))
        print(f"P4 Y={Y}: A'={Ap:.0f}, LemI coef={lemI:.0f} (<= 1.01 Y^2 A' = {1.01*kap*Ap:.0f}), C_R={CR:.4g}, total C(Y)={Ctot:.4g}, C/Y^7={Ctot/Y**7:.2f}")
        assert lemI <= 1.01 * kap * Ap
        assert Ctot <= 1.3 * Y ** 7 + 2e4 * Y ** 3, (Y, Ctot / Y ** 7)   # polynomial claim, degree 7 (kap*A0)
    return rows

if __name__ == "__main__":
    A = P1(); P2(); P3(); P4(A)
    print("ALL r100 CHECKS PASSED")

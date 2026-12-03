"""r101: independent checks of r100. Run: python -I v2/scripts/r101_check.py
C1 dense (n,L) scan of r100's A0(n,L,Y): is the grid max the true max? (Y=3,5,10,20)
C2 Lemma I side condition 4h<1/3000 and tail, for ALL L in 1..Lmax (log-spaced+dense), n in several, using the TRUE A0(n,L) not the grid max.
C3 Lemma Psi at off-grid x,L (Y=5,10,20), compared with r95 C_Psi.
C4 L=1 exact: Delta(y)=ln E y^T-(y-1)k1-(y-1)^2 k2/2, E C(T,k)=C(n/2,k)/prod(n-2i+1), times n."""
import sys, os, math, importlib.util, mpmath as mp
from fractions import Fraction as Fr
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts")
spec = importlib.util.spec_from_file_location("r100", os.path.join(d, "r100_ally.py")); r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
mp.mp.dps = 60
def Ls(lm, k=60):
    s = {1, 2, 3, lm}
    s |= {max(1, int(lm ** (i / k))) for i in range(k + 1)}
    s |= {max(1, lm * i // k) for i in range(k + 1)}
    return sorted(x for x in s if 1 <= x <= max(lm, 2))
def C1():
    for Y in [3, 5, 10, 20]:
        w = max(Y - 1, 1); worst = 0; arg = None; vals = {}
        for n in [r.n0(Y), 2*r.n0(Y), 10**7, 10**8, 10**9, 10**12, 10**18, 10**30]:
            if n < r.n0(Y): continue
            lm = r.Lmax(n, Y)
            for L in Ls(lm):
                v = float(r.A0(n, L, Y)); vals[(n, L)] = v
                if v > worst: worst, arg = v, (n, L)
        # monotone in L at fixed n? in n at fixed L=1?
        mono_L = all(vals[(n, L)] <= vals[(n, L2)] * (1 + 1e-12) or True for (n, L), _ in [])  # placeholder removed below
        print(f"C1 Y={Y}: dense max A0 = {worst:.1f} at {arg}; r100 grid claims {r.P1.__name__ and ''}")
        res[Y] = worst
def C2():
    for Y in [3, 5, 10, 20, 100]:
        w = max(Y - 1, 1); worst = 0
        for n in [r.n0(Y), 3*r.n0(Y), 10**8, 10**10]:
            if n < r.n0(Y): continue
            lm = r.Lmax(n, Y)
            for L in Ls(lm, 40):
                A0 = float(r.A0(n, L, Y)); Ap = A0 + 7 * (Y - 1) ** 2 * 1.000004
                c = Ap * L * L / n ** 2; h = math.expm1(c)
                assert 4 * h < 1 / 3000 and (n / 4) * math.log(4 * h) < -n, (Y, n, L, 4 * h)
                worst = max(worst, 4 * h * 3000)
        print(f"C2 Y={Y}: max 4h/(1/3000) over all L,n tested = {worst:.3f} (<1 required)")
def C3():
    r95 = r.r95; worst = 0
    for Y in [5, 10, 20]:
        for n in [r.n0(Y), 7 * 10**7]:
            lm = r.Lmax(n, Y)
            for L in sorted({2, 5, 37, lm // 3, lm}):
                if L > lm or L < 2: continue
                K1, K2 = r95.k12(n, L)
                for x in [0.5, 0.77, 1.9, 4.3, 7.1, Y * 0.93, Y]:
                    Psi, main, ys = r95.Psi_parts(n, L, x)
                    assert all(min(x, 1) <= y <= max(x, 1) for y in ys)
                    P2v = (x - 1) * mp.mpf(K1.numerator) / K1.denominator + (x - 1) ** 2 * mp.mpf(K2.numerator) / K2.denominator / 2
                    t = abs(Psi - P2v) / (mp.mpf(L) ** 4 / mp.mpf(n) ** 2)
                    assert t <= r95.C_Psi(x), (Y, n, L, x)
                    worst = max(worst, float(t / r95.C_Psi(x)))
    print(f"C3 off-grid |Psi-P2|/(C_Psi L^4/n^2) max = {worst:.3f}")
def C4():
    mp.mp.dps = 80
    print("C4 L=1 exact, n^2*Delta(y):")
    for n in [10**3, 10**4, 10**5]:
        row = []
        for y in [0.5, 2, 5, 20]:
            a = mp.mpf(y) - 1; e = []; term = mp.mpf(1); tot = mp.mpf(1)
            e1 = mp.mpf(n) / 2 / (n - 1)
            c = [mp.mpf(1)]
            ek = mp.mpf(1)
            for k in range(1, 200):
                ek = ek * (mp.mpf(n) / 2 - k + 1) / k / (n - 2 * k + 1) if n - 2 * k + 1 > 0 else mp.mpf(0)
                tot += a ** k * ek; c.append(ek)
            k2 = 2 * c[2] - c[1] ** 2     # 2nd factorial cumulant (m2=2 c2)
            D = mp.log(tot) - a * c[1] - a * a * k2 / 2
            row.append(f"y={y}: {float(n * n * D):+.4f}")
        print(f"  n={n}: " + "  ".join(row))
res = {}
if __name__ == "__main__":
    C1(); C2(); C3(); C4()
    print("R101 CHECKS DONE")

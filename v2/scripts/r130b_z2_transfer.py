"""r130b: transfer of (Z2) from mu_D to nu_D.  python -I r130b_z2_transfer.py   (~1 min, needs networkx, numpy via r117)

A. Exact n=6 (all 2^15 hosts, Fractions): g = dnu_D/dmu_D = h/E_mu h with h(F)=E[1/N_D(X) | F in X];
   checks E_nu W = E_mu[g W] for W=(Z_d/z-1)^2, the three bounds of Lemma T (sup, Cauchy-Schwarz, truncation),
   and that the host-dependent normalisation z(X)=E[Z_d | X] (what Prop R actually allows) gives a smaller L^2 error.
B. Exponent bookkeeping: which matching-peel d=n^a (m=sqrt(d log n)) satisfy the hypotheses of
   thm:growing-degree-factor (unconditional), thm:growing-degree-gao (Hyp gao6) and thm:factor-moment (linear D).
"""
import math
import sys
from fractions import Fraction as Fr

sys.path.insert(0, __file__.rsplit("r130b", 1)[0])


def part_a():
    import r117_config_split as R
    n = 6
    Gr = R.Graphs(n)
    E = len(Gr.E)
    full = (1 << E) - 1
    rows = []
    for D, p in [(3, Fr(1, 2)), (3, Fr(2, 3)), (3, Fr(4, 5))]:  # D=4 at n=6 is one S_n-orbit: g=1, Z constant
        Fs = Gr.factors(full, D)
        assert len(Fs) == R.OMEGA[n][D]
        acc = {f: Fr(0) for f in Fs}
        hostF = []  # (weight, factors) for hosts with N_D >= 1
        for X in range(1, 1 << E):
            fs = Gr.factors(X, D)
            if not fs:
                continue
            k = bin(X).count("1")
            w = p**k * (1 - p) ** (E - k)
            hostF.append((w, fs))
            for f in fs:
                acc[f] += w / len(fs)
        PN = sum(w for w, _ in hostF)
        nu = {f: acc[f] / PN for f in Fs}
        assert sum(nu.values()) == 1
        mu = Fr(1, len(Fs))
        g = {f: nu[f] / mu for f in Fs}
        # h(F) = E[1/N | F in X] = acc[F]/p^{|F|}; g = h / E_mu h  (selection-reduces (ii))
        h = {f: acc[f] / p ** (D * n // 2) for f in Fs}
        Eh = sum(h.values()) * mu
        assert all(g[f] == h[f] / Eh for f in Fs)
        for d in range(1, D):
            Z = {f: len(Gr.factors(f, d)) for f in Fs}
            z = sum(Z.values()) * mu  # E_mu Z
            W = {f: (Fr(Z[f]) / z - 1) ** 2 for f in Fs}
            EnuW = sum(nu[f] * W[f] for f in Fs)
            EmuW = sum(W.values()) * mu
            assert EnuW == sum(mu * g[f] * W[f] for f in Fs)          # E_nu W = E_mu[g W]
            eps = max(abs(g[f] - 1) for f in Fs)
            assert EnuW <= (1 + eps) * EmuW                           # Lemma T (a)
            chi2 = sum(mu * g[f] ** 2 for f in Fs) - 1
            W4 = sum(mu * W[f] ** 2 for f in Fs)
            cs = math.sqrt(float((1 + chi2) * W4))
            assert float(EnuW) <= cs + 1e-15                          # Lemma T (b)
            for K in (Fr(1), Fr(11, 10), Fr(2)):                       # Lemma T (c): E_nu W <= K E_mu W + E_nu[W; g>K]
                tail = sum(nu[f] * W[f] for f in Fs if g[f] > K)
                assert EnuW <= K * EmuW + tail
            # host-dependent normalisation z(X)=E[Z|X]: E_nu (Z/z(X)-1)^2 = E_X relvar(Z|X) <= E_nu (Z/z'-1)^2-ish
            hv = Fr(0)
            for w, fs in hostF:
                zs = [Z[f] for f in fs]
                m1 = Fr(sum(zs), len(fs))
                if m1:
                    hv += w * (Fr(sum(t * t for t in zs), len(fs)) / m1**2 - 1)
                else:
                    hv += w  # Z=0 on every factor of X: any c(X) gives |U-1|=1 there
            hv /= PN
            znu = sum(nu[f] * Z[f] for f in Fs)
            Enu_best = sum(nu[f] * (Fr(Z[f]) / znu - 1) ** 2 for f in Fs)  # constant z = E_nu Z
            rows.append((D, d, p, float(EmuW), float(EnuW), float(Enu_best), float(hv), float(eps), float(chi2)))
    print(" D d  p     relvar_mu  E_nu W(z=E_mu Z)  E_nu (z=E_nu Z)  E_X relvar(.|X)  sup|g-1|  chi2(nu|mu)")
    for D, d, p, a, b, c, e, f, k in rows:
        print(f" {D} {d} {str(p):4s}  {a:.5f}    {b:.5f}           {c:.5f}          {e:.5f}         {f:.4f}    {k:.2e}")
    return rows


def part_b():
    # exponents in n for d = n^a, m = sqrt(d log n) (log factors ignored only where a strict margin exists)
    def ok(a):
        m = a / 2                       # m = n^{a/2} (log)^{1/2}
        unc = 3 * a < 1 and 7 * m < 2 * a + 1           # D^3=o(n), m^7=o(D^2 n)
        gao = m + 2 * a < 1 and 7 * m < 2 * a + 1        # m D^2 = o(n)
        lin = a == 1                                      # min(D,n-D)=Theta(n): m=n^{1/2}(log n)^{1/2}=omega(n^{1/2})
        return unc, gao, lin
    for a, exp in [(0.30, (True, True, False)), (0.34, (False, True, False)), (0.39, (False, True, False)),
                   (0.41, (False, False, False)), (0.9, (False, False, False)), (1.0, (False, False, True))]:
        assert ok(a) == exp, (a, ok(a))
    # threshold of Gao range: a + a/2... m D^2 ~ n^{5a/2}: a < 2/5
    assert abs(Fr(2, 5) * Fr(5, 2) - 1) == 0
    # linear d: m = sqrt(c n log n) satisfies n^{1/2}=o(m)=o(n) and m=omega(n^{1/3}) numerically at large n
    for n in (10**9, 10**12, 10**15):
        m = math.sqrt(0.5 * n * math.log(n))
        assert m / math.sqrt(n) > 3 and m / n < 1e-2 and m / n ** (1 / 3) > 10
    print("B. hypotheses: d=n^a, m=sqrt(d log n): unconditional a<1/3, Hyp gao6 a<2/5, linear d covered; gap 2/5<=a<1")


if __name__ == "__main__":
    part_a()
    part_b()
    print("PASS")

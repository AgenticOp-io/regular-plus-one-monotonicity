"""r135: transfer of (Z2) from mu_D to nu_D.  python -I r135_ui.py   (~1 min, numpy + networkx via r117)

Notation (r130): Y = Z_d/E_mu Z_d, W = (Y-1)^2, g = dnu_D/dmu_D = h/E_mu h, h(F) = E[1/N_D(F u R)], R ~ G(n,p) off F.
A. n=6, all 2^15 hosts, exact: Lemma H, E_nu Z^j = E_mu Z^j * E[R_Pj / R_N | N>=1] with R_P = P/E[P|e(X)], R_N = N/E[N|e(X)],
   P_j(X) = sum_{F in Omega_D(X)} Z_d(F)^j  (the edge-count factor cancels exactly); and E[N|e] = |Omega_D| (e)_k/(E)_k.
B. n=8, D=3,4, exact Fractions over iso types: h(F) by a subset-sum (zeta) transform over R in 2^(28-4D) hosts;
   checks Lemma C (E_nu Y-1)^2 <= chi^2 relvar_mu, Lemma U (bulk/tail split), and the moment form of E_nu W.
"""
import math
import sys
from fractions import Fraction as Fr

import numpy as np

sys.path.insert(0, __file__.rsplit("r135", 1)[0])
import r117_config_split as R  # noqa: E402


def ff(a, k):
    out = 1
    for i in range(k):
        out *= a - i
    return out


def part_a():
    n, D, p = 6, 3, Fr(1, 2)
    Gr = R.Graphs(n)
    E = len(Gr.E)
    k = D * n // 2
    Fs = Gr.factors((1 << E) - 1, D)
    Om = len(Fs)
    Zall = {f: [len(Gr.factors(f, d)) for d in range(1, D)] for f in Fs}
    # per edge count M: sums of N, P_j and of P_j/N over hosts with e(X)=M
    S = {}
    for X in range(1 << E):
        M = bin(X).count("1")
        fs = [f for f in Fs if f & X == f]
        s = S.setdefault(M, [0, 0, [[0, 0] for _ in range(D - 1)], [[Fr(0), Fr(0)] for _ in range(D - 1)]])
        s[0] += 1
        s[1] += len(fs)
        for di in range(D - 1):
            for j in (1, 2):
                P = sum(Zall[f][di] ** j for f in fs)
                s[2][di][j - 1] += P
                if fs:
                    s[3][di][j - 1] += Fr(P, len(fs))
    for M, s in S.items():  # E[N | e=M] = |Omega| (M)_k/(E)_k
        assert Fr(s[1], s[0]) == Om * Fr(ff(M, k), ff(E, k))
    w = {M: p**M * (1 - p) ** (E - M) * s[0] for M, s in S.items()}  # P(e(X)=M)
    PN = Fr(0)
    for X in range(1 << E):
        if any(f & X == f for f in Fs):
            M = bin(X).count("1")
            PN += p**M * (1 - p) ** (E - M)
    for di in range(D - 1):
        Z = [Zall[f][di] for f in Fs]
        for j in (1, 2):
            EmuZj = Fr(sum(z**j for z in Z), Om)
            # E_nu Z^j = E[P_j/N ; N>=1]/P(N>=1) (Fubini) ...
            EnuZj = sum(w[M] * s[3][di][j - 1] / s[0] for M, s in S.items()) / PN
            # ... = E_mu Z^j * E[R_P/R_N | N>=1], and E[P_j | e] = E_mu Z^j * E[N | e]
            for M, s in S.items():
                assert Fr(s[2][di][j - 1], s[0]) == EmuZj * Fr(s[1], s[0])
            ratio = Fr(0)
            for M, s in S.items():
                if s[1]:  # (R_P/R_N) = (P/N) / E_mu Z^j on each host with e=M
                    ratio += w[M] * s[3][di][j - 1] / s[0] / EmuZj
            assert EnuZj == EmuZj * ratio / PN
            print(f" A n=6 D=3 d={di+1} j={j}: E_nu Z^j/E_mu Z^j = E[R_P/R_N|N>=1] = {float(EnuZj / EmuZj):.6f}")


def zeta(c, K):
    for j in range(K):
        v = c.reshape(-1, 2, 1 << j)
        v[:, 1, :] += v[:, 0, :]
    return c


def h_exact(Gr, F, facs, p):
    """h(F) = sum_R p^|R| (1-p)^(K-|R|) / N_D(F u R), R over the K edges off F (exact)."""
    E = len(Gr.E)
    off = [i for i in range(E) if not F >> i & 1]
    K = len(off)
    idx = np.zeros(len(facs), dtype=np.int64)
    for j, i in enumerate(off):
        idx |= ((facs >> i) & 1) << j
    N = zeta(np.bincount(idx, minlength=1 << K).astype(np.int64), K)
    pc = np.array([bin(r).count("1") for r in range(1 << K)], dtype=np.int64)
    keys, cnt = np.unique(pc * (1 << 40) + N, return_counts=True)
    h = Fr(0)
    for key, c in zip(keys.tolist(), cnt.tolist()):
        kk, NN = divmod(key, 1 << 40)
        assert NN >= 1  # F itself
        h += c * p**kk * (1 - p) ** (K - kk) / NN
    return h


def part_b():
    n = 8
    Gr = R.Graphs(n)
    full = (1 << len(Gr.E)) - 1
    R.OMEGA[8].setdefault(4, 19355)  # 4-regular on 8 = complements of cubic
    rows = []
    for D in (3, 4):
        Fs = Gr.factors(full, D)
        assert len(Fs) == 19355
        facs = np.array(Fs, dtype=np.int64)
        members = {}
        for f in Fs:
            members.setdefault(Gr.typ(f, D), []).append(f)
        mu = {t: Gr.types[t][0] for t in members}
        assert sum(mu.values()) == 1
        for t, fs in members.items():
            assert Fr(len(fs), len(Fs)) == mu[t]
        Zt = {t: [len(Gr.factors(fs[0], d)) for d in range(1, D)] for t, fs in members.items()}
        for p in (Fr(1, 2), Fr(2, 3)):
            h = {}
            for t, fs in members.items():
                hs = {h_exact(Gr, f, facs, p) for f in fs[:3]}  # S_n-invariance + completeness of the type key
                assert len(hs) == 1
                h[t] = hs.pop()
            Eh = sum(mu[t] * h[t] for t in mu)
            g = {t: h[t] / Eh for t in mu}
            chi2 = sum(mu[t] * g[t] ** 2 for t in mu) - 1
            for di in range(D - 1):
                z = sum(mu[t] * Zt[t][di] for t in mu)
                Y = {t: Fr(Zt[t][di]) / z for t in mu}
                rv = sum(mu[t] * Y[t] ** 2 for t in mu) - 1
                EY = sum(mu[t] * g[t] * Y[t] for t in mu)
                EY2 = sum(mu[t] * g[t] * Y[t] ** 2 for t in mu)
                EW = sum(mu[t] * g[t] * (Y[t] - 1) ** 2 for t in mu)
                assert EW == EY2 - 2 * EY + 1                                   # moment form
                assert (EY - 1) ** 2 <= chi2 * rv                               # Lemma C
                for Mc in (2, 3):                                               # Lemma U
                    tail = sum(mu[t] * g[t] * Y[t] ** 2 for t in mu if Y[t] > Mc)
                    assert float(EW) <= float(rv) + max(1, Mc - 1) * math.sqrt(float(chi2 * rv)) + float(tail) + 1e-15
                tv = sum(abs(g[t] - 1) * mu[t] for t in mu) / 2
                rows.append((D, di + 1, p, len(mu), float(rv), float(EW), float(EY - 1),
                             math.sqrt(float(chi2 * rv)), float(chi2), float(tv)))
    print(" B n=8: D d  p   types relvar_mu  E_nu W    E_nu Y-1   sqrt(chi2*rv)  chi2      TV(nu,mu)")
    for D, d, p, nt, rv, ew, ey, cs, c2, tv in rows:
        print(f"        {D} {d} {str(p):4s} {nt:3d}  {rv:.5f}   {ew:.5f}  {ey:+.2e}  {cs:.2e}      {c2:.2e}  {tv:.2e}")


if __name__ == "__main__":
    part_a()
    part_b()
    print("PASS")

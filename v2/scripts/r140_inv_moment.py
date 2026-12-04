"""r140: exact checks for the size-bias lemma (Lemma S) and the pair-law bound (Lemma T).

python -I v2/scripts/r140_inv_moment.py      (~1-2 min; ends with PASS)

Lemma S: for any null host law Q, N = #D-factors, Y = N/E_Q N, P = Q(N>=1):
  dTV(nu_joint, pl_joint) = (1/2) E_Q[|1/P - Y|; N>=1] <= (1/2)(Q(N=0) + E_Q|Y-1|) <= (1/2)(rv + sqrt rv),
  E_pl[EN/N] = P,  E_pl[(EN/N)^2] = E_Q[EN/N; N>=1] (the inverse moment J).
Checked exactly (integer sums) with Q = uniform host on each class of: all graphs (G(n,1/2)), fixed edge count M,
fixed degree sequence; n=6 D=2,3 and n=7 D=2. Plus the chain
  dTV(nu_D, mu_D) <= sum_s w_s [dTV(nu_s, pl_s) + dTV(pl_s, mu_D)]   (float, tol 1e-12).
Lemma T (per host X, exact Fractions, n=6, (d,m)=(1,1),(1,2)):
  dTV(L^can(.|X), Unif Omega_D(X)) <= (1/2)[E_{F~U}|Z_d/Zbar - 1| + E_{G~Unif Omega_d^+}|N_m(X\\G)/nbar - 1|].
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import isqrt
import numpy as np


def edges_of(n):
    return list(combinations(range(n), 2))


def regular(n, D, E):
    """All D-regular spanning subgraphs of K_n as edge bitmasks."""
    idx = {e: i for i, e in enumerate(E)}
    out = []

    def rec(v, deg, mask):
        if v == n:
            out.append(mask)
            return
        need = D - deg[v]
        cand = [u for u in range(v + 1, n) if deg[u] < D]
        if need < 0 or need > len(cand):
            return
        for S in combinations(cand, need):
            for u in S:
                deg[u] += 1
            rec(v + 1, deg, mask | sum(1 << idx[(v, u)] for u in S))
            for u in S:
                deg[u] -= 1
    rec(0, [0] * n, 0)
    return out


def count_sub(factors, nE):
    """a[X] = #factors contained in X, all X (subset-sum zeta transform)."""
    a = np.zeros(1 << nE, dtype=np.int64)
    a[factors] = 1
    for i in range(nE):
        b = a.reshape(-1, 2, 1 << i)
        b[:, 1, :] += b[:, 0, :]
    return a


def lemma_S(n, D):
    E = edges_of(n)
    nE = len(E)
    Fs = regular(n, D, E)
    N = count_sub(Fs, nE)
    X = np.arange(1 << nE, dtype=np.int64)
    deg = np.zeros((n, 1 << nE), dtype=np.int64)
    for i, (u, v) in enumerate(E):
        bit = (X >> i) & 1
        deg[u] += bit
        deg[v] += bit
    keys = {
        "all (G(n,1/2))": np.zeros(1 << nE, dtype=np.int64),
        "edge count M": deg.sum(0) // 2,
        "degree seq": sum(deg[v] * (n ** v) for v in range(n)),
    }
    print(f"\n== Lemma S, n={n}, D={D}: {len(Fs)} D-factors of K_n, {1 << nE} hosts, "
          f"P(N>=1)={np.mean(N > 0):.4f}")
    c1_all = int((N > 0).sum())
    # nu_D(F) and per-class pieces need, per F, the hosts containing F
    sup = [(X & F) == F for F in Fs]
    nu_D = np.array([np.sum(1.0 / N[s]) for s in sup]) / c1_all
    tv_nu_mu = 0.5 * np.abs(nu_D - 1.0 / len(Fs)).sum()
    print(f"   dTV(nu_D, mu_D) at p=1/2: {tv_nu_mu:.3e}")
    print(f"   {'conditioning':16s} {'#cls':>6s} {'E_w rv':>10s} {'E_w dTV(nu,pl)':>15s} "
          f"{'E_w boundS':>11s} {'E_w dTV(pl,mu)':>15s} {'chain':>10s} {'E_w(J-P^2)':>11s}")
    for name, key in keys.items():
        uk, cls = np.unique(key, return_inverse=True)
        K = len(uk)
        Nmax = int(N.max())
        comb = cls * (Nmax + 1) + N
        u, cnt = np.unique(comb, return_counts=True)
        hist = [dict() for _ in range(K)]
        for c, k, m in zip((u // (Nmax + 1)).tolist(), (u % (Nmax + 1)).tolist(), cnt.tolist()):
            hist[c][k] = m
        A = np.zeros((len(Fs), K))  # sum of 1/N over class hosts containing F
        B = np.zeros((len(Fs), K))  # count of class hosts containing F
        for j, s in enumerate(sup):
            A[j] = np.bincount(cls[s], weights=1.0 / N[s], minlength=K)
            B[j] = np.bincount(cls[s], minlength=K)
        acc = dict(rv=0.0, tv=0.0, bS=0.0, plmu=0.0, J=0.0)
        for c in range(K):
            h = hist[c]
            cc = sum(h.values())
            c1 = sum(m for k, m in h.items() if k > 0)
            if c1 == 0:
                continue
            S1 = sum(k * m for k, m in h.items())
            S2 = sum(k * k * m for k, m in h.items())
            rv = Fr(cc * S2 - S1 * S1, S1 * S1)
            # exact dTV(nu_c, pl_c) = (1/2) E[|1/P - Y|; N>=1] = sum |S1 - k c1| m / (2 c1 S1)
            tv = Fr(sum(abs(S1 - k * c1) * m for k, m in h.items() if k > 0), 2 * c1 * S1)
            bS = Fr(cc - c1, 2 * cc) + Fr(sum(abs(k * cc - S1) * m for k, m in h.items()), 2 * cc * S1)
            assert tv <= bS, (name, c)
            # (1/2)(rv + sqrt rv) >= bS, checked with an upper rational bound for sqrt
            assert bS <= (rv + Fr(isqrt(int(rv * 10**12)) + 1, 10**6)) / 2, (name, c)
            # planted-law identities: E_pl[EN/N] = P, E_pl[(EN/N)^2] = E_Q[EN/N; N>=1] (= J)
            EN, P = Fr(S1, cc), Fr(c1, cc)
            Epl1 = sum(Fr(k, S1) * m * (EN / k) for k, m in h.items() if k > 0)
            Epl2 = sum(Fr(k, S1) * m * (EN / k) ** 2 for k, m in h.items() if k > 0)
            J = sum(Fr(m, cc) * EN / k for k, m in h.items() if k > 0)
            assert Epl1 == P and Epl2 == J and J >= P * P
            # float cross-check of the exact TV against the explicit F-level measures
            nu_c = A[:, c] / c1
            pl_c = B[:, c] / S1
            assert abs(nu_c.sum() - 1) < 1e-9 and abs(pl_c.sum() - 1) < 1e-9
            assert 0.5 * np.abs(nu_c - pl_c).sum() <= float(tv) + 1e-12  # F-marginal TV <= joint TV
            plmu = 0.5 * np.abs(pl_c - 1.0 / len(Fs)).sum()
            w = c1 / c1_all
            acc["rv"] += w * float(rv)
            acc["tv"] += w * float(tv)
            acc["bS"] += w * float(bS)
            acc["plmu"] += w * plmu
            acc["J"] += w * float(J - P * P)
        chain = acc["tv"] + acc["plmu"]
        assert tv_nu_mu <= chain + 1e-12, name
        print(f"   {name:16s} {K:6d} {acc['rv']:10.3e} {acc['tv']:15.3e} {acc['bS']:11.3e} "
              f"{acc['plmu']:15.3e} {chain:10.3e} {acc['J']:11.3e}")


def lemma_T(n, d, m):
    D = d + m
    E = edges_of(n)
    nE = len(E)
    Dd, Fd, Md = regular(n, D, E), regular(n, d, E), regular(n, m, E)
    Nm = count_sub(Md, nE)
    Zd = {F: sum(1 for G in Fd if G & F == G) for F in Dd}
    hosts = worst = 0
    sum_tv = sum_b = Fr(0)
    maxJ = Fr(1)
    skipped = 0
    for X in range(1 << nE):
        Fs = [F for F in Dd if F & X == F]
        if not Fs:
            continue
        Gs = [G for G in Fd if G & X == G and Nm[X ^ G] > 0]
        if not Gs:
            skipped += 1  # N_d^+ = 0: L^can undefined; absorbed in Prop R (U = 0)
            continue
        W = {F: sum((Fr(1, int(Nm[X ^ G])) for G in Fd if G & F == G), Fr(0)) for F in Fs}
        assert sum(W.values()) == len(Gs)  # r117 3(a)
        tv = sum(abs(W[F] / len(Gs) - Fr(1, len(Fs))) for F in Fs) / 2
        Zbar = Fr(sum(Zd[F] for F in Fs), len(Fs))
        t1 = sum(abs(Zd[F] / Zbar - 1) for F in Fs) / len(Fs)
        ns = [int(Nm[X ^ G]) for G in Gs]
        nbar = Fr(sum(ns), len(ns))
        t2 = sum(abs(k / nbar - 1) for k in ns) / len(ns)
        b = (t1 + t2) / 2
        assert tv <= b, X
        J = nbar * sum(Fr(1, k) for k in ns) / len(ns)
        maxJ = max(maxJ, J)
        hosts += 1
        sum_tv += tv
        sum_b += b
        worst = max(worst, float(tv / b) if b else 0.0)
    print(f"\n== Lemma T, n={n}, (d,m)=({d},{m}), D={D}: {hosts} hosts with N_D>=1, N_d^+>=1 "
          f"({skipped} with N_D>=1, N_d^+=0)")
    print(f"   host-avg (p=1/2) per-host TV {float(sum_tv / hosts):.4e} <= bound {float(sum_b / hosts):.4e}; "
          f"max TV/bound {worst:.3f}; max r138 J(X) {float(maxJ):.3f} (not used)")


if __name__ == "__main__":
    assert len(regular(6, 1, edges_of(6))) == 15 and len(regular(6, 2, edges_of(6))) == 70
    assert len(regular(7, 2, edges_of(7))) == 465 and len(regular(6, 3, edges_of(6))) == 70
    lemma_S(6, 2)
    lemma_S(6, 3)
    lemma_S(7, 2)
    lemma_T(6, 1, 1)
    lemma_T(6, 1, 2)
    print("\nPASS")

"""r167b: the cycle-variance condition (CV) of r163 via switchings.

Run: python -I v2/scripts/r167b_CV_switch.py [quick]

Part A (exact): switch formula.  G d-regular, switch ab,cd -> ad,cb, x=e_a-e_c, y=e_d-e_b,
  A_l = non-backtracking walk matrices of G, eta_xy = sum_l u^l x'A_l y + 2u, eta_xx = sum_l u^l x'A_l x - 2, same for y,
  Xi = [2u(1+u^2) eta_xy + 2u^2 (eta_xx+eta_yy) - u^2 (eta_xy^2 - eta_xx eta_yy)] / (1-u^2)^2.
  Claim: N_k(G') - N_k(G) = k [u^k] (-log(1 - Xi)),  N_k = tr B^k.  Checked against tr B^k computed from B directly.
Part B (exact): averaging the linear part of Xi over ALL (nd)^2 ordered pairs of directed edges gives
  [u^k] = -(4/(nd)) (N_k - q^k + (-1)^k)  for every k >= 1.
Part C (Monte Carlo): Var N_k against the switch prediction  E[Delta_k^2] / (2 lam_eff),  lam_eff = slope * 4k/(nd),
  and the local second moments (edge / diagonal entries against uniform pairs) that a proof still needs.
"""
import sys, math
from fractions import Fraction as Fr
import numpy as np
import networkx as nx

QUICK = len(sys.argv) > 1 and sys.argv[1] == "quick"


def nb_walk_mats(A, d, L):
    """A_0..A_L: A_l[u,v] = number of non-backtracking walks of length l from u to v."""
    n = A.shape[0]
    I = np.eye(n, dtype=A.dtype)
    M = [I, A.copy(), A @ A - d * I]
    for l in range(2, L):
        M.append(A @ M[l] - (d - 1) * M[l - 1])
    return M[:L + 1]


def nb_traces_direct(A, K):
    """tr B^k, k=1..K, from the non-backtracking matrix itself (independent of Ihara-Bass)."""
    n = A.shape[0]
    arcs = [(u, v) for u in range(n) for v in range(n) if A[u, v]]
    idx = {e: i for i, e in enumerate(arcs)}
    B = np.zeros((len(arcs), len(arcs)), dtype=object)
    for (u, v) in arcs:
        for w in range(n):
            if A[v, w] and w != u:
                B[idx[(u, v)], idx[(v, w)]] = 1
    out, P = [], B.copy()
    for k in range(1, K + 1):
        out.append(int(P.trace()))
        P = P @ B
    return out


def smul(a, b, K):
    c = [Fr(0)] * (K + 1)
    for i, ai in enumerate(a):
        if ai:
            for j in range(K + 1 - i):
                c[i + j] += ai * b[j]
    return c


def etas(Ms, a, b, c, d_, K):
    """coefficient lists of eta_xy, eta_xx, eta_yy (x=e_a-e_c, y=e_d-e_b)."""
    exy = [Fr(int(M[a, d_] - M[a, b] - M[c, d_] + M[c, b])) for M in Ms]
    exx = [Fr(int(M[a, a] + M[c, c] - 2 * M[a, c])) for M in Ms]
    eyy = [Fr(int(M[d_, d_] + M[b, b] - 2 * M[d_, b])) for M in Ms]
    exy[1] += 2
    exx[0] -= 2
    eyy[0] -= 2
    return exy, exx, eyy


def xi_series(exy, exx, eyy, K, linear_only=False):
    sh = lambda s, j: ([Fr(0)] * j + s)[:K + 1]
    num = [2 * (p + r) + 2 * (s + t) for p, r, s, t in zip(sh(exy, 1), sh(exy, 3), sh(exx, 2), sh(eyy, 2))]
    if not linear_only:
        quad = [p - r for p, r in zip(smul(exy, exy, K), smul(exx, eyy, K))]
        num = [p - r for p, r in zip(num, sh(quad, 2))]
    inv = [Fr(j // 2 + 1) if j % 2 == 0 else Fr(0) for j in range(K + 1)]  # 1/(1-u^2)^2
    return smul(num, inv, K)


def neg_log_one_minus(xi, K):
    assert xi[0] == 0
    out, p = [Fr(0)] * (K + 1), [Fr(1)] + [Fr(0)] * K
    for r in range(1, K + 1):
        p = smul(p, xi, K)
        out = [o + pi / r for o, pi in zip(out, p)]
    return out


def part_a():
    K = 9 if QUICK else 11
    rng = np.random.default_rng(1)
    checked = 0
    for (d, n) in [(3, 10), (4, 10), (5, 12)]:
        G = nx.random_regular_graph(d, n, seed=d * 100 + n)
        A = np.array(nx.to_numpy_array(G, dtype=int), dtype=object)
        Ms = nb_walk_mats(A, d, K)
        N = nb_traces_direct(A, K)
        arcs = [(u, v) for u in range(n) for v in range(n) if A[u, v]]
        done = 0
        while done < (3 if QUICK else 8):
            (a, b), (c, d_) = arcs[rng.integers(len(arcs))], arcs[rng.integers(len(arcs))]
            if len({a, b, c, d_}) < 4 or A[a, d_] or A[c, b]:
                continue
            A2 = A.copy()
            A2[a, b] = A2[b, a] = A2[c, d_] = A2[d_, c] = 0
            A2[a, d_] = A2[d_, a] = A2[c, b] = A2[b, c] = 1
            N2 = nb_traces_direct(A2, K)
            dF = neg_log_one_minus(xi_series(*etas(Ms, a, b, c, d_, K), K), K)
            for k in range(1, K + 1):
                assert k * dF[k] == N2[k - 1] - N[k - 1], (d, n, k)
            done += 1
            checked += 1
    print(f"Part A: switch formula exact for k=1..{K} on {checked} switches (d=3,4,5).  OK")


def part_b():
    K = 8 if QUICK else 10
    for (d, n) in [(3, 8), (4, 9)] + ([] if QUICK else [(5, 10)]):
        q = d - 1
        G = nx.random_regular_graph(d, n, seed=7 * d + n)
        A = np.array(nx.to_numpy_array(G, dtype=int), dtype=object)
        Ms = nb_walk_mats(A, d, K)
        N = nb_traces_direct(A, K)
        arcs = [(u, v) for u in range(n) for v in range(n) if A[u, v]]
        tot = [Fr(0)] * (K + 1)
        for (a, b) in arcs:
            for (c, d_) in arcs:  # every ordered pair, degenerate ones included
                xl = xi_series(*etas(Ms, a, b, c, d_, K), K, linear_only=True)
                tot = [t + x for t, x in zip(tot, xl)]
        m = Fr(len(arcs)) ** 2
        assert tot[0] == 0
        for k in range(1, K + 1):
            assert tot[k] / m == -Fr(4, n * d) * (N[k - 1] - q ** k + (-1) ** k), (d, n, k)
    print(f"Part B: average of the linear part = -(4/(nd))(N_k - q^k + (-1)^k), k=1..{K}, exact.  OK")


def part_b3():
    """k=3, exact: Delta_3 = 6 f on valid pairs and the closed form of sum_valid f (Theorem 3 of the note)."""
    for (d, n) in [(3, 8), (4, 9), (5, 10), (6, 12)]:
        q = d - 1
        G = nx.random_regular_graph(d, n, seed=11 * d + n)
        A = np.array(nx.to_numpy_array(G, dtype=int), dtype=object)
        A2 = A @ A
        N = nb_traces_direct(A, 5)
        N3, N4, N5 = N[2], N[3], N[4]
        assert N3 == (A2 @ A).trace() and N4 == (A2 @ A2).trace() - n * d * (2 * d - 1)
        Ndia = sum(A2[a, b] * (A2[a, b] - 1) for a in range(n) for b in range(n) if A[a, b])
        arcs = [(u, v) for u in range(n) for v in range(n) if A[u, v]]
        tot = 0
        for (a, b) in arcs:
            for (c, e) in arcs:
                if len({a, b, c, e}) == 4 and not A[a, e] and not A[c, b]:
                    f = A2[a, e] + A2[c, b] - A2[a, b] - A2[c, e] - 2 * A[a, c] - 2 * A[b, e]
                    tot += f
                    if (a + 3 * b + 5 * c + 7 * e) % 17 == 0:  # pointwise on a subsample: Delta_3 = 6 f
                        Ap = A.copy()
                        Ap[a, b] = Ap[b, a] = Ap[c, e] = Ap[e, c] = 0
                        Ap[a, e] = Ap[e, a] = Ap[c, b] = Ap[b, c] = 1
                        assert (Ap @ Ap @ Ap).trace() - N3 == 6 * f
        const = 2 * n * d ** 4 - 6 * n * d ** 3 + 6 * n * d ** 2 - 2 * n * d
        assert tot == const - 2 * (n * d - q * (q + 4)) * N3 - 2 * N5 - 2 * N4 - 6 * Ndia, (d, n)
    print("Part B3: sum over valid pairs of f = const - 2(nd - q(q+4)) N_3 - 2 N_5 - 2 N_4 - 6 N_dia, exact.  OK")


def sample_graph(d, n, rng):
    G = nx.random_regular_graph(d, n, seed=int(rng.integers(2 ** 31)))
    nx.double_edge_swap(G, nswap=2 * G.number_of_edges(), max_tries=10 ** 7, seed=int(rng.integers(2 ** 31)))
    return G


def pmul(a, b, K):
    """truncated product of series stored as arrays (K+1, M)."""
    c = np.zeros_like(a)
    for i in range(K + 1):
        c[i:] += a[i] * b[:K + 1 - i]
    return c


def part_c():
    K = 8
    rows = [(60, 6)] if QUICK else [(200, 8), (200, 16), (200, 32), (400, 16), (400, 40)]
    H, M = (40, 4000) if QUICK else (200, 20000)
    rng = np.random.default_rng(167)
    ks = list(range(3, K + 1))
    print(f"Part C: {H} hosts per row, {M} random ordered pairs of directed edges per host.")
    print("  Vmc = Var N_k/(2k q^k) over hosts (rel SE %.2f); slope = regression of E[Delta_k|G] on N_k, in units of -4k/(nd);" % math.sqrt(2 / H))
    print("  Vsw = E[Delta_k^2] nd/(8k) / (2k q^k); pred = Vsw/slope; edge, diag = local second moments at l=k-1 relative to uniform pairs.")
    for (n, d) in rows:
        q = d - 1
        Nk, Dm, D2, valid = [], [], [], []
        loc = np.zeros((2, K))
        for _ in range(H):
            G = sample_graph(d, n, rng)
            A = nx.to_numpy_array(G)
            Ms = nb_walk_mats(A, d, K)
            P = [2 * np.eye(n), A.copy()]
            for k in range(1, K):
                P.append(A @ P[k] - q * P[k - 1])
            Nk.append([P[k].trace() + (n * d / 2 - n) * (1 + (-1) ** k) for k in ks])
            for l in range(2, K):  # centred entries: uniform pairs, edges, diagonal
                C = Ms[l] - d * q ** (l - 1) / n
                pair = (C ** 2).sum() / n ** 2
                loc[0, l] += (A * C ** 2).sum() / (n * d) / pair / H
                loc[1, l] += (np.diag(C) ** 2).mean() / (2 * pair) / H
            src, dst = np.nonzero(A)
            i, j = rng.integers(len(src), size=M), rng.integers(len(src), size=M)
            a, b, c, e = src[i], dst[i], src[j], dst[j]
            ok = (a != c) & (a != e) & (b != c) & (b != e) & (A[a, e] == 0) & (A[c, b] == 0)
            exy = np.array([m[a, e] - m[a, b] - m[c, e] + m[c, b] for m in Ms])
            exx = np.array([m[a, a] + m[c, c] - 2 * m[a, c] for m in Ms])
            eyy = np.array([m[e, e] + m[b, b] - 2 * m[e, b] for m in Ms])
            exy[1] += 2
            exx[0] -= 2
            eyy[0] -= 2
            z = np.zeros((1, M))
            sh = lambda s, t: np.concatenate([np.repeat(z, t, 0), s])[:K + 1]
            num = 2 * (sh(exy, 1) + sh(exy, 3)) + 2 * sh(exx + eyy, 2) - sh(pmul(exy, exy, K) - pmul(exx, eyy, K), 2)
            inv = np.array([[j // 2 + 1.0 if j % 2 == 0 else 0.0] for j in range(K + 1)]) * np.ones((1, M))
            xi = pmul(num, inv, K) * ok  # no move on invalid pairs
            dF, p = np.zeros_like(xi), np.ones_like(xi) * (np.arange(K + 1)[:, None] == 0)
            for r in range(1, K // 3 + 1):  # xi = O(u^3) on valid pairs
                p = pmul(p, xi, K)
                dF += p / r
            Dk = np.array([k * dF[k] for k in ks])
            Dm.append(Dk.mean(1))
            D2.append((Dk ** 2).mean(1))
            valid.append(ok.mean())
        Nk, Dm, D2 = np.array(Nk), np.array(Dm), np.array(D2)
        print(f"  n={n} d={d}  d^5/n={d ** 5 / n:.3g}  valid fraction {np.mean(valid):.3f}  (1-d/n)^2={(1 - d / n) ** 2:.3f}")
        print("    k   Vmc    slope   Vsw    pred   pred/Vmc   edge   diag")
        for t, k in enumerate(ks):
            lam = 4 * k / (n * d)
            vmc = Nk[:, t].var(ddof=1) / (2 * k * q ** k)
            slope = -np.cov(Dm[:, t], Nk[:, t])[0, 1] / Nk[:, t].var(ddof=1) / lam
            vsw = D2[:, t].mean() / (2 * lam) / (2 * k * q ** k)
            pred = vsw / slope
            print(f"    {k}  {vmc:.3f}  {slope:.3f}  {vsw:.3f}  {pred:.3f}  {pred / vmc:.2f}      {loc[0, k - 1]:.2f}   {loc[1, k - 1]:.2f}")
            if not QUICK:
                assert 0.5 < slope < 1.3 and 0.6 < pred / vmc < 1.6, (n, d, k)
                assert vmc < 1.35 and vsw < 1.2, (n, d, k)  # (CV) with A <= 1, up to MC noise
    print("Part C done.")


if __name__ == "__main__":
    part_a()
    part_b()
    part_b3()
    part_c()
    print("ALL OK")

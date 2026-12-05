# r200 illustration (NOT part of the proof of lem:matching-cumulant, which is analytic).
# Checks numerically the two ingredients of the proof on explicit data:
#  (A) entry bounds |Sigma_xx| <= C/n, |Sigma_xy| <= C/n^2 and the path bound
#      sum_p |Sigma_ap||Sigma_pb| <= C n^{-1-[a,b disjoint]}  (Claims A, B of the note);
#  (C) mixed second differences of the weight-0 cumulant part in two edge weights decay like
#      n^-3 (edges sharing a vertex) and n^-4 (disjoint edges), the crux of the r200 proof.
# Run: OPENBLAS_NUM_THREADS=1 python -I v2/scripts/r200_matching_cumulant.py
import numpy as np, itertools

def inv(M):  # shortcut: numpy.linalg hangs on this ARM64 box for n>=30; plain Gauss-Jordan (SPD input)
    M = M.astype(float).copy(); k = len(M); I = np.eye(k)
    for i in range(k):
        p = M[i, i]; M[i] /= p; I[i] /= p
        f = M[:, i].copy(); f[i] = 0
        M -= f[:, None] * M[i]; I -= f[:, None] * I[i]
    return I

def edges(n):
    return np.array(list(itertools.combinations(range(n), 2)))

def sigma(n, a, lam, E):
    Lam = lam * (1 - lam); W = np.zeros((n, n)); J, K = E[:, 0], E[:, 1]; w = a * Lam
    np.add.at(W, (J, J), w); np.add.at(W, (K, K), w); np.add.at(W, (J, K), w); np.add.at(W, (K, J), w)
    return inv(W)

def kfun(n, a, lam, E):
    """kappa_1 of the quartic term + 1/2 kappa_2 of the cubic term (all weight-0 Wick diagrams),
    edge weights a_e in both W and R, constant lambda."""
    S = sigma(n, a, lam, E); J, K = E[:, 0], E[:, 1]
    c3 = -1j / 6 * (1 - 2 * lam) * lam * (1 - lam); c4 = (1 - 6 * lam * (1 - lam)) * lam * (1 - lam) / 24
    R = S[np.ix_(J, J)] + S[np.ix_(J, K)] + S[np.ix_(K, J)] + S[np.ix_(K, K)]
    s = np.diag(R); u = a * s
    k1 = 3 * c4 * (a * s * s).sum()
    k2 = c3 * c3 * (9 * u @ R @ u + 6 * (a[:, None] * a[None, :] * R ** 3).sum())
    return (k1 + 0.5 * k2).real, S, R

if __name__ == "__main__":
    t = np.array([[4., 1, 0], [1, 3, 1], [0, 1, 2]]); assert np.allclose(inv(t) @ t, np.eye(3))
    lam = 0.4
    print(" n  n*maxdiag n^2*maxoff  n*path_adj n^2*path_dis  n^3*d2K_adj  n^4*d2K_dis")
    rows = []
    for n in (12, 16, 20, 24, 28, 32):
        E = edges(n); idx = {tuple(e): i for i, e in enumerate(E)}
        rng = np.random.default_rng(n); perm = rng.permutation(n)
        F = [tuple(sorted((perm[2 * i], perm[2 * i + 1]))) for i in range(n // 2)]
        a = np.ones(len(E)); a[[idx[f] for f in F]] = 0.0   # host K_n - F (one matching removed)
        base, S, R = kfun(n, a, lam, E)
        off = np.abs(S - np.diag(np.diag(S))).max(); dg = np.abs(np.diag(S)).max()
        # path sums for an adjacent and a disjoint pair of edges of K_n
        e_adj, f_adj, f_dis = idx[(0, 1)], idx[(0, 2)], idx[(2, 3)]
        Ra = np.abs(R)
        p_adj = (Ra[e_adj] * Ra[f_adj]).sum(); p_dis = (Ra[e_adj] * Ra[f_dis]).sum()
        # mixed second difference in the weights of two edges outside F (remove both / each / none)
        e0 = next(i for i, x in enumerate(E) if a[i] == 1)
        x, y = E[e0]
        fa = next(i for i, z in enumerate(E) if a[i] == 1 and i != e0 and len({x, y} & set(z)) == 1)
        fd = next(i for i, z in enumerate(E) if a[i] == 1 and not ({x, y} & set(z)))
        def k_at(drop):
            b = a.copy(); b[list(drop)] = 0.0; return kfun(n, b, lam, E)[0]
        d_adj = k_at([e0, fa]) - k_at([e0]) - k_at([fa]) + base
        d_dis = k_at([e0, fd]) - k_at([e0]) - k_at([fd]) + base
        r = (n, n * dg, n * n * off, n * p_adj, n * n * p_dis, n ** 3 * d_adj, n ** 4 * d_dis)
        rows.append(r)
        print("%2d %9.4f %9.4f %11.4f %11.4f %12.5f %12.5f" % r)
    for r in rows:  # bounded constants, as Claims A, B, C assert (illustration only)
        assert r[1] < 10 and r[2] < 10 and r[3] < 60 and r[4] < 600
        assert abs(r[5]) < 5 and abs(r[6]) < 5
    # the decay exponents are sharp-ish: the scaled values do not drift to 0 or blow up
    assert abs(rows[-1][5]) > 1e-3 and abs(rows[-1][6]) > 1e-4
    print("ok")

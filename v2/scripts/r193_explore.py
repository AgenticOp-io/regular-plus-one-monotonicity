# r193 exploration (illustration only, not a proof): IM25 Thm 1.2 pieces at the four hosts
# empty, F1, F2, U=F1 u F2 (T shared edges), second differences scaled by n and n^2.
import numpy as np, sys

# shortcut: numpy.linalg (OpenBLAS) crashes on this Windows ARM64 box for n>=30; plain Gauss-Jordan instead.
def inv_logdet(M):
    M = M.astype(float).copy(); k = len(M); I = np.eye(k); ld = 0.0
    for i in range(k):  # SPD input, no pivoting needed
        p = M[i, i]; ld += np.log(p)
        M[i] /= p; I[i] /= p
        f = M[:, i].copy(); f[i] = 0
        M -= f[:, None] * M[i]; I -= f[:, None] * I[i]
    return I, ld

def host_data(n, D, X):
    x = np.zeros(n, int)
    A = np.ones((n, n)) - np.eye(n)
    for (a, b) in X:
        x[a] += 1; x[b] += 1; A[a, b] = A[b, a] = 0
    g = n - 1 - x; d = D - x
    lam = d.sum() / g.sum(); Lam = lam * (1 - lam)
    Q = np.diag(A.sum(1)) + A
    v = d - lam * g
    gam = (inv_logdet(Q)[0] * v).sum(1) / Lam
    beta = 0.5 * np.log(lam / (1 - lam)) + gam
    S = beta[:, None] + beta[None, :]
    L = 1 / (1 + np.exp(-S)) * A
    iu = np.triu_indices(n, 1)
    mask = A[iu] > 0
    J, K = iu[0][mask], iu[1][mask]
    le = L[J, K]; we = le * (1 - le)
    logM = np.log1p(np.exp(S[J, K])).sum() - beta @ d
    W = np.zeros((n, n))
    np.add.at(W, (J, J), we); np.add.at(W, (K, K), we)
    np.add.at(W, (J, K), we); np.add.at(W, (K, J), we)
    P, ld = inv_logdet(W)
    delta = d - L.sum(1)
    k3 = le * (1 - le) * (1 - 2 * le)
    k4 = le * (1 - le) * (1 - 6 * le * (1 - le))
    s = P[J, J] + P[K, K] + 2 * P[J, K]
    kap1 = (k4 / 24 * 3 * s ** 2).sum()
    R = P[np.ix_(J, J)] + P[np.ix_(J, K)] + P[np.ix_(K, J)] + P[np.ix_(K, K)]
    u = k3 * s
    half_kap2 = -(1 / 72) * (9 * (R * np.outer(u, u)).sum() + 6 * (R ** 3 * np.outer(k3, k3)).sum())
    Pd = (P * delta).sum(1)
    dterm = -0.5 * delta @ Pd + ((k3 / 6) * 3 * s * (Pd[J] + Pd[K])).sum()
    return dict(logM=logM, ld=ld, cum=kap1 + half_kap2, dterm=dterm)

def matchings(n, T, rng):
    perm = rng.permutation(n)
    F1 = [(min(perm[2*i], perm[2*i+1]), max(perm[2*i], perm[2*i+1])) for i in range(n // 2)]
    # F2: keep first T edges of F1, re-pair the rest into one long alternating cycle
    rest = [v for e in F1[T:] for v in e]
    m = len(rest)
    F2 = F1[:T] + [tuple(sorted((rest[2*i+1], rest[(2*i+2) % m]))) for i in range(m // 2)]
    assert len(set(F1) & set(F2)) == T
    return F1, F2

if __name__ == "__main__":
    Mt = np.array([[4., 1, 0], [1, 3, 1], [0, 1, 2]]); It, lt = inv_logdet(Mt)
    assert np.allclose(It @ Mt, np.eye(3)) and abs(lt - np.log(18)) < 1e-12
    rng = np.random.default_rng(1)
    for a in (0.5, 0.3):
        for n in (20, 30, 40, 60):
            D = int(round(a * n)); D += (D * n) % 2
            for T in (0, 2, 5):
                F1, F2 = matchings(n, T, rng)
                U = sorted(set(F1) | set(F2))
                h = {k: host_data(n, D, X) for k, X in (("0", []), ("1", F1), ("2", F2), ("U", U))}
                dd = {q: h["U"][q] - h["1"][q] - h["2"][q] + h["0"][q] for q in h["0"]}
                lam0 = D / (n - 1); q = (1 - lam0) / lam0
                A0 = -T * np.log(lam0) - q / 2   # order-1 prediction (r193 note, Prop. B)
                main = dd['logM'] - dd['ld'] / 2
                assert abs(n * (main - A0) + q / 2) < 25 / n  # order-1/n coefficient -q/2, error O(1/n)
                print(f"a={a} n={n} D={D} T={T} n*(main-A0)={n*(main-A0):+.4f} (pred -q/2={-q/2:+.4f}) "
                      f"n^2*dcum={n*n*dd['cum']:+.4f} n^2*dterm={n*n*dd['dterm']:+.4f}")
            sys.stdout.flush()

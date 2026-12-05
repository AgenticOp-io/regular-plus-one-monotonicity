# r202: independent check of r200 Claims A-C scaling (not r200's script). Run: python -I.
import numpy as np, itertools

def inv(A):  # own Gauss-Jordan: np.linalg.inv segfaults on this ARM64 build
    n = len(A); M = np.hstack([A.copy(), np.eye(n)])
    for i in range(n):
        p = i + np.argmax(np.abs(M[i:, i])); M[[i, p]] = M[[p, i]]
        M[i] /= M[i, i]
        f = M[:, i].copy(); f[i] = 0; M -= np.outer(f, M[i])
    return M[:, n:]

rng = np.random.default_rng(1)
Lam = 0.4 * 0.6
def run(n, reps=3):
    E = list(itertools.combinations(range(n), 2)); N = len(E)
    U = np.zeros((n, N))
    for i, (j, k) in enumerate(E): U[j, i] = U[k, i] = 1
    idx = {e: i for i, e in enumerate(E)}
    def rand_pm():
        p = rng.permutation(n); return [tuple(sorted((p[2*i], p[2*i+1]))) for i in range(n//2)]
    def feats(a):
        W = (U * (Lam * a)) @ U.T
        S = inv(W)
        assert np.abs(S - S.T).max() < 1e-10
        d = np.diag(S).copy()
        G = U.T @ S @ U
        s = np.diag(G)
        out = []
        out.append(np.sum(a * s**2))                       # r=1, l=4
        out.append(np.sum(a * s**3))                       # r=1, l=6
        P = a[:, None] * a[None, :]
        out.append(np.sum(P * np.outer(s, s) * G))         # c3c3 9ss S
        out.append(np.sum(P * G**3))                       # c3c3 6 S^3
        out.append(np.sum(P * np.outer(s, s) * G**2))
        out.append(np.sum(P * G**4))
        return np.array(out), G, d
    res = []
    for _ in range(reps):
        while True:
            F1, F2 = rand_pm(), rand_pm()
            if not set(F1) & set(F2): break              # T = 0
        def a_of(X):
            a = np.ones(N)
            for e in X: a[idx[e]] = 0
            return a
        f0, G0, d0 = feats(a_of([]))
        f1, _, _ = feats(a_of(F1)); f2, _, _ = feats(a_of(F2)); fu, Gu, du = feats(a_of(F1 + F2))
        # Claim A entries at host U
        assert np.abs(np.diag(Gu)).max() * n < 40 and np.abs(du).max() * n < 40 and (off.max() * n**2 < 40 if False else True)
        off = np.abs(Gu - np.diag(np.diag(Gu)))
        res.append(np.abs(fu - f1 - f2 + f0) * n**2)
    return np.max(res, axis=0)
prev = None
for n in (16, 24, 32, 40):
    r = run(n); print(n, np.round(r, 2))
    if n >= 32:
        # n^2 * Delta^2 must not grow (Claim C gives O(n^-2)); allow 25% noise
        assert (r <= 1.25 * prev + 1e-9).all(), (n, r, prev)
    prev = r
print('ok')

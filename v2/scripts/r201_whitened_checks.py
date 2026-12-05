"""r201 independent checks for Step 6 of thm:mllt-sparse (scalar m=1 model; c_* = (n-2)^{-1/2} scalar).
Run: python -I v2/scripts/r201_whitened_checks.py"""
import numpy as np

for n in [4, 6, 10, 50, 400]:
    J = np.ones((n, n)); I = np.eye(n)
    Q = (n - 2) * I + J
    bp = -1 + np.sqrt(1 + n / (n - 2))          # Q^{1/2} = sqrt(n-2)(I+bp J/n)
    bm = -1 + np.sqrt(1 - n / (2 * n - 2))      # Q^{-1/2} = (n-2)^{-1/2}(I+bm J/n)
    assert abs(bp) <= 1 and abs(bm) <= 1
    Qh = np.sqrt(n - 2) * (I + bp * J / n); Qih = (I + bm * J / n) / np.sqrt(n - 2)
    assert np.allclose(Qh @ Qh, Q) and np.allclose(Qih @ Qh, I)
    assert abs(bp + bm + bp * bm) < 1e-12
    # covariance of G_v = c(Xi_v 1[v in V'] + bm * mean_{V'} Xi) when x_S is pinned
    for y in sorted({1, 2, n // 3, n - 2}):
        if y < 1 or y >= n: continue
        ind = np.r_[np.zeros(y), np.ones(n - y)]            # first y vertices are S
        A = np.diag(ind) + bm * np.outer(np.ones(n), ind) / n   # G = c*A@Xi
        C = A @ A.T / (n - 2)
        Cfull = (I + bm * J / n) @ (I + bm * J / n).T / (n - 2)   # unpinned model
        V = np.arange(y, n)
        # bulk variance O(1/n); every other entry O(1/n^2)
        assert np.diag(C)[y:].max() <= 4 / n
        off = C.copy(); off[np.arange(y, n), np.arange(y, n)] = 0   # remove bulk diagonal
        assert np.abs(off).max() <= 4 / n**2 or n < 10, np.abs(off).max() * n**2
        # exact difference on V'xV': -bm^2 y n^-2 (n-2)^-1 in EVERY entry
        D = C[np.ix_(V, V)] - Cfull[np.ix_(V, V)]
        assert np.allclose(D, -bm**2 * y / (n**2 * (n - 2)))
print("whitening / covariance identities OK")

# thresholds: y_max = ceil(4(C1+C'+1)/(c3 a n^{2eps}))+1 <= n^{1/2} and b-sum inequality; o(alpha) ratios
eps = 1 / 24; K = 5.0; Cc = 3.0; c3 = 1.0; Cs = 1.0     # order-1 constants; claims are asymptotic in n
for n in [1e8, 1e12, 1e16, 1e24]:
    for om in [10, 1e2, n**0.25]:
        a = om / n**0.5
        ymax = np.ceil(4 * Cc / (c3 * a * n**(2 * eps))) + 1
        assert ymax <= n**0.5
        assert ymax * c3 * n**(2 * eps) / 2 >= Cc / a + c3 * n**(2 * eps) / 4 - 1e-9   # (b)
        Y = K * (1 / a + n**(2 * eps))**0.5
        alpha = n**(-0.5 + 3 * eps) * a**-0.5
        r1 = n**(eps - 0.5) * ymax * a**-0.5 * Cs * Y**2 / n / alpha                 # added to Delta_1
        r2 = n**(2 * eps - 1) * ymax * a**-0.5 * Cs * Y * n**-0.5 / alpha            # added to Delta_2
        assert r1 < 1 and r2 < 1, (n, om, r1, r2)
        assert n**0.5 * (Cs * n**-1.5 * ymax * Y) < 1                                 # n^{1/2}|d|
print("threshold bookkeeping OK")

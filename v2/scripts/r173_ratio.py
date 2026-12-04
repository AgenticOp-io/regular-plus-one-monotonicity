"""r173: exact/numeric pairing-model ratio  Rat(n,d,M) = E_G[Z_M^2]/E_G[Z_M]^2,
Z_M(G)=sum_{Z subset G,|Z|=M} prod_v deg_Z(v)!   (G = random pairing, nd stubs).
First moment: F1 = (nd-2M-1)!!(2M-1)!! [y^{2M}] p(y)^n,  p(y)=sum_k d!/(d-k)! y^k      (exact ints; 1-dim reduction of r168 sec 2)
Second moment: F2 = sum_{E3} w(E) [y1^E1 y2^E2 y3^E3] P^n, E1=E2=2M-E3, via a 3-dim float array (log-scaled).
Self-check: small cases equal r168's exact gauss1/gauss2.  Run: python -I v2/scripts/r173_ratio.py
"""
import sys, os
from math import comb, factorial, lgamma, log, exp
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r168_gauss_identity import gauss1, gauss2


def dfact(a):  # (a-1)!!, a even >=0
    return factorial(a) // (2 ** (a // 2) * factorial(a // 2))


def ldf(a):  # log (a-1)!! for even a
    return lgamma(a + 1) - (a // 2) * log(2) - lgamma(a // 2 + 1)


def F1(n, d, M):
    p = [factorial(d) // factorial(d - k) for k in range(d + 1)]
    q = [1]
    for _ in range(n):
        r = [0] * (len(q) + d)
        for i, a in enumerate(q):
            for k, b in enumerate(p):
                r[i + k] += a * b
        q = r[: 2 * M + 1]
    return dfact(n * d - 2 * M) * dfact(2 * M) * q[2 * M]


def logF2(n, d, M):
    K = 2 * M + 1
    terms = []
    for k0 in range(d + 1):
        for k1 in range(d + 1 - k0):
            for k2 in range(d + 1 - k0 - k1):
                k3 = d - k0 - k1 - k2
                if k1 + k3 >= K or k2 + k3 >= K:
                    continue
                m = factorial(d) // (factorial(k0) * factorial(k1) * factorial(k2) * factorial(k3))
                terms.append((k1, k2, k3, float(m * factorial(k1 + k3) * factorial(k2 + k3))))
    A = np.zeros((K, K, K)); A[0, 0, 0] = 1.0
    ls = 0.0
    for _ in range(n):
        B = np.zeros_like(A)
        for k1, k2, k3, w in terms:
            B[k1:, k2:, k3:] += w * A[: K - k1, : K - k2, : K - k3]
        s = B.max(); A = B / s; ls += log(s)
    tot = []
    for E3 in range(0, 2 * M + 1, 2):
        E1 = E2 = 2 * M - E3
        E0 = n * d - E1 - E2 - E3
        if E0 < 0 or E0 % 2 or E1 + E3 > 2 * M:
            continue
        c = A[E1, E2, E3]
        if c > 0:
            tot.append(log(c) + ls + ldf(E0) + ldf(E1) + ldf(E2) + ldf(E3))
    mx = max(tot)
    return mx + log(sum(exp(t - mx) for t in tot))


def lograt(n, d, M):
    return logF2(n, d, M) + ldf(n * d) - 2 * (log(F1(n, d, M)) if F1(n, d, M) < 1e300 else logF1big(n, d, M))


def logF1big(n, d, M):
    return float(__import__('mpmath').log(F1(n, d, M)))


if __name__ == "__main__":
    # self-check against r168 exact (coefficient of lam^M)
    for n, d in ((4, 3), (6, 2), (4, 4)):
        g1, g2 = gauss1(n, d), gauss2(n, d)
        for M in range(1, n * d // 2 + 1):
            if (M,) in g1 and (M, M) in g2:
                assert F1(n, d, M) == g1[(M,)], (n, d, M)
                assert abs(logF2(n, d, M) - log(g2[(M, M)])) < 1e-9, (n, d, M)
    print("self-check PASS (F1, F2 equal r168 exact gauss1/gauss2)")
    eps = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    for d in (4, 6, 8):
        for n in (8, 12, 16, 24, 32):
            M = int(round(eps * n * d / 2))
            if (n * d) % 2 or M < 1:
                continue
            lr = lograt(n, d, M)
            print(f"eps={eps} d={d} n={n} M={M}  Rat={exp(lr):.6f}  log={lr:.6f}", flush=True)

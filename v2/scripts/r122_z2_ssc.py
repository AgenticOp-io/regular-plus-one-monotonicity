"""r122: E Z_d^2/(E Z_d)^2 by small-subgraph conditioning (Robinson-Wormald).

  python -I r122_z2_ssc.py          A (exact transfer matrix), B (exact config model), C (n=6 exact, n=8 MC)
Part C imports r117_config_split (needs networkx, numpy) and takes ~1-2 min.
"""
import math
import random
import sys
from fractions import Fraction as Fr
from math import comb, factorial

sys.path.insert(0, __file__.rsplit("r122", 1)[0])


def mu_transfer(d, D):
    """Second eigenvalue of Q Pi^-1, Q(a,b)=C(D-2,d-a-b)/C(D,d) (cycle edge states a,b at a vertex)."""
    p = Fr(d, D)
    pi = [1 - p, p]
    Q = [[Fr(comb(D - 2, d - a - b) if 0 <= d - a - b <= D - 2 else 0, comb(D, d)) for b in (0, 1)] for a in (0, 1)]
    M = [[Q[a][b] / pi[a] for b in (0, 1)] for a in (0, 1)]  # rows sum to 1 -> eigenvalue 1
    assert all(sum(r) == 1 for r in M)
    return M[0][0] + M[1][1] - 1  # trace - 1


def ssc_sum(D, kmin=3, K=400):
    x = 1.0 / (D - 1)
    return sum(x**k / (2 * k) for k in range(kmin, K))


def dfact(N):  # (N-1)!! = # perfect matchings of N points; 0 for odd N
    if N % 2:
        return 0
    r = 1
    for i in range(N - 1, 0, -2):
        r *= i
    return r


def config_ratio(n, d, D):
    """Exact E Z^2/(E Z)^2 in the configuration model (n vertices, D points each)."""
    EZ = Fr(comb(D, d) ** n * dfact(n * d) * dfact(n * D - n * d), dfact(n * D))
    c = {j: Fr(factorial(D), factorial(j) * factorial(d - j) ** 2 * factorial(D - 2 * d + j))
         for j in range(max(0, 2 * d - D), d + 1)}
    poly = {0: 1}
    for _ in range(n):
        new = {}
        for a, u in poly.items():
            for j, w in c.items():
                new[a + j] = new.get(a + j, 0) + u * w
        poly = new
    tot = 0
    for N11, w in poly.items():
        N10 = n * d - N11
        tot += w * dfact(N11) * dfact(N10) ** 2 * dfact(n * D - N11 - 2 * N10) / dfact(n * D)
    return tot / EZ**2


def part_c():
    import r117_config_split as R
    from itertools import combinations
    out = {}
    for n, (d, D), hosts in [(6, (1, 3), None), (8, (1, 3), 400)]:
        Gr = R.Graphs(n)
        full = (1 << len(Gr.E)) - 1
        Fs = Gr.factors(full, D)
        assert len(Fs) == R.OMEGA[n][D]
        Z = {f: len(Gr.factors(f, d)) for f in Fs}
        m1 = Fr(sum(Z.values()), len(Fs)); m2 = Fr(sum(z * z for z in Z.values()), len(Fs))
        out[(n, 'mu')] = float(m2 / m1**2)
        for p in ([Fr(1, 2), Fr(2, 3)] if hosts is None else [Fr(1, 2)]):
            if hosts is None:  # exact over all 2^15 hosts
                s0 = s1 = s2 = Fr(0)
                for X in range(1, 1 << len(Gr.E)):
                    k = bin(X).count("1")
                    w = p**k * (1 - p) ** (len(Gr.E) - k)
                    fs = Gr.factors(X, D)
                    if not fs:
                        continue
                    zs = [Z[f] for f in fs]
                    s0 += w; s1 += w * Fr(sum(zs), len(fs)); s2 += w * Fr(sum(z * z for z in zs), len(fs))
                out[(n, str(p))] = float((s2 / s0) / (s1 / s0) ** 2)
            else:
                rnd = random.Random(1); s0 = s1 = s2 = 0.0
                for _ in range(hosts):
                    X = sum(1 << i for i in range(len(Gr.E)) if rnd.random() < float(p))
                    fs = Gr.factors(X, D)
                    if fs:
                        zs = [Z.get(f) or len(Gr.factors(f, d)) for f in fs]
                        s0 += 1; s1 += sum(zs) / len(fs); s2 += sum(z * z for z in zs) / len(fs)
                out[(n, str(p))] = (s2 / s0) / (s1 / s0) ** 2
    return out


if __name__ == "__main__":
    print("A. delta_k = mu^k, mu = -1/(D-1);  cycle sum S(D)=sum_{k>=3} (D-1)^-k/(2k)")
    for D in range(3, 9):
        for d in range(1, D):
            assert mu_transfer(d, D) == Fr(-1, D - 1), (d, D)
    for D in (3, 4, 5, 10, 100, 1000):
        S = ssc_sum(D); x = 1 / (D - 1)
        assert abs(S - (-0.5 * math.log(1 - x) - x / 2 - x * x / 4)) < 1e-12
        assert D < 50 or abs(S - x**3 / 6) < 2e-2 * x**3
        print(f"  D={D:5d}  exp(S)={math.exp(S):.6f}   S*D^3={S*D**3:.4f}")
    print("B. exact configuration model vs SSC prediction (1-x)^(-1/2) (cycles k>=1)")
    for (d, D) in [(1, 3), (2, 4), (2, 5), (3, 6)]:
        x = 1 / (D - 1); pred = (1 - x) ** -0.5
        r = [float(config_ratio(n, d, D)) for n in (50, 100, 200)]
        print(f"  d={d} D={D}: n=50,100,200 -> {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}   predicted {pred:.4f}")
        assert abs(r[2] - pred) < 0.02 * pred and abs(r[2] - pred) < abs(r[0] - pred)
        # simple graphs remove loops/double edges: factor exp(-x/2 - x^2/4)
        print(f"      simple-graph prediction exp(S)={pred*math.exp(-x/2-x*x/4):.4f}")
    if "--skipC" not in sys.argv:
        print("C. small n, D=3, d=1 (finite-size; NOT asymptotic):")
        for k, v in part_c().items():
            print("  ", k, round(v, 4))
    print("PASS")

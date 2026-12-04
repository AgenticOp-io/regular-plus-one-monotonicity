"""r174: pairing -> simple graphs for the r168 Gaussian field; McKay factors.
(1) exact: loop-free pairing sum = Gaussian integral of a Hermite (normal-ordered) vertex polynomial; brute-force check.
(2) MC: P(residual pairing is simple and avoids W) vs exp(-lam-lam^2-mu), lam=sum r(r-1)/(2s), mu=sum_{ij in W} r_i r_j/s.
(3) scale of the McKay exponent's fluctuation over iid vertex degrees (the structure the Gaussian field gives).
Run: python -I v2/scripts/r174_simple.py   (about 1 min)
"""
import sys
from collections import defaultdict
from itertools import product
from math import comb, factorial
import numpy as np
import sympy as sp


def pairings(stubs):
    if not stubs:
        yield []
        return
    a, rest = stubs[0], stubs[1:]
    for i, b in enumerate(rest):
        for p in pairings(rest[:i] + rest[i + 1:]):
            yield [(a, b)] + p


def brute_loopless(n, d):
    owner = [v for v in range(n) for _ in range(d)]
    out = defaultdict(int)
    for P in pairings(list(range(n * d))):
        if any(owner[a] == owner[b] for a, b in P):
            continue
        one = defaultdict(int)
        for mask in product((0, 1), repeat=len(P)):
            deg = [0] * n
            for m, (a, b) in zip(mask, P):
                if m:
                    deg[owner[a]] += 1
                    deg[owner[b]] += 1
            w = 1
            for g in deg:
                w *= factorial(g)
            one[sum(mask)] += w
        for k, w in one.items():
            out[k] += w
    return dict(out)


x0, x1, a, t = sp.symbols("x0 x1 a t")


def gauss_loopless(n, d):
    # vertex polynomial: E_t :<xi,phi(t)>^d:  with  s = |phi|^2 = 1 + a^2 t^2, phi = (1, a t)
    psi = 0
    for j in range(d // 2 + 1):
        c = sp.Rational((-1) ** j * factorial(d), factorial(j) * factorial(d - 2 * j) * 2 ** j)
        psi += c * (1 + a**2 * t**2) ** j * (x0 + a * x1 * t) ** (d - 2 * j)
    P = sp.Poly(sp.expand(psi), t)
    psi = sum(c * factorial(m[0]) for m, c in P.terms())  # E t^k = k!
    tot = sp.Poly(sp.expand(psi**n), x0, x1)
    out = defaultdict(int)
    for (e0, e1), c in tot.terms():
        if e0 % 2 or e1 % 2:
            continue
        g = sp.factorial2(e0 - 1) * sp.factorial2(e1 - 1) if True else 1
        g = (1 if e0 == 0 else sp.factorial2(e0 - 1)) * (1 if e1 == 0 else sp.factorial2(e1 - 1))
        cp = sp.Poly(sp.expand(c * g), a)
        for (k,), cc in cp.terms():
            assert k % 2 == 0
            out[k // 2] += int(cc)
    return {k: v for k, v in out.items() if v}


def check_identity():
    for n, d in ((3, 2), (4, 2), (4, 3)):
        b, g = brute_loopless(n, d), gauss_loopless(n, d)
        b = {k: v for k, v in b.items() if v}
        assert b == g, (n, d, b, g)
        print(f"loop-free first moment n={n} d={d}: OK {[b[k] for k in sorted(b)]}")


def mc_simple(W, r, N, rng):
    """P(uniform pairing of stubs r_v is loop-free, has no repeated edge, and misses graph W)."""
    n = len(r)
    owner = np.repeat(np.arange(n), r)
    s = len(owner)
    Wm = np.zeros((n, n), bool)
    for u, v in W:
        Wm[u, v] = Wm[v, u] = True
    ok = 0
    B = 20000
    for _ in range(N // B):
        perm = np.argsort(rng.random((B, s)), axis=1)
        u, v = owner[perm[:, 0::2]], owner[perm[:, 1::2]]
        good = (u != v).all(1)
        lo, hi = np.minimum(u, v), np.maximum(u, v)
        key = np.sort(lo * n + hi, axis=1)
        good &= (key[:, 1:] != key[:, :-1]).all(1)
        good &= ~Wm[u, v].any(1)
        ok += good.sum()
    return ok / N


def mckay(W, r):
    s = r.sum()
    lam = (r * (r - 1)).sum() / (2 * s)
    mu = sum(r[u] * r[v] for u, v in W) / s
    return np.exp(-lam - lam**2 - mu), lam, mu


def check_mc():
    rng = np.random.default_rng(1)
    n, d = 120, 5
    rows = []
    for trial, kind in enumerate(("circulant k=2", "random sparse W")):
        if trial == 0:
            W = [(i, (i + j) % n) for i in range(n) for j in (1,)]  # 2-regular
        else:
            while True:
                Wm = np.triu(rng.random((n, n)) < 2.0 / n, 1)
                if (d * n - 2 * Wm.sum()) % 2 == 0 and (d - Wm.sum(0) - Wm.sum(1)).min() >= 1:
                    break
            W = [(i, j) for i, j in zip(*np.nonzero(Wm))]
        degW = np.zeros(n, int)
        for u, v in W:
            degW[u] += 1
            degW[v] += 1
        r = d - degW
        assert r.min() >= 1 and r.sum() % 2 == 0, "pick another seed"
        pm = mc_simple(W, r, 400000, rng)
        pf, lam, mu = mckay(W, r)
        se = np.sqrt(pm * (1 - pm) / 400000)
        print(f"{kind}: MC {pm:.5f} +- {se:.5f}   McKay {pf:.5f}  (lam={lam:.2f}, mu={mu:.2f}, ratio {pm / pf:.3f})")
        assert abs(pm / pf - 1) < 0.2, "McKay factor off"
        # same instance without W: shows the mu term matters
        p0, _, _ = mckay([], r)
        assert abs(np.log(pf / p0)) > 0.5
        rows.append(pm / pf)
    return rows


def check_scales():
    """lam, lam^2 fluctuation over iid Bin(d,eps) degrees g (given the Gaussian field the vertices ARE iid)."""
    rng = np.random.default_rng(2)
    eps, d = 0.5, 60
    for n in (4000, 16000, 64000):
        g = rng.binomial(d, eps, size=(300, n)).astype(float)
        M = g.sum(1)
        lam = (g * (g - 1)).sum(1) / (2 * M)
        gb = eps * d
        print(f"n={n}: sd(lam)={lam.std():.4f} pred sqrt(gb/n)~{np.sqrt(gb / n):.4f};"
              f" sd(lam^2)={(lam**2).std():.3f} pred gb^1.5/sqrt(n)~{gb**1.5 / np.sqrt(n):.3f}")
        assert 0.3 < lam.std() / np.sqrt(gb / n) < 2 and 0.3 < (lam**2).std() / (gb**1.5 / np.sqrt(n)) < 2


if __name__ == "__main__":
    check_identity()
    check_mc()
    check_scales()
    print("PASS")

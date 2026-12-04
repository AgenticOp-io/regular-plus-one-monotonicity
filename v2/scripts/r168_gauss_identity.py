"""r168: exact check of the Gamma + Gaussian (Isserlis) representation.

Claim: for the pairing model on n vertices with d stubs each,
  sum_{pairings P} sum_{Z subset P} lam^|Z| prod_v deg_Z(v)!
    = E_xi[ psi(xi)^n ],   xi = (xi0, xi1) standard Gaussian,
  psi(xi) = sum_k C(d,k) k! xi0^(d-k) (sqrt(lam) xi1)^k.
Second moment (two replicas Z, Z' on the same pairing) is the same with a
4-dim Gaussian. Both sides are polynomials in lam; compared coefficientwise.
Run: python -I v2/scripts/r168_gauss_identity.py
"""
from collections import defaultdict
from itertools import product
from math import comb, factorial


def pairings(stubs):
    if not stubs:
        yield []
        return
    a, rest = stubs[0], stubs[1:]
    for i, b in enumerate(rest):
        for p in pairings(rest[:i] + rest[i + 1:]):
            yield [(a, b)] + p


def dfact(a):  # E xi^a for a standard Gaussian
    return 0 if a % 2 else (1 if a == 0 else factorial(a) // (2 ** (a // 2) * factorial(a // 2)))


def pmul(p, q):
    r = defaultdict(int)
    for a, x in p.items():
        for b, y in q.items():
            r[tuple(i + j for i, j in zip(a, b))] += x * y
    return r


def ppow(p, n):
    r = {tuple(0 for _ in next(iter(p))): 1}
    for _ in range(n):
        r = pmul(r, p)
    return r


def brute(n, d, replicas):
    """coefficients in lam (one exponent per replica) of the pairing sum."""
    owner = [v for v in range(n) for _ in range(d)]
    out = defaultdict(int)
    for P in pairings(list(range(n * d))):
        # per-replica polynomial: sum_Z lam^|Z| prod_v deg_Z(v)!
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
        if replicas == 1:
            for k, w in one.items():
                out[(k,)] += w
        else:
            for k, w in one.items():
                for k2, w2 in one.items():
                    out[(k, k2)] += w * w2
    return dict(out)


def gauss1(n, d):
    # psi as polynomial in (xi0, xi1); power of sqrt(lam) = power of xi1
    psi = {(d - k, k): comb(d, k) * factorial(k) for k in range(d + 1)}
    out = defaultdict(int)
    for (a, b), c in ppow(psi, n).items():
        m = c * dfact(a) * dfact(b)
        if m:
            out[(b // 2,)] += m
    return dict(out)


def gauss2(n, d):
    # kernel (1+lam t s)(1+lam' t' s') = <phi, phi>, phi = (1, a t, a' t', a a' t t')
    # Psi = E_{t,t'} (xi0 + a xi1 t + a' xi2 t' + a a' xi3 t t')^d, E t^k = k!
    psi = defaultdict(int)
    for k0 in range(d + 1):
        for k1 in range(d + 1 - k0):
            for k2 in range(d + 1 - k0 - k1):
                k3 = d - k0 - k1 - k2
                mult = factorial(d) // (factorial(k0) * factorial(k1) * factorial(k2) * factorial(k3))
                psi[(k0, k1, k2, k3)] += mult * factorial(k1 + k3) * factorial(k2 + k3)
    out = defaultdict(int)
    for (e0, e1, e2, e3), c in ppow(dict(psi), n).items():
        m = c * dfact(e0) * dfact(e1) * dfact(e2) * dfact(e3)
        if m:  # a-power e1+e3, a'-power e2+e3, both even when m != 0
            out[((e1 + e3) // 2, (e2 + e3) // 2)] += m
    return dict(out)


if __name__ == "__main__":
    for n, d in ((2, 3), (4, 2), (4, 3)):
        b1, g1 = brute(n, d, 1), gauss1(n, d)
        assert b1 == g1, (n, d, b1, g1)
        print(f"first moment  n={n} d={d}: OK  coeffs={[b1[k] for k in sorted(b1)]}")
    for n, d in ((2, 3), (4, 2)):
        b2, g2 = brute(n, d, 2), gauss2(n, d)
        assert b2 == g2, (n, d)
        print(f"second moment n={n} d={d}: OK  ({len(b2)} coefficients)")
    print("PASS")

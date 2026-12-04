"""r170: exact symbolic (a, lambda) second differences of the five sparse-MLLT packages.

Everything is computed in the rational function field Q(a, lam) (sympy.polys.fields),
so there is no sampling: each Delta d is an exact rational function of (a, lam),
and the residue lim_{a->0} a*Delta d is read off exactly.
Formulas (Wick contractions, weights, subtractions) are those of
scripts/next_order_sparse.py, beta_c35_exact.py, beta_k3_exact.py, beta_k4_fraction.py.

usage: python v2/scripts/r170_residues_symbolic.py [package ...]
packages: p64 c35 k3 k4 (default all). Prints the residue and closed forms.
"""
import itertools
import sys
import time

import numpy as np
import sympy as sp
from sympy import QQ
from sympy.polys.fields import field

K, A, LAM = field("a,lam", QQ)
ZERO = K.zero


def laws(a, lam):
    one = ([(0,), (1,)], [1 - lam, lam])
    two = ([(0, 0), (1, 0), (1, 1)], [1 - lam, lam - a, a])
    three = ([(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 0, 1), (1, 1, 1)],
             [1 - lam, lam - 2 * a + a**2 / lam, a - a**2 / lam,
              a - a**2 / lam, a**2 / lam])
    return one, two, three


def set_partitions(items):
    if not items:
        yield []
        return
    first = items[0]
    rest = items[1:]
    for k in range(len(rest) + 1):
        for tail in itertools.combinations(rest, k):
            block = (first,) + tail
            rem = [x for x in rest if x not in tail]
            for p in set_partitions(rem):
                yield [block] + p


def cumulant_tensors(states, probs, max_ell):
    m = len(states[0])
    mean = [sum((p * s[i] for s, p in zip(states, probs)), ZERO) for i in range(m)]
    cen = [[s[i] - mean[i] for i in range(m)] for s in states]
    mom_cache = {}

    def mom(idxs):
        key = tuple(sorted(idxs))
        if key not in mom_cache:
            tot = ZERO
            for c, p in zip(cen, probs):
                t = p
                for i in key:
                    t = t * c[i]
                tot += t
            mom_cache[key] = tot
        return mom_cache[key]

    kap = {}
    for ell in range(2, max_ell + 1):
        parts = [p for p in set_partitions(list(range(ell))) if all(len(b) > 1 for b in p)]
        T = np.empty((m,) * ell, dtype=object)
        for t in itertools.product(range(m), repeat=ell):
            key = tuple(sorted(t))
            if key != t:
                T[t] = T[key]
                continue
            tot = ZERO
            for part in parts:
                term = K.one
                for b in part:
                    term = term * mom(tuple(t[i] for i in b))
                fac = (-1) ** (len(part) - 1) * sp.factorial(len(part) - 1)
                tot += int(fac) * term
            T[t] = tot
        kap[ell] = T
    return kap


def inverse(M):
    """Gauss-Jordan over Q(a,lam)."""
    m = M.shape[0]
    aug = [[M[i, j] for j in range(m)] + [K.one if i == k else ZERO for k in range(m)]
           for i in range(m)]
    for c in range(m):
        piv = next(r for r in range(c, m) if aug[r][c] != 0)
        aug[c], aug[piv] = aug[piv], aug[c]
        pv = aug[c][c]
        aug[c] = [x / pv for x in aug[c]]
        for r in range(m):
            if r != c and aug[r][c] != 0:
                f = aug[r][c]
                aug[r] = [x - f * y for x, y in zip(aug[r], aug[c])]
    out = np.empty((m, m), dtype=object)
    for i in range(m):
        for j in range(m):
            out[i, j] = aug[i][m + j]
    return out


def matchings(lst):
    if not lst:
        yield []
        return
    a = lst[0]
    for i in range(1, len(lst)):
        rest = lst[1:i] + lst[i + 1:]
        for mm in matchings(rest):
            yield [(a, lst[i])] + mm


def wick(S, tensors, cov):
    """E prod_r kappa_r(u_r) for jointly Gaussian u_r, Cov(u_r[c], u_r'[c']) = cov[r][r'] S[c,c'].

    Each kappa_r(u_r) = sum_t kappa_t prod_i u_r[t_i] is expanded into monomials in the
    variables (r, colour); the Gaussian moment of a monomial is computed by the memoised
    Isserlis recursion E[x_0 rest] = sum_j C[x_0, x_j] E[rest without x_0, x_j].
    """
    nv = [t.ndim for t in tensors]
    if sum(nv) % 2:
        return ZERO
    polys = []
    for r, T in enumerate(tensors):
        d = {}
        for t in itertools.product(range(T.shape[0]), repeat=T.ndim):
            if T[t] != 0:
                key = tuple(sorted((r, c) for c in t))
                d[key] = d.get(key, ZERO) + T[t]
        polys.append(d)
    memo = {}

    def cvar(x, y):
        return cov[x[0]][y[0]] * S[x[1], y[1]]

    def moment(mon):
        if not mon:
            return K.one
        if mon in memo:
            return memo[mon]
        x, rest = mon[0], mon[1:]
        tot = ZERO
        seen = {}
        for j, y in enumerate(rest):
            seen[y] = seen.get(y, 0) + 1
            if seen[y] > 1:
                continue
            mult = rest.count(y)
            c = cvar(x, y)
            if c == 0:
                continue
            tot += mult * c * moment(rest[:j] + rest[j + 1:])
        memo[mon] = tot
        return tot

    total = ZERO
    partial = {(): K.one}
    for d in polys:
        nxt = {}
        for m0, c0 in partial.items():
            for m1, c1 in d.items():
                key = tuple(sorted(m0 + m1))
                nxt[key] = nxt.get(key, ZERO) + c0 * c1
        partial = nxt
    for mon, c in partial.items():
        total += c * moment(mon)
    return total


def package_p64(S, kap):
    """d^{(6,4)} = E Phi6 + 1/2 Var W coefficient (next_order_sparse)."""
    c6 = wick(S, [kap[6]], [[K.one]])
    phi6 = -QQ(4, 720) * c6
    cov = [[2 * K.one, K.one], [K.one, 2 * K.one]]
    # two edges, same-edge covariance 2, but next_order_sparse uses 2 same/1 adjacent
    # and ALSO g0=2 for E[k4(u)]; var term below.
    # Cov(k4(u),k4(v)) with adjacent edges: cov [[2,1],[1,2]]
    ee = wick(S, [kap[4], kap[4]], cov)
    eu = wick(S, [kap[4]], [[2 * K.one]])
    varw = QQ(1, 1152) * (ee - eu * eu)
    return phi6 + varw


def package_c35(S, kap):
    cov = [[2 * K.one, K.one], [K.one, 2 * K.one]]
    return wick(S, [kap[3], kap[5]], cov) / 1440


def package_k3(S, kap):
    g0, g = 2 * K.one, K.one
    z = ZERO
    k3, k4 = kap[3], kap[4]
    cov_star = [[g0 if i == j else g for j in range(3)] for i in range(3)]
    E334 = wick(S, [k3, k3, k4], cov_star)
    cov2 = [[g0, g], [g, g0]]
    E33 = wick(S, [k3, k3], cov2)
    E4 = wick(S, [k4], [[g0]])
    star = -(E334 - E33 * E4) / 31104
    cov_path = [[g0, g, z], [g, g0, g], [z, g, g0]]
    E_mid = wick(S, [k3, k4, k3], cov_path)
    E_end = wick(S, [k4, k3, k3], cov_path)
    E_xx_dis = wick(S, [k3, k3], [[g0, z], [z, g0]])
    path = -((E_mid - E_xx_dis * E4) + 2 * (E_end - E33 * E4)) / 10368
    return star + path


def package_k4(S, kap):
    g0, g, z = 2 * K.one, K.one, ZERO
    k3 = kap[3]

    def e2(c):
        return wick(S, [k3, k3], [[g0, c], [c, g0]])

    def tree(cov, weight):
        E4 = wick(S, [k3] * 4, cov)
        disc = (e2(cov[0][1]) * e2(cov[2][3]) + e2(cov[0][2]) * e2(cov[1][3])
                + e2(cov[0][3]) * e2(cov[1][2]))
        return weight * (E4 - disc) / 1296 / 24

    star = [[g0 if i == j else g for j in range(4)] for i in range(4)]
    path = [[g0 if i == j else (g if abs(i - j) == 1 else z) for j in range(4)] for i in range(4)]
    fork = [[g0 if i == j else z for j in range(4)] for i in range(4)]
    for i, j in [(0, 1), (0, 2), (1, 2), (2, 3)]:
        fork[i][j] = fork[j][i] = g
    return tree(star, QQ(1, 24)) + tree(path, QQ(1, 2)) + tree(fork, QQ(1, 2))


PKG = {"p64": (package_p64, 6), "c35": (package_c35, 5), "k3": (package_k3, 4),
       "k4": (package_k4, 3)}


def second_difference(name):
    fn, maxl = PKG[name]
    ds = []
    for states, probs in laws(A, LAM):
        m = len(states[0])
        if m == 1 and name != "p64":
            ds.append(ZERO)
            continue
        kap = cumulant_tensors(states, probs, maxl)
        S = inverse(kap[2])
        ds.append(fn(S, kap))
    return ds[2] + ds[0] - 2 * ds[1]


def main():
    a, lam = sp.symbols("a lam")
    names = sys.argv[1:] or list(PKG)
    for nm in names:
        t0 = time.time()
        D = sp.factor(second_difference(nm).as_expr())
        res = sp.factor(sp.limit(a * D, a, 0))
        print(f"{nm}: Delta d = {D}")
        print(f"{nm}: residue = {res}   ({time.time()-t0:.0f}s)")
        print(f"{nm}: at lam=1/2: {sp.factor(D.subs(lam, sp.Rational(1, 2)))}", flush=True)


if __name__ == "__main__":
    main()

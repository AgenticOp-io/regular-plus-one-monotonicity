"""r91b: tilted edge-overlap Ursell functions by overlap pattern, exact enumeration.

F1, F2 iid nu_L (ordered L-tuple of pairwise disjoint perfect matchings of K_n, union taken),
T = |F1 & F2|, tilted law P_x(F1,F2) ∝ nu(F1) nu(F2) x^T.  xi_e = 1{e in F1&F2}.
By S_n-invariance of the tilted joint law, rho1 is constant, rho2 depends only on the pair
pattern (adjacent / disjoint), rho3 only on the triple pattern.  We compute everything exactly
(Fractions), check  kappa_[3]^{(x)} = sum_patterns N_pi * u3(pi)  against the factorial
cumulant from the law of T, and print per-pattern contributions and pair correlations.

Run: python -I scripts/r91b_ursell.py      (L<=2 only: F2 classes = sorted cycle type)
"""
from fractions import Fraction as Fr
from itertools import combinations, permutations
from collections import Counter, defaultdict


def edges_of(n):
    E = list(combinations(range(n), 2))
    return E, {e: i for i, e in enumerate(E)}


def perfect_matchings(n, idx):
    out = []

    def rec(rem, mask):
        if not rem:
            out.append(mask)
            return
        a = rem[0]
        for b in rem[1:]:
            r = [v for v in rem if v != a and v != b]
            rec(r, mask | (1 << idx[(a, b)]))
    rec(list(range(n)), 0)
    return out


def tuples_union(pms, L):
    """multiplicity of each union graph over ordered L-tuples of pairwise disjoint PMs."""
    cur = Counter({0: 1})
    for _ in range(L):
        nxt = Counter()
        for g, c in cur.items():
            for m in pms:
                if g & m == 0:
                    nxt[g | m] += c
        cur = nxt
    return cur


def cycle_type(mask, E, n):
    adj = defaultdict(list)
    for i, (a, b) in enumerate(E):
        if mask >> i & 1:
            adj[a].append(b); adj[b].append(a)
    seen, ct = set(), []
    for v in range(n):
        if v in seen:
            continue
        st, size = [v], 0
        seen.add(v)
        while st:
            w = st.pop(); size += 1
            for z in adj[w]:
                if z not in seen:
                    seen.add(z); st.append(z)
        ct.append(size)
    return tuple(sorted(ct))


def pair_pat(e, f):
    return 'adj' if len(set(e) | set(f)) == 3 else 'dis'


def trip_pat(e, f, g):
    vs = Counter(e + f + g)
    nv = len(vs)
    if nv == 6:
        return 'disj3'
    if nv == 5:
        return 'P3+K2'
    if nv == 3:
        return 'tri'
    return 'star' if max(vs.values()) == 3 else 'P4'


def analyse(n, L, xs):
    E, idx = edges_of(n)
    pms = perfect_matchings(n, idx)
    U = tuples_union(pms, L)
    tot = sum(U.values())
    classes = {}
    for g, c in U.items():
        k = cycle_type(g, E, n) if L <= 2 else g   # L<=2: cycle type is a complete invariant
        if k not in classes:
            classes[k] = [g, 0]
        classes[k][1] += c
    # N_pi: ordered pattern counts in K_n
    Npair = Counter(pair_pat(E[a], E[b]) for a in range(len(E)) for b in range(len(E)) if a != b)
    Ntrip = Counter(trip_pat(E[a], E[b], E[c]) for a, b, c in permutations(range(len(E)), 3))
    # law of shared set S (as mask) aggregated: weight nu(F2)*nu(F1)
    Sw = Counter()
    for rep, w2 in classes.values():
        for g, c in U.items():
            Sw[g & rep] += w2 * c
    stats = {}
    for S, w in Sw.items():
        es = [E[i] for i in range(len(E)) if S >> i & 1]
        t = len(es)
        pp = Counter(pair_pat(a, b) for a, b in permutations(es, 2))
        tp = Counter(trip_pat(a, b, c) for a, b, c in permutations(es, 3))
        stats[S] = (t, pp, tp, w)
    res = {}
    for x in xs:
        Z = Fr(0); m = [Fr(0)] * 4
        P2 = Counter(); P3 = Counter()
        for t, pp, tp, w in stats.values():
            wt = w * Fr(x) ** t
            Z += wt
            for k in range(4):
                ff = 1
                for j in range(k):
                    ff *= (t - j)
                m[k] += wt * ff
            for p, c in pp.items():
                P2[p] += wt * c
            for p, c in tp.items():
                P3[p] += wt * c
        mu = [mk / Z for mk in m]
        k3 = mu[3] - 3 * mu[1] * mu[2] + 2 * mu[1] ** 3
        rho1 = mu[1] / len(E)
        rho2 = {p: P2[p] / Z / Npair[p] for p in Npair}
        rho3 = {p: P3[p] / Z / Ntrip[p] for p in Ntrip}
        # pair patterns inside each triple pattern (unordered multiset of 3 sub-pair patterns)
        sub = {'disj3': ('dis',) * 3, 'P3+K2': ('adj', 'dis', 'dis'), 'star': ('adj',) * 3,
               'P4': ('adj', 'adj', 'dis'), 'tri': ('adj',) * 3}
        u3 = {p: rho3[p] - rho1 * sum(rho2[q] for q in sub[p]) + 2 * rho1 ** 3 for p in Ntrip}
        contrib = {p: Ntrip[p] * u3[p] for p in Ntrip}
        k2 = mu[2] - mu[1] ** 2
        # coincidence (diagonal) terms of mu1*mu2 and mu1^3 over non-distinct triples:
        # kappa_[3] = sum_distinct u3 - 6 rho1 kappa_[2] - 4 |E| rho1^3   (exact identity)
        contrib['diag'] = -6 * rho1 * k2 - 4 * len(E) * rho1 ** 3
        assert sum(contrib.values()) == k3, (n, L, x)
        assert sum(Npair[p] * (rho2[p] - rho1 ** 2) for p in Npair) - len(E) * rho1 ** 2 == k2
        res[x] = dict(k3=k3, k2=k2, rho1=rho1, r2={p: rho2[p] / rho1 ** 2 - 1 for p in rho2},
                      contrib=contrib, rel3={p: (u3[p] / rho1 ** 3) for p in u3})
    return res


if __name__ == '__main__':
    cases = [(6, 1), (8, 1), (10, 1), (12, 1), (6, 2), (8, 2), (10, 2)]
    xs = [1, 2, 3]
    for n, L in cases:
        r = analyse(n, L, xs)
        for x in xs:
            d = r[x]
            print(f"n={n} L={L} x={x}: k3={float(d['k3']):+.3e}  k3*n^2/L^4={float(d['k3'])*n*n/L**4:+.3f}"
                  f"  k2*n/L^2={float(d['k2'])*n/L**2:+.3f}")
            print("   r2 (rho2/rho1^2-1):", {p: round(float(v), 4) for p, v in d['r2'].items()},
                  " n*r2_dis/L^2:", round(float(d['r2']['dis']) * n / L ** 2, 3))
            print("   contrib N*u3:", {p: f"{float(v):+.2e}" for p, v in d['contrib'].items()})
    print("all asserts passed")

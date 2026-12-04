"""r117: well-posed config-split; exact n=6, Rao-Blackwellised Monte Carlo n=8,10.

Canonical peel CAN(d,m,p):  X ~ G(n,p);  G uniform on Omega_d^+(X) = {d-factors G
of X with N_m(X\\G) >= 1};  H uniform on Omega_m(X\\G);  F = G u H.  Conditioned on
Omega_d^+(X) nonempty.  Exact per-host law:  L(F|X) = W_X(F) / N_d^+(X) with
W_X(F) = sum_{G in Omega_d(F)} 1/N_m(X\\G)  (so sum_F W_X(F) = N_d^+(X)).
r113 variant: G uniform on Omega_d(X), failed pairs dropped; host reweighted N_d^+/N_d.

All laws here are S_n-invariant, so TV = (1/2) sum over isomorphism types.

  python -I r117_config_split.py            exact n=6 (Fractions, asserts) + MC n=8,10
  python -I r117_config_split.py 4000       same with 4000 hosts per MC cell
"""
import math
import random
import sys
from fractions import Fraction as Fr
from itertools import combinations

import networkx as nx
import numpy as np

OMEGA = {  # |Omega_k| on n labelled vertices (A002829 for k=3, A001205 for k=2)
    6: {1: 15, 2: 70, 3: 70},
    8: {1: 105, 2: 3507, 3: 19355},
    10: {1: 945, 2: 286884, 3: 11180820},
}


class Graphs:
    def __init__(self, n):
        self.n = n
        self.E = list(combinations(range(n), 2))
        self.eid = {e: i for i, e in enumerate(self.E)}
        self.types = {}  # invariant -> [mu_k(type) from |Aut|, representative mask, VF2 checks]
        self.memo = {}

    def factors(self, mask, k):
        """All k-regular spanning subgraphs of the graph `mask` (edge bitmask)."""
        n, eid = self.n, self.eid
        adj = [[] for _ in range(n)]
        for i, (a, b) in enumerate(self.E):
            if mask >> i & 1:
                adj[a].append(b)
        need = [k] * n
        out = []

        def rec(v, acc):
            while v < n and need[v] == 0:
                v += 1
            if v == n:
                out.append(acc)
                return
            cand = [u for u in adj[v] if need[u] > 0]
            r = need[v]
            if r > len(cand):
                return
            need[v] = 0
            for S in combinations(cand, r):
                for u in S:
                    need[u] -= 1
                rec(v + 1, acc | sum(1 << eid[(v, u)] for u in S))
                for u in S:
                    need[u] += 1
            need[v] = r

        rec(0, 0)
        return out

    def inv(self, mask):
        """Iso-type key: sorted per-vertex closed-walk counts, lengths 3..n.
        shortcut: invariant, not a canonical form; verified complete at n=6,8 (all
        types, orbit sums) and spot-checked with VF2 at n=10 below."""
        n = self.n
        A = np.zeros((n, n), dtype=np.int64)
        for i, (a, b) in enumerate(self.E):
            if mask >> i & 1:
                A[a, b] = A[b, a] = 1
        P, rows = A.copy(), []
        for _ in range(3, n + 1):
            P = P @ A
            rows.append(np.diag(P).copy())
        return tuple(sorted(zip(*[r.tolist() for r in rows])))

    def nxg(self, mask):
        g = nx.Graph()
        g.add_nodes_from(range(self.n))
        g.add_edges_from(e for i, e in enumerate(self.E) if mask >> i & 1)
        return g

    def typ(self, mask, D):
        if mask in self.memo:
            return self.memo[mask]
        k = self.memo[mask] = self.inv(mask)
        if k not in self.types:
            g = self.nxg(mask)
            aut = sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(g, g).isomorphisms_iter())
            self.types[k] = [Fr(math.factorial(self.n), aut * OMEGA[self.n][D]), mask, 0]
        t = self.types[k]
        if t[2] < 3 and t[1] != mask:  # VF2 spot check of the invariant
            assert nx.is_isomorphic(self.nxg(t[1]), self.nxg(mask))
            t[2] += 1
        return k


def host_laws(Gr, X, d, m):
    """Conditional type laws given host X (exact Fractions); None where undefined."""
    D = d + m
    Gs = Gr.factors(X, d)
    Nm = {g: len(Gr.factors(X & ~g, m)) for g in Gs}
    Gp = [g for g in Gs if Nm[g] > 0]
    Fs = Gr.factors(X, D)
    L, Gm, nuD, nud = {}, {}, {}, {}
    if Gp:
        for g in Gp:
            for h in Gr.factors(X & ~g, m):
                t = Gr.typ(g | h, D)
                L[t] = L.get(t, 0) + Fr(1, len(Gp) * Nm[g])
            t = Gr.typ(g, d)
            Gm[t] = Gm.get(t, 0) + Fr(1, len(Gp))
    Z = [len(Gr.factors(f, d)) for f in Fs]
    Zt = {}  # per-host Z_d-tilt of Unif Omega_D(X): the law L would be if N_m(X\G) were flat
    for f, z in zip(Fs, Z):
        t = Gr.typ(f, D)
        nuD[t] = nuD.get(t, 0) + Fr(1, len(Fs))
        if z:
            Zt[t] = Zt.get(t, 0) + Fr(z, sum(Z))
    assert (sum(Z) > 0) == (len(Gp) > 0)
    for g in Gs:
        t = Gr.typ(g, d)
        nud[t] = nud.get(t, 0) + Fr(1, len(Gs))
    return L, Gm, nuD, nud, len(Gs), len(Gp), Fs, Nm, Zt


def tilt_mu(Gr, d, D):
    """(1/2) E_mu_D |Z_d/E Z_d - 1| over all types (exact; complete type list)."""
    full = (1 << len(Gr.E)) - 1
    reps = {}
    for f in Gr.factors(full, D):
        reps.setdefault(Gr.typ(f, D), f)
    assert sum(Gr.types[t][0] for t in reps) == 1
    z = {t: len(Gr.factors(f, d)) for t, f in reps.items()}
    Ez = sum(Gr.types[t][0] * z[t] for t in reps)
    return sum(Gr.types[t][0] * abs(z[t] / Ez - 1) for t in reps) / 2


def add(acc, law, w):
    for t, v in law.items():
        acc[t] = acc.get(t, 0) + w * v


def tv_types(P, Q):
    """TV of two S_n-invariant laws given as type -> mass. Missing mass of Q counted."""
    s = sum(abs(P.get(t, 0) - Q.get(t, 0)) for t in set(P) | set(Q))
    return (s + max(0, 1 - sum(Q.values()))) / 2


def mu(Gr, D, seen):
    return {t: Gr.types[t][0] for t in seen}


# ---------------------------------------------------------------- exact n = 6
def exact6():
    Gr = Graphs(6)
    NE = len(Gr.E)
    # type keys complete at n=6: orbit sums equal |Omega_k|
    for k in (1, 2, 3):
        ts = {Gr.typ(f, k) for f in Gr.factors((1 << NE) - 1, k)}
        assert sum(Gr.types[t][0] for t in ts) == 1, k
    res = {}
    for d, m in [(1, 1), (1, 2), (2, 1)]:
        D = d + m
        acc = {s: {} for s in range(NE + 1)}  # per edge count k
        for X in range(1 << NE):
            k = bin(X).count("1")
            L, Gm, nuD, nud, Nd, Ndp, Fs, Nm, Zt = host_laws(Gr, X, d, m)
            if Ndp:
                # identity L(F|X) = W_X(F)/N_d^+(X) against the sampled peel law
                Wt = {}
                for f in Fs:
                    add(Wt, {Gr.typ(f, D): sum(Fr(1, Nm[g]) for g in Gr.factors(f, d))}, Fr(1, Ndp))
                assert {t: v for t, v in Wt.items() if v} == L and sum(Wt.values()) == 1
            a = acc[k]
            for name, law, w in (("L", L, 1), ("Gm", Gm, 1), ("nuD", nuD, 1), ("nud", nud, 1), ("Zt", Zt, 1),
                                 ("L113", L, Fr(Ndp, Nd) if Nd else 0),
                                 ("Gm113", Gm, Fr(Ndp, Nd) if Nd else 0)):
                add(a.setdefault(name, {}), law, w)
            for name, ok in (("sL", Ndp > 0), ("sD", len(Fs) > 0), ("sd", Nd > 0)):
                a[name] = a.get(name, 0) + ok
            a["s113"] = a.get("s113", 0) + (Fr(Ndp, Nd) if Nd else 0)
        for p in (Fr(1, 2), Fr(2, 3), Fr(4, 5)):
            w = [p ** k * (1 - p) ** (NE - k) for k in range(NE + 1)]

            def law(name, s):
                tot = sum(w[k] * acc[k].get(s, 0) for k in range(NE + 1))
                out = {}
                for k in range(NE + 1):
                    add(out, acc[k].get(name, {}), w[k] / tot)
                return out

            Lc, Gm, nuD, nud = law("L", "sL"), law("Gm", "sL"), law("nuD", "sD"), law("nud", "sd")
            L113, G113, Zt = law("L113", "s113"), law("Gm113", "s113"), law("Zt", "sL")
            for P in (Lc, Gm, nuD, nud, L113, G113, Zt):
                assert sum(P.values()) == 1
            muD, mud = mu(Gr, D, set(Lc) | set(nuD)), mu(Gr, d, set(Gm) | set(nud))
            r = dict(L=tv_types(Lc, muD), nuD=tv_types(nuD, muD), LnuD=tv_types(Lc, nuD),
                     LZt=tv_types(Lc, Zt), ZtnuD=tv_types(Zt, nuD),
                     Gm=tv_types(Gm, mud), nud=tv_types(nud, mud),
                     L113=tv_types(L113, muD), G113=tv_types(G113, mud))
            assert r["L"] <= r["nuD"] + r["LnuD"] and r["L"] >= abs(r["nuD"] - r["LnuD"])
            res[(d, m, p)] = r
            print(f"n=6 d={d} m={m} p={p}: " + "  ".join(f"{a}={float(b):.5f}" for a, b in r.items()))
    # r113 reproduction (its canonical model = the L113 variant)
    assert res[(1, 1, Fr(1, 2))]["L113"] == Fr(1, 7) == res[(1, 1, Fr(2, 3))]["L113"]
    assert abs(float(res[(1, 2, Fr(1, 2))]["L113"]) - 0.0302) < 5e-5
    assert abs(float(res[(2, 1, Fr(1, 2))]["L113"]) - 0.0546) < 5e-5
    assert abs(float(res[(2, 1, Fr(1, 2))]["G113"]) - 0.040) < 5e-4
    # (1,1): F is a union of even cycles, so L = point mass on C6 and TV = mu_2(2C3) = 1/7
    for p in (Fr(1, 2), Fr(2, 3), Fr(4, 5)):
        assert res[(1, 1, p)]["L"] == Fr(1, 7)
    # fixed-D obstruction size: (1/2) E_mu |Z_d/EZ_d - 1|; (1,1) equals mu_2(odd cycle) = 1/7
    for d, D in [(1, 2), (1, 3), (2, 3)]:
        t = tilt_mu(Gr, d, D)
        print(f"n=6 tilt_mu(d={d},D={D}) = {t} = {float(t):.5f}")
        if (d, D) == (1, 2):
            assert t == Fr(1, 7)
    return res


# ------------------------------------------------------------ Monte Carlo n=8,10
def mc(n, d, m, p, hosts, seed):
    Gr, rng, D = Graphs(n), random.Random(seed), d + m
    NE = len(Gr.E)
    tm = None
    if n == 8:  # type keys complete: orbit sums of all types = 1
        for k in sorted({d, m, D}):
            ts = {Gr.typ(f, k) for f in Gr.factors((1 << NE) - 1, k)}
            assert sum(Gr.types[t][0] for t in ts) == 1, k
        tm = float(tilt_mu(Gr, d, D))
    B = 10
    batches = [[{}, {}, {}, {}, {}, [0, 0, 0, 0]] for _ in range(B)]
    for i in range(hosts):
        X = sum(1 << j for j in range(NE) if rng.random() < p)
        L, Gm, nuD, nud, Nd, Ndp, Fs, _, Zt = host_laws(Gr, X, d, m)
        b = batches[i % B]
        for acc, law in zip(b[:5], (L, Gm, nuD, nud, Zt)):
            add(acc, {t: float(v) for t, v in law.items()}, 1.0)
        b[5][0] += Ndp > 0
        b[5][1] += len(Fs) > 0
        b[5][2] += Nd > 0
        b[5][3] += 1

    def laws(bs):
        s = [sum(b[5][j] for b in bs) for j in range(4)]
        out = []
        for j, sj in zip(range(5), (s[0], s[0], s[1], s[2], s[0])):
            tot = {}
            for b in bs:
                add(tot, b[j], 1.0 / max(sj, 1))
            out.append(tot)
        return out, s[0] / s[3]

    (Lc, Gm, nuD, nud, Zt), PS = laws(batches)
    muD = {t: float(v) for t, v in mu(Gr, D, set(Lc) | set(nuD)).items()}
    mud = {t: float(v) for t, v in mu(Gr, d, set(Gm) | set(nud)).items()}
    full = dict(L=tv_types(Lc, muD), nuD=tv_types(nuD, muD), LnuD=tv_types(Lc, nuD),
                LZt=tv_types(Lc, Zt), ZtnuD=tv_types(Zt, nuD),
                Gm=tv_types(Gm, mud), nud=tv_types(nud, mud), PS=PS)
    # noise floor of a full-sample TV estimate ~ TV(half A, half B)/2
    (a, _, c, _, _), _ = laws(batches[0::2])
    (b, _, e, _, _), _ = laws(batches[1::2])
    floor = dict(L=tv_types(a, b) / 2, nuD=tv_types(c, e) / 2)
    if tm is not None:
        floor["tilt_mu"] = tm
    return full, floor


if __name__ == "__main__":
    hosts = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    ns = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else (8, 10)
    exact6()
    print("PASS exact n=6")
    for n in ns:
        for d, m in [(1, 1), (1, 2), (2, 1)]:
            D = d + m
            for label, p in (("rho=3/4", D / (0.75 * (n - 1))), ("p=1/2", 0.5)):
                full, floor = mc(n, d, m, p, hosts, seed=117 + n + 10 * d + m)
                assert all(0 <= v <= 1 for v in full.values())
                print(f"n={n} d={d} m={m} {label} p={p:.3f}: "
                      + "  ".join(f"{k}={v:.4f}" for k, v in full.items())
                      + "  " + "  ".join(f"[{k}]={v:.4f}" for k, v in floor.items()), flush=True)
    print("PASS")

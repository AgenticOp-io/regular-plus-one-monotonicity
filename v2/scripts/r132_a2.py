r"""r132a: exact (A2) check. python -I r132_a2.py [nmax] [p_num/p_den]
Hosts X = all isomorphism classes of graphs on n vertices (weighted n!/|Aut| p^e q^(C-e)), exact Fractions.
For F in Omega_D(X): W(F)=sum_{G in Omega_d(F)} 1/N_m(X\G), Z=|Omega_d(F)|, A=W/Z (Z>=1).
alpha(X)=mean of A over F with Z>=1.  (A2) quantity  R = E_nu_D (A/alpha-1)^2  with nu_D = P(X|N_D>=1)*Unif Omega_D(X);
F with Z=0 contribute 0 to W; reported separately (convention 'literal': A:=0 there)."""
import math, sys, os
from fractions import Fraction as Fr
from itertools import combinations
import networkx as nx
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r117_config_split import Graphs  # reuse factor enumerator (no side effects on import assumed)

def classes(nmax):
    """iso classes of graphs by vertex extension; returns {n: [nx.Graph]}"""
    out = {1: [nx.empty_graph(1)]}
    for n in range(2, nmax + 1):
        buckets, res = {}, []
        for g in out[n - 1]:
            for r in range(n):
                for S in combinations(range(n - 1), r):
                    h = g.copy(); h.add_node(n - 1); h.add_edges_from((n - 1, s) for s in S)
                    key = nx.weisfeiler_lehman_graph_hash(h, iterations=3) + str(sorted(d for _, d in h.degree()))
                    L = buckets.setdefault(key, [])
                    if not any(nx.is_isomorphic(h, k) for k in L):
                        L.append(h); res.append(h)
        out[n] = res
    return out

def aut(g):
    return sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(g, g).isomorphisms_iter())

def run(n, d, m, p, graphs):
    D = d + m; q = 1 - p; C = n * (n - 1) // 2
    Gr = Graphs(n); eid = Gr.eid
    tot = Fr(0); Rnum = Fr(0); Pnum = Fr(0); worst_host = (Fr(0), None); worst_pt = Fr(0); z0 = Fr(0); Rlit = Fr(0)
    for g in graphs:
        if min(dict(g.degree()).values(), default=0) < D: continue
        X = sum(1 << eid[tuple(sorted(e))] for e in g.edges())
        Fs = Gr.factors(X, D)
        if not Fs: continue
        w = Fr(math.factorial(n), aut(g)) * p ** g.number_of_edges() * q ** (C - g.number_of_edges())
        memo = {}
        def Nm(G):
            if G not in memo: memo[G] = len(Gr.factors(X & ~G, m))
            return memo[G]
        As, nz0 = [], 0
        for F in Fs:
            Gs = Gr.factors(F, d)
            if not Gs: nz0 += 1; continue
            ns = [Nm(G) for G in Gs]; assert all(ns)
            As.append(sum(Fr(1, x) for x in ns) / len(Gs))
        Pnum += w; tot += w * len(Fs); z0 += w * nz0
        if not As:
            Rlit += w; continue
        al = sum(As) / len(As)
        s = sum((a / al - 1) ** 2 for a in As)           # over Z>=1 F
        Rnum += w * s / len(Fs)
        # literal convention A:=0 for Z=0, alpha = mean over Z>=1 F: adds (0-1)^2 each
        Rlit += w * (s + nz0) / len(Fs)
        hv = s / len(Fs)
        if hv > worst_host[0]: worst_host = (hv, (g.number_of_edges(), len(Fs), len(As)))
        worst_pt = max(worst_pt, max(abs(a / al - 1) for a in As))
    # nu_D weights: P(X)*1/N_D per F  -> normalise by P(N_D>=1) = Pnum/2^... ; here w is labelled-count weight
    # E_nu[(A/al-1)^2] = sum_X w(X) * mean_F(...) / sum_X w(X)
    # Rnum used sum over F (not mean): redo with mean via per-host: accumulate separately
    return Pnum, Rnum, Rlit, tot, z0, worst_host, worst_pt

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    pp = Fr(sys.argv[2]) if len(sys.argv) > 2 else Fr(1, 2)
    cl = classes(nmax)
    assert [len(cl[k]) for k in range(1, min(nmax, 8) + 1)] == [1, 2, 4, 11, 34, 156, 1044, 12346][:min(nmax, 8)]
    print("p =", pp)
    for n in range(4, nmax + 1):
        for d, m in [(1, 1), (1, 2), (2, 2)]:
            D = d + m
            if (n * D) % 2 or (n * d) % 2 or n <= D: continue
            Pn, Rn, Rl, tot, z0, wh, wp = run(n, d, m, pp, cl[n])
            print(f"n={n} (d,m)=({d},{m}) P(N_D>=1)={float(Pn):.4g} "
                  f"R={float(Rn / Pn):.6g} Rlit={float(Rl / Pn):.6g} fracZ0={float(z0 / tot):.4g} "
                  f"worst_host_relvar={float(wh[0]):.4g}{wh[1]} worst_pt|A/al-1|={float(wp):.4g}", flush=True)

    # n=9,10: random hosts X~G(n,p) (not full enumeration: iso classes too many for Python), exact per host
    import random
    rng = random.Random(1)
    for n, d, m in [(9, 2, 2), (10, 1, 1), (10, 1, 2)]:
        D = d + m; Gr = Graphs(n); H = int(sys.argv[3]) if len(sys.argv) > 3 else 200
        vals, wp, good = [], 0.0, 0
        for _ in range(H):
            X = sum(1 << i for i in range(len(Gr.E)) if rng.random() < float(pp))
            Fs = Gr.factors(X, D)
            if not Fs: continue
            good += 1; memo = {}; As = []
            for F in Fs:
                Gs = Gr.factors(F, d)
                if not Gs: continue
                ns = [memo.setdefault(G, len(Gr.factors(X & ~G, m))) for G in Gs]
                As.append(sum(Fr(1, x) for x in ns) / len(Gs))
            if not As: continue
            al = sum(As) / len(As)
            vals.append(float(sum((a / al - 1) ** 2 for a in As) / len(Fs))); wp = max(wp, max(float(abs(a / al - 1)) for a in As))
        print(f"MC n={n} (d,m)=({d},{m}) hosts_with_F={good}/{H} R~{sum(vals) / max(1, good):.4g} max_host_relvar={max(vals, default=0):.4g} worst_pt={wp:.4g}", flush=True)
    print("PASS")

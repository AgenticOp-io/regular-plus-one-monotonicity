"""r167 self-check: N_k = tr B^k equals 2k * (#k-cycles) for k = 3, 4, 5 on random regular graphs,
and N_6 = 12 C_6 + 6 C_3 + (walks on excess>=1 cores), i.e. the first non-cycle term appears at k = 6.
Run: python -I v2/scripts/r167_check.py"""
import itertools, random
import networkx as nx
import numpy as np


def nb_traces(G, kmax):
    arcs = [(u, v) for u, v in G.edges()] + [(v, u) for u, v in G.edges()]
    idx = {a: i for i, a in enumerate(arcs)}
    B = np.zeros((len(arcs), len(arcs)), dtype=object)
    for (u, v), i in idx.items():
        for w in G[v]:
            if w != u:
                B[i, idx[(v, w)]] = 1
    out, M = {}, np.identity(len(arcs), dtype=object)
    for k in range(1, kmax + 1):
        M = M.dot(B)
        out[k] = int(sum(M[i, i] for i in range(len(arcs))))
    return out


def cycle_counts(G, kmax):
    # count simple cycles of length k by DFS from the smallest vertex
    cnt = {k: 0 for k in range(3, kmax + 1)}
    nodes = sorted(G)
    for s in nodes:
        stack = [(s, [s])]
        while stack:
            v, path = stack.pop()
            for w in G[v]:
                if w == s and len(path) >= 3:
                    cnt[len(path)] += 1
                elif w > s and w not in path and len(path) < kmax:
                    stack.append((w, path + [w]))
    return {k: c // 2 for k, c in cnt.items()}  # each cycle found in 2 directions


random.seed(167)
for (n, d) in [(14, 3), (16, 4), (14, 5), (18, 6)]:
    for t in range(3):
        G = nx.random_regular_graph(d, n, seed=random.randrange(10**9))
        N = nb_traces(G, 6)
        C = cycle_counts(G, 6)
        for k in (3, 4, 5):
            assert N[k] == 2 * k * C[k], (n, d, k, N[k], C[k])
        extra6 = N[6] - 12 * C[6] - 6 * C[3]
        assert extra6 >= 0
        print(f"n={n} d={d}: N3..5 = 2k C_k ok; N6 - 12C6 - 6C3 = {extra6} (excess>=1 cores)")
print("all asserts pass")

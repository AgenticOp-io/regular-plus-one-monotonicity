# Exact check of the internal consistency claim: small-n enumeration of E_g Y.
from fractions import Fraction
from itertools import combinations
import sys
def count(n, g):
    # number of g-regular simple graphs on n labelled vertices, plus sum over PMs of containment count
    edges = list(combinations(range(n), 2))
    m = len(edges)
    pms = []
    def gen(rem):
        if not rem: yield []; return
        a = rem[0]
        for b in rem[1:]:
            r2 = [x for x in rem if x not in (a, b)]
            for t in gen(r2): yield [(a, b)] + t
    pms = list(gen(list(range(n))))
    tot = 0; sumY = 0
    idx = {e: i for i, e in enumerate(edges)}
    pmmask = [sum(1 << idx[e] for e in M) for M in pms]
    # enumerate g-regular subgraphs via bitmask backtracking over edges
    deg = [0]*n
    def rec(i, mask):
        nonlocal tot, sumY
        if i == m:
            if all(d == g for d in deg):
                tot += 1
                sumY += sum(1 for pm in pmmask if mask & pm == pm)
            return
        a, b = edges[i]
        for take in (0, 1):
            if take:
                if deg[a] >= g or deg[b] >= g: continue
                deg[a] += 1; deg[b] += 1
                rec(i+1, mask | (1 << i))
                deg[a] -= 1; deg[b] -= 1
            else:
                # prune: vertex a must be finished when its last edge is passed
                rec(i+1, mask)
    rec(0, 0)
    return tot, sumY
n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
for g in (1, 2, 3):
    N, S = count(n, g)
    print(n, g, "N=", N, "E_g Y=", Fraction(S, N) if N else None)

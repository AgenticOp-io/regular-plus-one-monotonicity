# r67c: brute-force check (full enumeration, Fractions) of the 2-switch identity WITH FORBIDDEN PAIRS:
#   for u,v in S, w a vertex with no forbidden pair, uv allowed, A={uv in G, uw notin G}, B={uw in G, uv notin G},
#   K=codeg(v,w)+1{vw}, f=|N(w) cap F_v| (F_v = forbidden partners of v):
#      P(B) - P(B, K=d_v) = P(A) * E[(d_w-K-f)/(d_v-K) | A]          (exact)
# and the closed form  p_uv = r + (t_u - r - z)/rho  is then an identity per w.
import itertools
from fractions import Fraction as F
from r66b_brute import graphs, K

def check(d, Fb, u, v, w):
    Fb = {frozenset(e) for e in Fb}
    Gs = [G for G in graphs(d) if not any(b in G[a] for a, b in map(tuple, Fb))]
    Fv = {next(iter(e - {v})) for e in Fb if v in e}
    A = [G for G in Gs if v in G[u] and w not in G[u]]
    B = [G for G in Gs if w in G[u] and v not in G[u]]
    if not A: return False
    rho = sum(F(d[w] - K(G, v, w) - len(G[w] & Fv), d[v] - K(G, v, w)) for G in A) / len(A)
    z = sum(1 for G in B if K(G, v, w) == d[v])
    assert F(len(B) - z) == len(A) * rho, (d, Fb, u, v, w)
    # without the f term the identity is generally false when F_v is non-empty
    rho0 = sum(F(d[w] - K(G, v, w), d[v] - K(G, v, w)) for G in A) / len(A)
    return F(len(B) - z) != len(A) * rho0

if __name__ == "__main__":
    cases = [  # (degrees, forbidden pairs) ; specials = vertices 0..k-1
        ([2, 3, 3, 3, 3, 3, 3, 2], [(0, 1)]),
        ([2, 2, 3, 3, 3, 3, 3, 3], [(0, 2), (1, 2)]),
        ([2, 1, 2, 3, 3, 3, 3, 3], [(0, 1), (0, 2)]),
        ([3, 2, 2, 4, 4, 4, 4, 3], [(1, 2), (0, 1)]),
        ([2, 2, 2, 3, 3, 3, 3, 4, 4], [(0, 1), (1, 2)]),
        ([3, 3, 2, 2, 3, 3, 3, 3], [(0, 2), (1, 3), (2, 3)]),
    ]
    nt = nf = 0
    for d, Fb in cases:
        if sum(d) % 2: continue
        bad = {a for e in Fb for a in e}
        for u, v in itertools.permutations(range(len(d)), 2):
            if frozenset((u, v)) in {frozenset(e) for e in Fb} or d[v] == 0: continue
            for w in range(len(d)):
                if w in (u, v) or w in bad: continue
                r = check(d, Fb, u, v, w); nt += 1; nf += bool(r)
        print("ok", d, Fb, flush=True)
    print("identity verified on", nt, "triples; f-term needed in", nf)

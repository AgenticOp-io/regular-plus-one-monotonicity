# r67a: brute-force (full enumeration, Fractions) of the two exact identities used for NON-regular M-changing steps.
#  (I1) v generic (d_v = D, the common degree of all non-special vertices), u any:   n_g P(uv) = d_u - sum_{s in S'} P(us)
#       n_g = #generic vertices other than u (v included), S' = special vertices other than u.  (exchangeability of generics)
#  (I2) u,v both special with d_u = d_v = m = D-1, g a fixed generic vertex (d_g = D):
#       d_u - sum_{s in S''} P(us) = p (1 + n_g (rho - q (rho-1))) + n_g z
#       p = P(uv), A = {uv in G, ug notin G}, K = codeg(v,g)+1{vg}, rho = E[(D-K)/(m-K) | A], q = P(ug | uv),
#       z = P(ug in G, uv notin G, K = m),  S'' = specials other than u,v.  (r66b 2-switch with z, + exchangeability)
#  Also: K <= m-1 on A; for two generics g,g' the z-term vanishes (K <= d_g - 1 on B).
import itertools
from fractions import Fraction as F
from r66b_brute import graphs, K
def P(Gs, ev): return F(sum(1 for G in Gs if ev(G)), len(Gs))
def generic(d, D): return [i for i in range(len(d)) if d[i] == D]
def check_I1(d, D, u, v):
    Gs = graphs(d); gen = [i for i in generic(d, D) if i != u]; assert v in gen
    Sp = [s for s in range(len(d)) if s != u and s not in gen]
    lhs = len(gen) * P(Gs, lambda G: v in G[u]); rhs = d[u] - sum(P(Gs, lambda G, s=s: s in G[u]) for s in Sp)
    assert lhs == rhs, (d, u, v)
    for g in gen:  # z between generics is identically 0
        assert all(K(G, v, g) <= D - 1 for G in Gs if g in G[u] and v not in G[u]) or g == v
    return float(lhs / len(gen))
def check_I2(d, D, u, v, g):
    m = D - 1; assert d[u] == d[v] == m and d[g] == D
    Gs = graphs(d); gen = [i for i in generic(d, D) if i != u]; Spp = [s for s in range(len(d)) if s not in gen and s not in (u, v)]
    p = P(Gs, lambda G: v in G[u]); A = [G for G in Gs if v in G[u] and g not in G[u]]
    assert all(K(G, v, g) <= m - 1 for G in A)
    rho = sum(F(D - K(G, v, g), m - K(G, v, g)) for G in A) / len(A)
    q = F(sum(1 for G in Gs if v in G[u] and g in G[u]), sum(1 for G in Gs if v in G[u]))
    z = P(Gs, lambda G: g in G[u] and v not in G[u] and K(G, v, g) == m)
    lhs = d[u] - sum(P(Gs, lambda G, s=s: s in G[u]) for s in Spp)
    assert lhs == p * (1 + len(gen) * (rho - q * (rho - 1))) + len(gen) * z, (d, u, v, g)
    EK = sum(K(G, v, g) for G in A) / F(len(A))
    return dict(p=float(p), rho=float(rho), q=float(q), z=float(z), EK_A=float(EK))
if __name__ == "__main__":
    # (d, D, u, v): Case-1 bases on the cycle path (u = last touched vertex, v = next, still generic)
    for d, D, u, v in [([3]*8, 3, 0, 1), ([2,2,3,3,3,3,3,3], 3, 1, 2), ([2,1,2,3,3,3,3,3], 3, 2, 3), ([3,2,3,4,4,4,4], 4, 2, 3),
                       ([3,3,4,4,4,4,4,4], 4, 1, 2), ([4,3,4,5,5,5,5,5], 5, 2, 3), ([2,2,1,3,3,3,3,3], 3, 1, 3)]:
        print("I1 ok", d, "u,v=", u, v, "P(uv)=%.5f" % check_I1(d, D, u, v), flush=True)
    # Case-2 (closing-step) bases: u,v at D-1, cycle interior at D-2
    for d, D, u, v, g in [([2,2,3,3,3,3,3,3], 3, 0, 1, 2), ([2,1,1,2,3,3,3,3], 3, 3, 0, 4), ([3,2,3,4,4,4,4], 4, 2, 0, 3),
                          ([3,3,4,4,4,4,4,4], 4, 0, 1, 5), ([3,2,2,3,4,4,4,4], 4, 3, 0, 6), ([4,3,4,5,5,5,5,5], 5, 2, 0, 3),
                          ([4,4,5,5,5,5,5,5], 5, 1, 0, 7)]:
        print("I2 ok", d, "u,v,g=", u, v, g, {k: round(x, 5) for k, x in check_I2(d, D, u, v, g).items()}, flush=True)
    print("all r67a identities verified")

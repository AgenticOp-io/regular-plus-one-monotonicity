# r69: brute-force check of Lemma A' (notes/r68_verified.md sec 2) by full enumeration.
# For G in S1 = {H0+xy in G, G avoids F}: forward switchings G -> G-xy-ab+xa+yb over oriented edges (a,b)
# with ab notin H0, a notin N[x], b notin N[y], xa,yb not forbidden. Checked:
#   (i)  every image lies in S0 = {H0 in G, xy notin G, avoids F}  and the map (G,a,b) -> G' is injective;
#   (ii) per graph: #forward >= M - excl, excl = 2(D+1)D + D(|F_x|+|F_y|) + 2h   (D = max degree);
#   (iii) per G' in S0: #preimages <= d_x d_y.   Hence |S1|(M-excl) <= |S0| d_x d_y, i.e. Lemma A'.
import itertools, random
from r66b_brute import graphs

def check(d, Fb, H0, x, y):
    Fb = {frozenset(e) for e in Fb}; H0 = {frozenset(e) for e in H0}
    ok = lambda G: all(b not in G[a] for a, b in map(tuple, Fb))
    Gs = [G for G in graphs(d) if ok(G) and all(b in G[a] for a, b in map(tuple, H0))]
    Fx = {next(iter(e - {x})) for e in Fb if x in e}; Fy = {next(iter(e - {y})) for e in Fb if y in e}
    D, M, h = max(d), sum(d), len(H0)
    excl = 2 * (D + 1) * D + D * (len(Fx) + len(Fy)) + 2 * h
    S0 = {G for G in Gs if y not in G[x]}; S1 = [G for G in Gs if y in G[x]]
    pre = {}
    for G in S1:
        nf = 0
        for a in range(len(d)):
            for b in G[a]:
                if frozenset((a, b)) in H0 or a == x or a in G[x] or b == y or b in G[y] or a in Fx or b in Fy: continue
                g = [set(s) for s in G]
                for p, q in ((x, y), (a, b)): g[p].discard(q); g[q].discard(p)
                for p, q in ((x, a), (y, b)): g[p].add(q); g[q].add(p)
                g = tuple(frozenset(s) for s in g)
                assert g in S0, (d, Fb, H0, x, y)                       # (i)
                assert (G, a, b) not in pre.get(g, set()); pre.setdefault(g, set()).add((G, a, b))
                nf += 1
        assert nf >= M - excl, (d, Fb, H0, x, y, nf, M - excl)          # (ii)
    assert all(len(s) <= d[x] * d[y] for s in pre.values())            # (iii)
    assert len(S1) * (M - excl) <= len(S0) * d[x] * d[y]
    return len(S1)

if __name__ == "__main__":
    random.seed(69)
    seqs = [[3] * 8, [2, 3, 3, 3, 3, 3, 3, 2], [3, 2, 2, 4, 4, 4, 4, 3], [2, 2, 2, 3, 3, 3, 3, 4, 4], [2] * 9, [3, 3, 3, 3, 3, 3, 2, 2, 2]]  # n=10 crashes r66b_brute.graphs (memory)
    nt = 0
    for d in seqs:
        n = len(d); pairs = list(itertools.combinations(range(n), 2))
        for _ in range(25):
            x, y = random.sample(range(n), 2)
            Fb = [e for e in random.sample(pairs, 3) if set(e) != {x, y}]
            H0 = [e for e in random.sample(pairs, random.randint(0, 2)) if set(e) != {x, y} and e not in Fb]
            if check(d, Fb, H0, x, y): nt += 1
        print("ok", d, flush=True)
    print("Lemma A' switching counts verified on", nt, "nonempty instances")

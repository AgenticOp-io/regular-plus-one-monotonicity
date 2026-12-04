"""r134: (G_Psi) diagnostics. Run: python -I v2/scripts/r134_gpsi.py  (<1 min)
Exact omega(S)=p(S)/(c_k prod_v (L)_{d_v}) for nu_L at small n; tests (a) cycle formula, (b) decoupling defect of disjoint pieces."""
import itertools, math
from fractions import Fraction as Fr
from collections import Counter

def regular_graphs(n, L):
    E = list(itertools.combinations(range(n), 2)); out = []
    last = {u: max(i for i, e in enumerate(E) if u in e) for u in range(n)}  # index of u's last edge
    def rec(i, deg, cur):
        if i == len(E): out.append(frozenset(cur)); return
        u, v = E[i]
        for take in (1, 0):
            if take and (deg[u] == L or deg[v] == L): continue
            if take: deg[u] += 1; deg[v] += 1; cur.append(E[i])
            if all(deg[w] == L for w in range(n) if last[w] == i) and                all(deg[w] + sum(1 for j in range(i + 1, len(E)) if w in E[j]) >= L for w in (u, v)):
                rec(i + 1, deg, cur)
            if take: deg[u] -= 1; deg[v] -= 1; cur.pop()
    rec(0, [0] * n, []); return out

def ck(N, k):
    r = Fr(1)
    for i in range(k): r /= (N - 1 - 2 * i)
    return r

def ff(L, d): return math.prod(range(L - d + 1, L + 1))

def omegas(n, L):
    G = regular_graphs(n, L); N = n * L
    assert len(G) == {(6, 2): 70, (8, 2): 3507, (6, 3): 70, (8, 3): 19355}[(n, L)], len(G)
    cnt = Counter()
    for F in G:
        es = sorted(F)
        for r in range(len(es) + 1):
            for S in itertools.combinations(es, r): cnt[frozenset(S)] += 1
    om = {}
    for S, c in cnt.items():
        deg = Counter(x for e in S for x in e)
        om[S] = Fr(c, len(G)) / (ck(N, len(S)) * math.prod(ff(L, d) for d in deg.values()))
    return om

def comps(S):
    S = list(S); out = []
    while S:
        comp = [S.pop()]; ch = True
        while ch:
            ch = False
            for e in S[:]:
                if set(e) & {x for f in comp for x in f}: comp.append(e); S.remove(e); ch = True
        out.append(frozenset(comp))
    return out

for n, L in [(6, 2), (8, 2), (6, 3)]:
    om = omegas(n, L); assert om[frozenset()] == 1
    print('n=%d L=%d' % (n, L))
    # (a) cycles
    for l in (3, 4, 5, 6):
        if l > n: continue
        S = frozenset(tuple(sorted((i, (i + 1) % l))) for i in range(l))
        if S in om and L >= 2: print('  cycle l=%d omega=%.4f  1+(-1)^l (L-1)^(1-l)=%.4f' % (l, float(om[S]), 1 + (-1) ** l * (L - 1.0) ** (1 - l)))
    # (b) matchings and decoupling defect: omega(M_k)/omega(M_1)^k, and pair defect over all 2-component sets
    for k in (1, 2, 3, 4):
        if 2 * k > n: break
        M = frozenset((2 * i, 2 * i + 1) for i in range(k))
        print('  matching k=%d omega=%.4f  omega/omega1^k=%.4f' % (k, float(om[M]), float(om[M] / om[frozenset([(0, 1)])] ** k)))
    worst = max((abs(float(om[S] / math.prod(om[c] for c in comps(S))) - 1), len(S)) for S in om if len(comps(S)) > 1)
    print('  max |omega(S)/prod omega(comp) - 1| over disconnected S = %.4f (|S|=%d)' % worst)
    conn = [S for S in om if len(comps(S)) == 1 and S]
    print('  omega range on connected S: [%.4f, %.4f]' % (min(map(float, (om[S] for S in conn))), max(map(float, (om[S] for S in conn)))))

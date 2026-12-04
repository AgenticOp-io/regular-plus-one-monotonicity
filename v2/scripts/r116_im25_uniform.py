"""r116: exact small-n illustration for the uniform containment ratio. Run: python -I v2/scripts/r116_im25_uniform.py
n=8, D=4: enumerate all labelled 4-regular graphs (19355 = # labelled cubic graphs on 8 vertices), compute for
perfect matchings F1,F2 the exact ratio R=P(F1uF2 in G)/(P(F1)P(F2)). Checks: P(F) is the same for all F (symmetry),
and R is determined by the isomorphism type of F1uF2 (not just T). Also the IM25 Thm 2.5 averaging fact:
for ANY symmetric matrix Delta with row l1-sums <= r, (1/n^2) sum|Delta_jk| <= r/n (pointwise in the host)."""
from fractions import Fraction as Fr
from itertools import combinations
import random
n, D = 8, 4
E = list(combinations(range(n), 2))
graphs = []
def rec(i, deg, cur):
    if i == len(E):
        if all(d == D for d in deg): graphs.append(frozenset(cur))
        return
    u, v = E[i]
    # prune: vertex u is finished after its last pair (u, n-1)
    for take in (0, 1):
        if take and (deg[u] >= D or deg[v] >= D): continue
        deg[u] += take; deg[v] += take
        ok = True
        if v == n - 1 and deg[u] != D: ok = False
        if ok:
            if take: cur.append(E[i])
            rec(i + 1, deg, cur)
            if take: cur.pop()
        deg[u] -= take; deg[v] -= take
rec(0, [0] * n, [])
assert len(graphs) == 19355, len(graphs)
def matchings(vs):
    if not vs: yield []; return
    a = vs[0]
    for b in vs[1:]:
        rest = [x for x in vs if x not in (a, b)]
        for m in matchings(rest): yield [(a, b)] + m
Ms = [frozenset(m) for m in matchings(list(range(n)))]
assert len(Ms) == 105
N = len(graphs)
cnt = lambda F: sum(1 for G in graphs if F <= G)
p = {M: Fr(cnt(M), N) for M in Ms}
assert len(set(p.values())) == 1
p1 = next(iter(p.values()))
def cyc(F1, F2):  # sorted cycle lengths of the union (common edges = 2-cycles)
    adj = {v: [] for v in range(n)}
    for a, b in list(F1) + list(F2): adj[a].append(b); adj[b].append(a)
    seen, out = set(), []
    for s in range(n):
        if s in seen: continue
        st, k = [s], 0
        seen.add(s)
        while st:
            x = st.pop(); k += 1
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        out.append(k)
    return tuple(sorted(out))
random.seed(1)
by = {}
for _ in range(60):
    F1, F2 = random.sample(Ms, 2) if random.random() < .9 else (Ms[0], Ms[0])
    by.setdefault(cyc(F1, F2), set()).add(Fr(cnt(F1 | F2), N) / p1**2 if F1 != F2 else None)
    if F1 == F2: by[cyc(F1, F2)].discard(None); by[cyc(F1, F2)].add(Fr(cnt(F1), N) / p1**2)
for k, v in sorted(by.items()):
    assert len(v) == 1, (k, v)  # R depends only on the cycle type of the union
    print("cycle type", k, "R =", float(next(iter(v))))
print("T-only is not enough: types sharing T=0 give", sorted({k for k in by if 2 not in k}))
# averaging fact (pointwise): random symmetric nonneg Delta with row sums <= r
for _ in range(200):
    m = 12; r = Fr(3)
    Dl = [[Fr(0)] * m for _ in range(m)]
    for _ in range(40):
        i, j = random.randrange(m), random.randrange(m)
        if i != j and sum(Dl[i]) < 1 and sum(Dl[j]) < 1: Dl[i][j] += Fr(1, 2); Dl[j][i] += Fr(1, 2)
    rs = max(sum(row) for row in Dl)
    assert sum(sum(row) for row in Dl) / m**2 <= rs / m
print("ok")

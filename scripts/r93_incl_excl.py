"""r93: exact inclusion-exclusion (digon) representation of g_H(x)=E_{F~nu_2} x^{|H cap F|} (L=2), checked vs enumeration.
Run: python -I scripts/r93_incl_excl.py   (asserts must pass)
  #D2 * g_H(x) = sum_{D partial matching of K_n} (-1)^{|D|} x^{2|D cap H|} S(H-V(D))^2,
  S(G) = sum_M x^{|M cap G|} over PMs of K_{V(G)} = sum_j (x-1)^j mu_j(G) (|V(G)|-2j-1)!!   (mu_j = # j-matchings of G)."""
from fractions import Fraction as Fr
from itertools import combinations

def pms_masks(n):
    idx = {}; c = 0
    for a in range(n):
        for b in range(a+1, n):
            idx[(a, b)] = c; c += 1
    out = []
    def rec(avail, m):
        if not avail: out.append(m); return
        a = avail[0]
        for b in avail[1:]: rec([v for v in avail if v != a and v != b], m | (1 << idx[(a, b)]))
    rec(list(range(n)), 0)
    return out, idx

def nu2(n):  # {union mask: #ordered disjoint pairs of PMs}
    P, idx = pms_masks(n); cnt = {}
    for a in P:
        for b in P:
            if a & b == 0: cnt[a | b] = cnt.get(a | b, 0) + 1
    return cnt, idx

def ctype(mask, idx):  # sorted component sizes of the graph; complete S_n-invariant of a 2-factor
    adj = {}
    for (a, b), i in idx.items():
        if mask >> i & 1: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    seen = set(); out = []
    for s0 in adj:
        if s0 in seen: continue
        st = [s0]; seen.add(s0); sz = 0
        while st:
            v = st.pop(); sz += 1
            for w in adj[v]:
                if w not in seen: seen.add(w); st.append(w)
        out.append(sz)
    return tuple(sorted(out))

def df(k): return 1 if k <= 0 else k * df(k - 2)

def mu(edges):  # matching numbers of a graph given as list of edges
    out = {}
    def rec(es, used, j):
        out[j] = out.get(j, 0) + 1
        for i, (a, b) in enumerate(es):
            if a not in used and b not in used: rec(es[i+1:], used | {a, b}, j + 1)
    rec(edges, frozenset(), 0); return out

def partial_matchings(V):
    V = list(V)
    if not V: yield []; return
    a, rest = V[0], V[1:]
    yield from partial_matchings(rest)
    for b in rest:
        for D in partial_matchings([v for v in rest if v != b]): yield [(a, b)] + D

def g_ie(n, Hedges, x):
    Hs = {tuple(sorted(e)) for e in Hedges}; num = 0; cnt0 = 0
    for D in partial_matchings(range(n)):
        U = {v for e in D for v in e}; k = len(D)
        G = [e for e in Hs if e[0] not in U and e[1] not in U]
        S = sum((x - 1)**j * c * df(n - 2*k - 2*j - 1) for j, c in mu(G).items())
        num += (-1)**k * x**(2 * sum(tuple(sorted(e)) in Hs for e in D)) * S**2
        cnt0 += (-1)**k * df(n - 2*k - 1)**2
    return Fr(num, cnt0), cnt0

for n in (6, 8):
    cnt, idx = nu2(n); inv = {i: e for e, i in idx.items()}; tot = sum(cnt.values())
    seen = set()
    for H in cnt:
        ct = ctype(H, idx)
        if ct in seen: continue
        seen.add(ct); Hedges = [inv[i] for i in range(len(inv)) if H >> i & 1]
        for x in (2, 3, 5):
            brute = Fr(sum(c * x**bin(H & F).count('1') for F, c in cnt.items()), tot)
            ie, n0 = g_ie(n, Hedges, x)
            assert ie == brute, (n, ct, x, ie, brute)
        assert n0 == tot  # #D2 by inclusion-exclusion
    print("n", n, "cycle types checked:", sorted(seen))
print("ok")

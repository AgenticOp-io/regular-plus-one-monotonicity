"""r113: exact check of the canonical peel law on K_6 (all fractions).

Canonical peel: X ~ G(6,p); G uniform d-factor of X; H uniform m-factor of X\\G;
output F = G u H.  Pairs (X,G) with N_d(X)=0 or N_m(X\\G)=0 are dropped and the
rest renormalised (the 'success' conditioning).  Run: python -I r113_config_split.py
"""
from fractions import Fraction as Fr
from itertools import combinations

n = 6
E = list(combinations(range(n), 2))
NE = len(E)


def deg_ok(mask, k):
    d = [0] * n
    for i, (a, b) in enumerate(E):
        if mask >> i & 1:
            d[a] += 1
            d[b] += 1
    return all(x == k for x in d)


reg = {k: [m for m in range(1 << NE) if deg_ok(m, k)] for k in range(1, 5)}
assert [len(reg[k]) for k in (1, 2, 3, 4)] == [15, 70, 70, 15]


def tv(P, Q):
    return sum(abs(P.get(k, 0) - Q.get(k, 0)) for k in set(P) | set(Q)) / 2


def canonical(d, m, p):
    L, Gm, tot = {}, {}, Fr(0)
    for X in range(1 << NE):
        w = p ** bin(X).count("1") * (1 - p) ** (NE - bin(X).count("1"))
        Gs = [g for g in reg[d] if g & X == g]
        if not Gs:
            continue
        for g in Gs:
            Hs = [h for h in reg[m] if h & (X & ~g) == h]
            for h in Hs:
                q = w / (len(Gs) * len(Hs))
                L[g | h] = L.get(g | h, 0) + q
                Gm[g] = Gm.get(g, 0) + q
                tot += q
    return {k: v / tot for k, v in L.items()}, {k: v / tot for k, v in Gm.items()}


def unif(D):
    return {g: Fr(1, len(reg[D])) for g in reg[D]}


rows = []
for d, m in [(1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 2)]:
    D = d + m
    for p in (Fr(1, 2), Fr(2, 3)):
        L, Gm = canonical(d, m, p)
        assert sum(L.values()) == 1 and all(bin(k).count("1") == 3 * D for k in L)
        tL, tG = tv(L, unif(D)), tv(Gm, unif(d))
        if D == 4:  # single S_n orbit and L is S_n-invariant, so TV must vanish
            assert tL == 0
        if D in (2, 3):  # two orbits: L is a nontrivial 2-point orbit weighting
            assert tL > 0
        rows.append((d, m, p, tL, tG))
        print(f"d={d} m={m} p={p}  TV(L,mu_D)={float(tL):.5f}  TV(G-marg,mu_d)={float(tG):.5f}")

# Orbit check of Prop zd-not-flat: Z_1 on 2-regular graphs is 2 (C6) / 0 (2C3).
c6 = sum(1 for g in reg[2] if sum(1 for h in reg[1] if h & g == h) == 2)
assert c6 == 60 and len(reg[2]) - c6 == 10
print("PASS")

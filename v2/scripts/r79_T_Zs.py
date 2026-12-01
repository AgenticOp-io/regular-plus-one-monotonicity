# r79: derivation of the tail suprema T, Zs (r68 sec 4) that does not use r74 (see v2/notes/r79_T_Zs.md).
# All checks are exact (Fraction). Does not import or reuse r74's argument (no e^(8/7), no ratio test on h).
from fractions import Fraction as Fr
from math import factorial

c = Fr(144, 100)                    # lambda = n b^2 = 1.44 D^2/n  (b = 1.2 D/n)
X = Fr(1, 30)                       # x = D/n <= 1/(10k) <= 1/30
def F(j, D, x):                     # (lambda^j/j!) * n^2/D, written in D and x = D/n
    return c**j * Fr(D)**(j + 1) * x**(j - 2) / factorial(j)

def pairs(j, kind):                 # admissible (d_v, D): d_v in [max(2,D-2), D], D >= 3
    dvs = [2*j - 2, 2*j - 1] if kind == "T" else [j]     # T: j = m = floor(d_v/2)+1;  Zs: j = d_v
    return [(dv, D) for dv in dvs if dv >= 2 for D in range(max(3, dv), dv + 3)]

# Step 1: j = 2 (x-free). T: m=2 <=> d_v in {2,3}; Zs: d_v = 2.
T  = max(F(2, D, X) for _, D in pairs(2, "T"))
Zs = max(F(2, D, X) for _, D in pairs(2, "Zs"))
assert F(2, 1, X) == Fr(10368, 10000)                    # 1.44^2/2 = 1.0368
assert T == Fr(1296, 10) and Zs == Fr(663552, 10000)     # 1.0368*5^3, 1.0368*4^3
assert Zs <= Fr(664, 10)                                 # r68 rounds Zs up to 66.4
for D in range(3, 6):                                    # j=2 value really does not depend on x
    assert F(2, D, X) == F(2, D, Fr(1, 10**6))

# Step 2: j = 3..7, exact finite enumeration at x = 1/30 (F increasing in x since j-2 >= 1).
J = 7
fin = {kind: max(F(j, D, X) for j in range(3, J + 1) for _, D in pairs(j, kind)) for kind in ("T", "Zs")}
assert fin["T"] < 40 and fin["Zs"] < 40

# Step 3: j >= 8. F <= 900 D (0.048 D)^j / j!, D <= 2j+1 <= 3j, j^j/j! <= e^j < 3^j:
#   F <= 2700 j (0.144 e)^j < g(j) := 2700 j (0.432)^j, and g(j+1)/g(j) = 0.432 (j+1)/j <= 0.432*9/8 < 1.
assert c / 30 == Fr(48, 1000) and 3 * Fr(48, 1000) * 3 == Fr(432, 1000)
e_terms = sum(Fr(1, factorial(i)) for i in range(0, 30))  # e < 3: 1/i! <= 2^(1-i), so e <= 1 + 2 = 3
assert all(Fr(1, factorial(i)) <= Fr(1, 2**(i - 1)) for i in range(1, 60)) and e_terms < 3
g = lambda j: 2700 * j * Fr(432, 1000)**j
assert g(J + 1) < 40 and Fr(432, 1000) * Fr(J + 2, J + 1) < 1
for j in range(J + 1, 200):                              # sanity only: the chain of bounds, exactly
    assert j**j <= 3**j * factorial(j)                   # j^j/j! <= 3^j
    for kind in ("T", "Zs"):
        assert max(F(j, D, X) for _, D in pairs(j, kind)) < g(j) <= g(J + 1)

# Step 4: sanity scan, exact, over actual (n, D, d_v) with k = 3 (not part of the proof).
for n in (3900, 9000):
    for D in range(3, n // 30 + 1):
        x = Fr(D, n)
        for dv in range(max(2, D - 2), D + 1):
            assert F(dv // 2 + 1, D, x) <= T and F(dv, D, x) <= Zs
    assert F(2, 5, Fr(5, n)) == T and F(2, 4, Fr(4, n)) == Zs   # attained in R

print("T =", float(T), "Zs =", float(Zs), "| max j=3..7: T", float(fin["T"]), "Zs", float(fin["Zs"]),
      "| g(8) =", float(g(J + 1)), "| PASS")

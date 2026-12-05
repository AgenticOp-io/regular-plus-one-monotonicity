# r235: exact second factorial cumulant of T=|F1 cap F2| under nu_L x nu_L, and the O(L^4/n^2) remainder.
# Usage: python -I v2/scripts/r235_peel_kappa2.py   (exact Fractions; asserts are the check)
from fractions import Fraction as Fr

def kappa2_exact(n, L):
    # E[(T)_2] - (ET)^2 from P(e,f in F) for adjacent / disjoint ordered pairs of edges (S_n-invariance)
    E = Fr(n * L, 2)                      # |F| = nL/2
    nL = Fr(n * L)
    p_adj = Fr(L * (L - 1), (n - 1) * (n - 2))
    N_dis = E * (E - 1) - nL * (L - 1)    # sum over ordered disjoint pairs in F of 1 (deterministic)
    p_dis = 4 * N_dis / (n * (n - 1) * (n - 2) * (n - 3))
    k1 = Fr(n * L * L, 2 * (n - 1))
    return nL * (L - 1) * p_adj + N_dis * p_dis - k1 * k1

def remainder_closed(n, L):
    # R = kappa2 + (L^3 - L^2)/n, closed form from sympy (r235_expand)
    return Fr(L * L * (L * L * n * n - 8 * L * n * n + 14 * L * n - 6 * L + 8 * n * n - 14 * n + 6),
                2 * n * (n - 3) * (n - 1) ** 2)

for n in range(6, 300, 2):
    for L in range(1, n):
        k = kappa2_exact(n, L)
        R = k + Fr(L ** 3 - L * L, n)
        assert R == remainder_closed(n, L), (n, L)
        assert abs(R) <= 228 * Fr(L ** 4, n * n), (n, L)   # hand bound in the proof
print("closed form == exact formula on grid; |R| <= 228 L^4/n^2 on grid")

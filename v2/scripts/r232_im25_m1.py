# r232: exact checks of the m=1 reduction of hyp:mllt to IM25 Thm 1.2 (host G=K_n, d=L*1, beta constant).
# Assertions only; the cumulant constant c_1 is NOT computed here (see v2/notes/r232.md).
from fractions import Fraction as F
from math import comb
import random

def det(M):
    M = [row[:] for row in M]; n = len(M); d = F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return F(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n): M[r][c] -= f * M[i][c]
    return d

for n in range(4, 10):
    # nA = (n-2)I + J is the matrix of sum_{j<k}(th_j+th_k)^2 = n th^T A th  (IM25 quadratic form, c_2=-Lambda/2)
    Q = [[F((n - 2) if i == j else 0) + 1 for j in range(n)] for i in range(n)]
    A = [[x / n for x in row] for row in Q]
    for _ in range(3):
        th = [F(random.randint(-9, 9)) for _ in range(n)]
        lhs = sum((th[j] + th[k]) ** 2 for j in range(n) for k in range(j + 1, n))
        rhs = sum(th[i] * A[i][j] * th[j] for i in range(n) for j in range(n)) * n
        assert lhs == rhs, (n, lhs, rhs)
    # |A| n^n = det(Q_n) = (n-2)^{n-1}(2n-2), so (2 pi Lambda n)^{n/2}|A|^{1/2} = (2 pi Lambda)^{n/2} det(Q_n)^{1/2}
    assert det(Q) == F(n - 2) ** (n - 1) * (2 * n - 2), n
    assert det(A) * F(n) ** n == det(Q), n
    # M = exp(binom(n,2) H(lam)) rational part: n*L/2 = lam*binom(n,2) when L = lam*(n-1)
    for lam in (F(1, 3), F(2, 5), F(1, 2)):
        L = lam * (n - 1)
        assert F(n) * L / 2 == lam * comb(n, 2), (n, lam)
print("r232_im25_m1.py: all assertions passed")

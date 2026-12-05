# r237: exact algebra for the claimed pairing-model prefactor and f_1(k).
# Prefactor n^{(k)}(D(D-1))^k / (2k prod_{i<k}(nD-2i-1)) relative to (D-1)^k/(2k):
# with u=1/n, it equals prod_{i<k}(1-i u)/prod_{i<k}(1-(2i+1)u/D).
# Its u-coefficient is -sum i + sum (2i+1)/D, by first-order expansion.
from fractions import Fraction as F
def first_order(k, D):
    return -sum(F(i) for i in range(k)) + sum(F(2*i+1, 1)/D for i in range(k))
def f1_claim(k, D):
    return F(k*(D*(5-k)+2*k-8), 2*D)
for D in [F(3), F(4), F(5), F(7)]:
    for k in range(3, 10):
        pre = first_order(k, D)
        assert pre == -F(k*(k-1), 2) + F(k*k)/D, (k, D)
        assert pre + F(2*k)*(D-2)/D == f1_claim(k, D), (k, D)
    assert f1_claim(3, D) == 3 - 3/D
    assert f1_claim(4, D) == 2
print("prefactor and decomposition identities hold (exact Fractions, D in {3,4,5,7}, k=3..9)")

"""r73: machine check of the arithmetic in r68_verified sec 5 (product) and r69 (tail constants).

Checks (exact rationals or float with margin):
 1. b_j sums to k(2D+k-4)  and  f1 = k(2D+k-4)/D - k(k-1)/2 = k(D(5-k)+2k-8)/(2D).
 2. Collected constants: the bracket in sec 5 is <= the stated (0.36k^4+9.6k^3+365k^2+1.4e4 kD)/n^2.
 3. Algebraic remainder: eps_alg = prod(1+beta_j)*(n)_k/n^k - 1 - f1/n, compared with the
    bracket the paper claims covers it. The cross term -Sigma*k(k-1)/(2n) is tested explicitly.
 4. Tail suprema of r69: 1.0368*125, 1.0368*64 and h(j) decreasing for j>=3.
Run: python -I v2/scripts/r73_constants_check.py
"""
from fractions import Fraction as Fr
import math


def bj(k, D):
    b = [D, 2 * D]
    b += [2 * D + 2 * j - 5 for j in range(3, k)]
    b += [3 * D + 2 * k - 9]
    return b


def check_sums():
    for k in range(3, 60):
        for D in range(3, 200):
            b = bj(k, D)
            assert sum(b) == k * (2 * D + k - 4), (k, D)
            f1 = Fr(k * (2 * D + k - 4), D) - Fr(k * (k - 1), 2)
            assert f1 == Fr(k * (D * (5 - k) + 2 * k - 8), 2 * D), (k, D)
    print("1. b_j sum and f1 closed form: OK")


def eps_alg(n, D, k):
    """Exact algebraic part: prod(1+beta_j)*(n)_k/n^k - 1 - f1/n, beta_j=b_j/(nD)."""
    prod = Fr(1)
    for b in bj(k, D):
        prod *= 1 + Fr(b, n * D)
    ff = Fr(1)
    for i in range(k):
        ff *= Fr(n - i, n)
    f1 = Fr(k * (2 * D + k - 4), D) - Fr(k * (k - 1), 2)
    return prod * ff - 1 - f1 / n


def check_algebra():
    worst = {}
    for k in (3, 4, 5, 8, 12):
        for D in (3, 4, 5, 10, 50, 500):
            for n in (10 ** 5, 10 ** 6, 10 ** 8):
                if D > n / (10 * k):
                    continue
                e = float(eps_alg(n, D, k)) * n * n
                # the paper's algebraic bracket (theta part excluded)
                paper = k ** 4 / 8 + 0.52 * k * k * (2 + k / 3) ** 2 + 0.52 * k ** 3 * (2 + k / 3)
                # the cross term -Sigma*k(k-1)/(2n) that sec 5 leaves out; bounded by n^2 * this
                cross = (2 * k + k * k / 3) * k * (k - 1) / 2
                corrected = paper + cross
                worst[k] = max(worst.get(k, -1e300), abs(e) / corrected)
                assert abs(e) <= corrected + 1e-9, (k, D, n, e, corrected)
                assert corrected <= 0.53 * k ** 4 + 10.5 * k ** 3 + 1e-9 * k ** 4 or k < 4, k
    print("   corrected k-only bracket <= 0.53k^4+10.5k^3 (k>=4): OK")
    print("2/3. algebra vs paper bracket, worst ratio |n^2 eps_alg|/bracket per k:")
    for k, r in sorted(worst.items()):
        print(f"   k={k}: {r:.3f}")


def check_constants_collect():
    # Check the final collection in sec 5 numerically: 1.1*k*(7.1k^2+327k+c_D D) and the rest
    cD = 1270 + 8.6 * 66.4 + 84 * 129.6
    for k in range(3, 400):
        lhs = k ** 4 / 8 + 0.52 * k * k * (2 + k / 3) ** 2 + 0.52 * k ** 3 * (2 + k / 3) + 1.1 * k * 7.1 * k * k + 1.1 * k * 327 * k
        rhs = 0.36 * k ** 4 + 9.6 * k ** 3 + 365 * k * k
        assert lhs <= rhs + 1e-6 * k ** 4, (k, lhs, rhs)
    print(f"   collection of k-only terms <= 0.36k^4+9.6k^3+365k^2: OK; c_D={cD:.1f} (1.1*c_D={1.1*cD:.0f} <= 1.4e4)")


def check_tails():
    assert abs(1.0368 * 125 - 129.6) < 0.05 and abs(1.0368 * 64 - 66.355) < 0.01
    # h(j)=900(2j+1)(0.048(2j+1))^j/j!, must decrease (ratio < 0.34) for j>=3
    lh = lambda j: math.log(900 * (2 * j + 1)) + j * math.log(0.048 * (2 * j + 1)) - math.lgamma(j + 1)
    for j in range(3, 200):
        assert math.exp(lh(j + 1) - lh(j)) < 0.34, j
    print(f"4. tail constants: 129.6, 66.355 consistent; h(3)={math.exp(lh(3)):.1f} (<40); ratio<0.34 for j<200: OK")


if __name__ == "__main__":
    check_sums()
    check_constants_collect()
    check_algebra()
    check_tails()

# r74: checks the analytic proof of notes/r74_tail_constants.md (tail suprema T, Zs of r68 sec 4).
# Part 1 (exact rationals) checks every numeric inequality the proof uses. Part 2 is only a numeric sanity scan.
from fractions import Fraction as Fr
import math

c = Fr(144, 100)                       # lambda = c D^2/n
F2 = c**2 / 2                          # j = 2 coefficient: F = F2 * D^3
assert F2 == Fr(10368, 10000)
T, Zs = F2 * 5**3, F2 * 4**3           # D <= 5 (T, m=2), D <= 4 (Zs, d_v=2)
assert T == Fr(1296, 10) and Zs == Fr(663552, 10000) and Zs <= Fr(664, 10)
h = lambda j: 900 * (2*j + 1) * (c / 30 * (2*j + 1))**j / math.factorial(j)
assert h(3) < 40 < Zs                  # j >= 3 terms are dominated
# ratio h(j+1)/h(j) = (c/30)(2j+3)/(j+1) * (1+2/(2j+1))^(j+1) <= (c/30)(9/4) * e^(8/7) for j >= 3
e_up = Fr(27183, 10000)                # e < 2.7183
assert Fr(32, 10)**7 > e_up**8         # => e^(8/7) < 3.2
assert c / 30 * Fr(9, 4) * Fr(32, 10) < 1
for j in range(3, 400):                # exact ratio, also the two monotonicity facts used
    assert h(j + 1) < h(j)
    assert Fr(2*j + 3, j + 1) <= Fr(9, 4) and Fr(2*(j + 1), 2*j + 1) <= Fr(8, 7)
print("exact: T =", float(T), " Zs =", float(Zs), " h(3) =", float(h(3)), " PASS")

# Part 2: brute force sup over the regime R of r68 (D <= n/(10k), k >= 3 => D <= n/30), n >= 100k^2+1000k.
def lt(l, m): return m * math.log(l) - math.lgamma(m + 1)
worst_T = worst_Z = 0.0
for n in [3300, 4000, 5011, 12345, 10**5, 7 * 10**5, 10**7]:
    for D in range(3, n // 30 + 1):
        lam, s = 1.44 * D * D / n, 2 * math.log(n) - math.log(D)
        for dv in range(max(2, D - 2), D + 1):
            worst_T = max(worst_T, math.exp(lt(lam, dv // 2 + 1) + s))
            worst_Z = max(worst_Z, math.exp(lt(lam, dv) + s))
assert worst_T <= float(T) * (1 + 1e-12) and worst_Z <= float(Zs) * (1 + 1e-12)
print("scan: sup T-term =", worst_T, " sup Zs-term =", worst_Z, " PASS")

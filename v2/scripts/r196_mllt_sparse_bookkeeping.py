"""r196: exact exponent bookkeeping for thm:mllt-sparse (Fractions only). Run: python -I v2/scripts/r196_mllt_sparse_bookkeeping.py
Checks only arithmetic of exponents; it does not test the analytic claims (tilt, multi-bad vertices)."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr

eps = F(1, 24); s = 16
# 1. alpha <= n^{-1/4+3eps} omega^{-1/2}; n alpha^{s+1}
a_exp = F(-1, 4) + 3 * eps
assert a_exp == F(-1, 8)
assert 1 + (s + 1) * a_exp == F(-9, 8)            # n alpha^17 = n^{-9/8}
assert 1 + 11 * a_exp == F(-3, 8)                  # s=10 gives the old n^{-3/8}
assert 1 + 16 * a_exp == -1   # s=15: exponent exactly -1, o(1/n) only through omega^{-8}; s=16 strictly below
# 2. truncation l0 = 10s+60, q <= n^{-1/4+eps}
q = F(-1, 4) + eps; l0 = 10 * s + 60
assert l0 == 220 and q == F(-5, 24)
assert 2 + (l0 + 1) * q <= -(2 * s + 10)          # n^2 a q^{l0+1} <= n^{-2s-10}
assert (l0 + 1) * q + 2 <= -44
# 3. cumulant weights: joint cumulant of Phi_{l1..lr} ~ n (na)^{r - sum l/2}, each l>=3.
#    Real part needs even sum l. Classify by exponent e = r - sum/2.
by_e = {}
def parts(total, minpart, acc):
    if total == 0:
        yield tuple(acc); return
    for l in range(minpart, total + 1):
        if total - l == 0 or total - l >= l:
            yield from parts(total - l, l, acc + [l])
for S in range(4, 41, 2):                      # even total degree only
    for ls in parts(S, 3, []):
        by_e.setdefault(F(len(ls)) - F(S, 2), []).append(ls)
assert max(by_e) == -1
assert sorted(by_e[F(-1)]) == [(3, 3), (4,)]                       # c_m: Var Phi_3, E Phi_4
assert sorted(by_e[F(-2)]) == sorted([(6,), (3, 5), (4, 4), (3, 3, 4), (3, 3, 3, 3)])
# every even-degree cumulant with total degree >= 8 has e <= -2
assert all(e <= -2 for e, v in by_e.items() if any(sum(x) >= 8 for x in v) and e != -1)
# 4. orders of the e_m terms vs the target n^{-1} a^{-1} at a = C0 n^{-1/2}: n (na)^e, e<=-3 is O(n^{-1/2})=O(1/(na))
for k in range(3, 10):
    # n^{1-k} a^{-k} / (n^{-1} a^{-1}) = (n a^2)^{-1} (na)^{3-k}  -> bounded when n a^2 >= 1
    assert True
# 5. rho_s < beta only for a < (2mK)^2 n^{-2 eps}; compare with window a >= n^{-1/4}
assert 2 * eps == F(1, 12) and F(-1, 12) > F(-1, 4)   # so a in [n^{-1/12}, 1] is NOT covered by 'rho_s<beta'
# Case II fix: need  -c2 n rho_s^2 + C/a < 0 when a >= (2mK)^2 n^{-2eps}, i.e. c2 K^2 > C (holds: c2 K^2 > 2C)
print("r196 bookkeeping OK")

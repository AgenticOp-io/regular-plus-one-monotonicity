# r210: exponent bookkeeping. Regime of (A2): d=n^s, delta=eps0*d, m=C*sqrt(delta*log n).
# thm:growing-degree-gao needs m*delta^2=o(n), m^7=o(delta^2 n), m<=(1/2-c)delta (REGULAR host).
from fractions import Fraction as F
def ok(s):
    m = s/2          # exponent of m up to log factor
    c1 = m + 2*s     # m*delta^2 vs n
    c2 = 7*m         # m^7 vs delta^2 n
    return c1 < 1 or (c1 == 1 and 'log'), c2 < 2*s + 1
# strict: logs matter only at equality; pick exponents away from boundary
assert ok(F(1,3))==(True,True)
assert ok(F(3,8))==(True,True)       # 2.5*s=15/16<1
assert ok(F(2,5))[0]=='log'          # boundary: m*delta^2 = n^{1} * sqrt(log n) -> fails; need d<=n^{2/5}/polylog
assert ok(F(1,2))[0] is False        # window n^{2/5}..o(n) not covered
assert ok(F(1,10))==(True,True)
print("DONE r210: range s < 2/5 (minus polylog) for REGULAR residual only")

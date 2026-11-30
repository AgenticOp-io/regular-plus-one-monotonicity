"""r76: exact kD coefficient of thm:kcycle-r68 = 1.1*c_D, c_D = 1270 + 8.6 Zs + 84 T (Fractions only)."""
from fractions import Fraction as F
T = F(10368, 10000) * 125; Zs = F(10368, 10000) * 64
assert (T, Zs) == (F(1296, 10), F(663552, 10000))
c = lambda z: F(11, 10) * (1270 + F(86, 10) * z + 84 * T)
print("exact 1.1c_D =", float(c(Zs)), "; Zs=66.4:", float(c(F(664, 10))))
assert c(Zs) == F(13999760192, 10**6) and c(Zs) < 14000 < c(F(664, 10))   # 1.4e4 true only with exact Zs
assert c(F(664, 10)) < 14100 and c(F(664, 10)) < 14100 - 99            # stated 1.41e4 has headroom >=99

# r238b: exact check of the constant chain behind |Phi'|, |Phi''|, |R3| in main.tex.
# Input (assumed, NOT proved here): cluster bound b_k(t) = (m/Delta) rho^k / k^2,
# rho = e*Delta*omega*t, m <= n*Lam/2, Delta = 2*Lam-1 <= 2*Lam, |w_e| <= omega, t <= 2/n.
# Everything below is exact rational arithmetic with rational upper bounds for e.
from fractions import Fraction as F

E = F(271829, 100000)          # e < 2.71829 (rational upper bound)
assert E > F(271828182845904, 100000000000000)
RHO0 = F(45, 1000)              # claimed rho0 <= 0.045

# (1) rho <= 4 e omega / sqrt(n) for Lam <= sqrt n, n >= 6e4 omega^2 : sqrt(n) >= 244.9 omega
sqrt_n_over_omega = F(2449, 10)
assert 4 * E / sqrt_n_over_omega <= RHO0

# (2) Phi' coefficient: k=1 term uses |c_1| <= m omega; k>=2 uses sum_{k>=2} rho^k/k <= (rho^2/2)/(1-rho)
#     so |Phi'| <= m omega (1 + e rho/(2(1-rho))), and with m <= n Lam/2 this is g1 n Lam, g1 = omega/2 *(...)
g1 = F(1, 2) * (1 + E * RHO0 / (2 * (1 - RHO0)))
assert g1 <= F(535, 1000)       # paper's 0.535

# (3) Phi'' coefficient: sum_{k>=2} (k-1)rho^k/k <= rho^2/(1-rho); |Phi''| <= e^2 m Delta omega^2/(1-rho)
#     with m Delta <= n Lam^2 (Delta <= 2 Lam, m <= n Lam/2):  g0 = e^2 omega^2/(1-rho0)
g0 = E * E / (1 - RHO0)
assert g0 <= F(777, 100)        # paper's 7.77

# (4) R3 tail: sum_{k>=3} rho^k/k^2 <= rho^3/(9(1-rho)) (since k^2 >= 9). With
#     (m/Delta) rho^3 <= 2 e^3 n Lam^3 omega^3 t^3 and t <= 2/n:  |R3| <= (16 e^3/9) omega^3 Lam^3/(n^2(1-rho0))
c_R3 = F(16, 9) * E ** 3 / (1 - RHO0)
assert c_R3 <= F(714, 10)       # paper's 71.4 is a valid (looser) upper bound

# Sanity: the k^2>=9 step used in (4) for a few k
for k in range(3, 20):
    assert F(1, k * k) <= F(1, 9)
print("r238b constants OK: g1<=%.4f  g0<=%.4f  R3 coeff<=%.4f (paper 71.4)"
      % (float(g1), float(g0), float(c_R3)))

"""r133b: referee check of r129's constants at moderate n. Run: python -I v2/scripts/r133b_check.py (imports r129b, which re-runs its own asserts; ~15 min total).
Exact Fractions: sup of |kappa_3| n^2/L^4 over 0<=E#K3<=dmax and of |kappa_4| n^3/L^5 over that times |8E#C4-L^4|<=6L^3,
for even n in {400, 900, 2500, 10000}, every integer 1<=L<=sqrt(n)/3. kappa_3 is quadratic in delta, kappa_4 quadratic in (delta,Q):
the grid below includes the endpoints; a dense 41x41 grid is a sanity check of the sympy certificate, not a proof."""
import os, sys, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r129b_switch as r129

G = 40
worst3 = worst4 = 0
for n in (400, 900, 2500, 10000):
    for L in range(1, math.isqrt(n) // 3 + 1):
        dmax = Fr(n * (n - 2) * L * (L - 1) * (L - 2), 6 * (n - 2 * L + 1) ** 2)
        r3 = r4 = 0
        for i in range(G + 1):
            d = dmax * i / G
            k3, _ = r129.kappas(Fr(n), Fr(L), d, Fr(L ** 4, 8))
            r3 = max(r3, abs(k3) * n ** 2 / L ** 4)
            if n >= 900:
                for j in range(G + 1):
                    Q = Fr(L ** 4 - 6 * L ** 3 + 12 * L ** 3 * j // G, 8)
                    _, k4 = r129.kappas(Fr(n), Fr(L), d, Q)
                    r4 = max(r4, abs(k4) * n ** 3 / L ** 5)
        worst3, worst4 = max(worst3, r3), max(worst4, r4)
        assert r3 <= 30 and r4 <= 600, (n, L, float(r3), float(r4))
    print(f"n={n}: sup |kappa3| n^2/L^4 = {float(worst3):.3f} (<=30), sup |kappa4| n^3/L^5 = {float(worst4):.3f} (<=600) so far")
print("r133b box check passed")

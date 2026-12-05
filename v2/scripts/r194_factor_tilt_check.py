"""r194: sanity check of lem:factor-tilt (main.tex).

Claim: for the pair law pi_m (m = 2, 3; coordinates (1_G, 1_F1[, 1_F2])),
a <= 1/60, real factor angles xi_F of any size and complex y with |y|_inf <= rho = 1/5,
    chi(xi + y) = chi(xi) chi(y) exp(Psi_xi(y)),  |Psi_xi(y)| <= 33 a |y|_inf / rho,
where xi = (0, xi_F).  Also |chi(xi)| <= exp(-(2 c^3/pi^2) a sum_i ||xi_Fi||^2).
The lemma is proved analytically in main.tex; this script only spot-checks the
constants at random points (floating point, so it is a check, not a proof).
Run: python -I v2/scripts/r194_factor_tilt_check.py
"""
import cmath
import math
import random


def states(m, a, lam):
    # (state, probability); maximum-entropy law of lem:two-factor-identities
    if m == 2:
        return [((0, 0), 1 - lam), ((1, 0), lam - a), ((1, 1), a)]
    p11 = a * a / lam
    return [((0, 0, 0), 1 - lam), ((1, 0, 0), lam - 2 * a + p11),
            ((1, 1, 0), a - p11), ((1, 0, 1), a - p11), ((1, 1, 1), p11)]


def chi(law, u):
    return sum(p * cmath.exp(1j * sum(ui * si for ui, si in zip(u, s))) for s, p in law)


def dist2pi(x):
    x = math.fmod(abs(x), 2 * math.pi)
    return min(x, 2 * math.pi - x)


def main():
    rng = random.Random(194)
    rho = 0.2
    worst = 0.0
    for m in (2, 3):
        for lam in (0.3, 0.5, 0.7):
            c = min(lam, 1 - lam) / 2  # some c with lam - a >= c, 1 - lam >= c
            for a in (1 / 60, 1 / 200, 1 / 2000):
                law = states(m, a, lam)
                assert abs(sum(p for _, p in law) - 1) < 1e-12
                assert min(p for _, p in law) > 0
                for _ in range(400):
                    xiF = [rng.uniform(-math.pi, math.pi) for _ in range(m - 1)]
                    xi = [0.0] + xiF
                    r = rho * rng.random()
                    y = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(m)]
                    s = max(abs(t) for t in y)
                    y = [t * r / s for t in y]
                    ynorm = max(abs(t) for t in y)
                    lhs = chi(law, [x + t for x, t in zip(xi, y)])
                    cx, cy = chi(law, xi), chi(law, y)
                    psi = cmath.log(lhs / (cx * cy))  # principal branch; |psi| small
                    bound = 33 * a * ynorm / rho
                    assert abs(psi) <= bound + 1e-12, (m, lam, a, psi, bound)
                    worst = max(worst, abs(psi) / bound)
                    decay = math.exp(-(2 * c ** 3 / math.pi ** 2) * a * sum(dist2pi(t) ** 2 for t in xiF))
                    assert abs(cx) <= decay + 1e-12, (m, lam, a, abs(cx), decay)
    print("lem:factor-tilt spot check passed; max |Psi|/bound =", round(worst, 4))


if __name__ == "__main__":
    main()

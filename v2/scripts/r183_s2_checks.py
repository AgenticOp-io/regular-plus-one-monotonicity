# r183: numeric checks for the S2 below-sqrt statements (thm:linear-below-sqrt, thm:half-below-sqrt).
# (1) prop:origin-linear with eta(x) = -x log x - (1-x) log(1-x): n^2 * residual stays bounded.
# (2) thm:half-below-sqrt exponent: n * F(n) -> L(L-1)/2.
# (3) thm:linear-below-sqrt exponent (z includes exp(c_k)): n * G(n) -> L(a-1)(L(a-1)+a)/(2a^2).
# Run: python -I v2/scripts/r183_s2_checks.py
import mpmath as mp

mp.mp.dps = 80


def eta(x):
    return -x * mp.log(x) - (1 - x) * mp.log(1 - x)


def origin_residual_scaled(n, a_frac, L, k):
    n = mp.mpf(n)
    D = mp.floor(a_frac * n)
    if (D * n) % 2:
        D -= 1
    a = D / n
    lam = (D - 1) / (n - 2)
    E0 = n * (n - 1) / 2
    m0 = D * n / 2
    s = L * n / 2

    def f(e):
        return (E0 - e) * eta((m0 - e) / (E0 - e))

    lhs = f(2 * s - k) + f(0) - 2 * f(s)
    rhs = (k * mp.log(1 / lam) - (L**2 / mp.mpf(2)) * (1 / lam - 1)
           + L**2 * (a - 1) * (L * a + L + a - 1) / (2 * a**2 * n)
           - (2 * L - 1) * (a - 1) * k / (a * n))
    return (lhs - rhs) * n**2


def half_F(n, L):
    n = mp.mpf(n)
    L = mp.mpf(L)
    p = L / (n - 1)
    z = 2 * mp.exp((2 * L - 1) / n)
    u = p * (z - 1)
    alpha = u / (1 + u)
    s = L * n / 2
    m = s * alpha
    mu = n * L * (L - 1) / 2 * alpha**2
    return (L * n / 2 * mp.log(1 - p + p * z) - L**2 / 2 - L**2 * (3 * L - 1) / (2 * n)
            + m * (m - 1) / (L * n) - mu / L)


def linear_G(n, L, a):
    n = mp.mpf(n)
    L = mp.mpf(L)
    D = a * n
    lam = (D - 1) / (n - 2)
    z = (1 / lam) * mp.exp(-(2 * L - 1) * (a - 1) / (a * n))
    p = L / (n - 1)
    u = p * (z - 1)
    alpha = u / (1 + u)
    s = L * n / 2
    m = s * alpha
    mu = n * L * (L - 1) / 2 * alpha**2
    return (L * n / 2 * mp.log(1 - p + p * z) - L**2 / 2 * (1 / lam - 1)
            + L**2 * (a - 1) * (L * a + L + a - 1) / (2 * a**2 * n)
            + m * (m - 1) / (L * n) - mu / L)


if __name__ == "__main__":
    # (1) n^2 * residual converges (differences between n=1e5 and 1e6 are tiny)
    for k in (0, 2):
        r5 = origin_residual_scaled(10**5, mp.mpf("0.4"), 3, k)
        r6 = origin_residual_scaled(10**6, mp.mpf("0.4"), 3, k)
        assert abs(r6 - r5) < 1e-3 * abs(r6) + 0.1, (k, r5, r6)
        print("origin k=%d: n^2*res n=1e5 %.6f, n=1e6 %.6f" % (k, float(r5), float(r6)))

    # (2) half-degree exponent
    for L in (2, 3, 5):
        n = 10**8
        got = n * half_F(n, L)
        assert abs(got - L * (L - 1) / mp.mpf(2)) < 1e-5, (L, got)
        print("half L=%d: n*F = %.8f (claim %d)" % (L, float(got), L * (L - 1) // 2))

    # (3) linear-host exponent
    for a in (mp.mpf(1) / 3, mp.mpf("0.4"), mp.mpf(1) / 2):
        for L in (2, 4):
            n = 10**8
            got = n * linear_G(n, L, a)
            claim = L * (a - 1) * (L * (a - 1) + a) / (2 * a**2)
            assert abs(got - claim) < 1e-4 * (1 + abs(claim)), (a, L, got, claim)
            print("linear a=%.4f L=%d: n*G = %.6f (claim %.6f)" % (float(a), L, float(got), float(claim)))
    print("r183 checks passed")

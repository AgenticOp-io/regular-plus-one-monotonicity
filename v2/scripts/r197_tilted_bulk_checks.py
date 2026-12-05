"""r197: exact checks for the signed tilted-bulk step of thm:mllt-sparse (Step 6).
Run: python -I v2/scripts/r197_tilted_bulk_checks.py
1. Whitening algebra (sympy, exact algebraic numbers): Q^{+-1/2}, the y-coordinates, and the
   covariances of the bulk vertex variables when the bad set S is pinned, against the full ones.
2. The derivative-count inequality used for Dhat_t(g_S) (exact Fractions, all index tuples).
3. Exponent bookkeeping (Fractions): every quantity claimed o(1) is a sum of monomials n^p a^q
   that tends to 0 uniformly for a in [omega n^{-1/2}, 1], omega -> infinity.
Nothing here replaces the analytic argument; it checks the algebra and the arithmetic it uses."""
from fractions import Fraction as Fr
from itertools import product
import random
import sympy as sp

# ---------- 1. whitening and pinned covariances ----------
for n, y in [(6, 1), (7, 2), (9, 3), (10, 4)]:
    I, J = sp.eye(n), sp.ones(n, n)
    Q = (n - 2) * I + J
    bm = sp.sqrt(sp.Rational(n - 2, 2 * n - 2)) - 1          # beta_-
    bp = sp.sqrt(sp.Rational(2 * n - 2, n - 2)) - 1          # beta_+
    Qmh = (I + bm * J / n) / sp.sqrt(n - 2)                    # Q^{-1/2}
    Qh = sp.sqrt(n - 2) * (I + bp * J / n)                     # Q^{1/2}
    assert sp.simplify(Qmh * Qmh * Q - I) == sp.zeros(n, n)
    assert sp.simplify(Qh * Qmh - I) == sp.zeros(n, n)
    assert abs(bm) <= 1 and abs(bp) <= 1
    # x = Q^{1/2} Theta  (one colour): x_j = sqrt(n-2)(Theta_j + beta_+ mean(Theta))  -- the y-coordinates
    S = list(range(y)); V = list(range(y, n))
    M = Qmh[:, V]                                              # Theta = Qmh x with x_S pinned
    Cpin = sp.simplify(M * M.T)                                # covariance of all n vertex variables, pinned model
    Cfull = sp.simplify(Qmh * Qmh.T)                           # = Q^{-1}
    assert sp.simplify(Cfull - Q.inv()) == sp.zeros(n, n)
    D = sp.simplify(Cpin - Cfull)
    # bulk-bulk difference is exactly -beta_-^2 y /(n^2 (n-2)) on every entry
    for i in V:
        for j in V:
            assert sp.simplify(D[i, j] + bm**2 * y / (n**2 * (n - 2))) == 0
    # pinned: bulk diagonal ~ 1/n, every off-diagonal or S-involving entry <= 4/n^2 in absolute value
    for i in range(n):
        for j in range(n):
            v = sp.N(abs(Cpin[i, j]), 30)
            if i == j and i in V:
                assert v <= sp.Rational(2, n - 2)
            else:
                assert v <= sp.Rational(4, n**2), (n, y, i, j, v)
    # full model: diagonal <= 2/n, off-diagonal <= 4/n^2
    for i in range(n):
        for j in range(n):
            v = sp.N(abs(Cfull[i, j]), 30)
            assert v <= (sp.Rational(2, n - 2) if i == j else sp.Rational(4, n**2))
print("1. whitening / pinned covariances: ok")

# ---------- 2. derivative-count inequality ----------
# sum_{k_2..k_t in V'} sum_{j_1..j_t in [n]} prod_s (delta(j_s,k_s)+1/n) * sum_{P superset of {j}} M_P
#   <= 4^{t-1} [ sum_{P ni k_1} M_P + (2/n) sum_P M_P ]
random.seed(197)
for n, y in [(5, 1), (6, 2), (7, 3)]:
    V = list(range(y, n)); pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    Mp = {P: Fr(random.randint(0, 9), random.randint(1, 5)) for P in pairs}
    for t in (1, 2, 3):
        for k1 in V:
            lhs = Fr(0)
            for ks in product(V, repeat=t - 1):
                kk = (k1,) + ks
                for js in product(range(n), repeat=t):
                    w = Fr(1)
                    for jv, kv in zip(js, kk):
                        w *= (1 if jv == kv else 0) + Fr(1, n)
                    sj = set(js)
                    lhs += w * sum(Mp[P] for P in pairs if sj <= set(P))
            rhs = 4 ** (t - 1) * (sum(Mp[P] for P in pairs if k1 in P) + Fr(2, n) * sum(Mp.values()))
            assert lhs <= rhs, (n, y, t, k1, lhs, rhs)
print("2. derivative count: ok")

# ---------- 3. exponent bookkeeping ----------
eps = Fr(1, 24)
def tends_to_zero(monos):
    """monos: list of (p, q) for n^p a^q. True iff each -> 0 uniformly on a in [omega n^{-1/2}, 1].
    q >= 0: worst a = 1, need p < 0.  q < 0: worst a = omega n^{-1/2}: n^{p - q/2} omega^q, need p - q/2 <= 0."""
    for p, q in monos:
        if q >= 0:
            if not p < 0: return False
        elif not p - q / 2 <= 0: return False
    return True
def mul(*polys):
    out = [(Fr(0), Fr(0))]
    for P in polys:
        out = [(p1 + p2, q1 + q2) for p1, q1 in out for p2, q2 in P]
    return out
ymax = [(-2 * eps, Fr(-1)), (Fr(0), Fr(0))]          # y < y_max <= C a^{-1} n^{-2eps} + 2
Y2 = [(Fr(0), Fr(-1)), (2 * eps, Fr(0))]             # Y^2 = K^2 (a^{-1} + n^{2eps})
Yh = [(Fr(0), Fr(-1, 2)), (eps, Fr(0))]              # Y <= K (a^{-1/2} + n^{eps})
alpha = (Fr(-1, 2) + 3 * eps, Fr(-1, 2))             # Step 5: alpha = C n^{-1/2+3eps} a^{-1/2}
assert tends_to_zero([alpha])
# (i) U inside R and in the analytic polydisc: a^{-1/2} beta = a^{-1/2} n^{-1/2} Y -> 0, i.e. Y^2/(n a) -> 0
assert tends_to_zero(mul(Y2, [(Fr(-1), Fr(-1))]))
# (ii) extra Dhat_1, Dhat_2 from S-pairs, relative to alpha:  t=1: n^{eps-1/2} y a^{-1/2} beta^2, beta^2 = n^{-1} Y^2
t1 = mul([(eps - Fr(1, 2), Fr(-1, 2))], ymax, [(Fr(-1), Fr(0))], Y2)
t2 = mul([(2 * eps - 1, Fr(-1, 2))], ymax, [(Fr(-1, 2), Fr(0))], Yh)
neg_alpha = [(-alpha[0], -alpha[1])]
assert tends_to_zero(mul(t1, neg_alpha)) and tends_to_zero(mul(t2, neg_alpha))
# (iii) cumulant comparison: the root factor (na)^{-1/2} -> 0; E_0 factor Y/sqrt(na) -> 0
assert tends_to_zero([(Fr(-1, 2), Fr(-1, 2))])
assert tends_to_zero(mul(Yh, [(Fr(-1, 2), Fr(-1, 2))]))
# non-root weights <= 1: E_1 non-root n^{-1}(na)^{-1/2} y Y^2 ; d-slot n^{1/2}|d| <= n^{-1} y Y
assert tends_to_zero(mul([(Fr(-3, 2), Fr(-1, 2))], ymax, Y2))
assert tends_to_zero(mul([(Fr(-1), Fr(0))], ymax, Yh))
# F_0 and D_0 constants: (y/n) Y/sqrt(na) and n^{-5/2} a^{-1/2} y^2 Y^2
assert tends_to_zero(mul([(Fr(-3, 2), Fr(-1, 2))], ymax, Yh))
assert tends_to_zero(mul([(Fr(-5, 2), Fr(-1, 2))], ymax, ymax, Y2))
# (iv) the mean shift d is negligible against the box: |d| <= n^{-3/2} y Y  vs  tau = n^{-1/2+eps}
assert tends_to_zero(mul([(Fr(-1) - eps, Fr(0))], ymax, Yh))
# (v) y_max <= n^{1/2}: a^{-1} n^{-2eps} <= n^{1/2-2eps} at a >= n^{-1/2}
assert Fr(1, 2) - 2 * eps < Fr(1, 2)
# (vi) Step 5 numbers unchanged: s = 16, n alpha^{17} = n^{-9/8} at a = n^{-1/2}
assert 1 + 17 * (alpha[0] - alpha[1] / 2) == Fr(-9, 8)
print("3. exponent bookkeeping: ok")

# ---------- 4. which bounds need omega -> infinity (thm:mllt-sqrt) ----------
# At a = C0 n^{-1/2} a monomial n^p a^q with q < 0 is n^{p-q/2} C0^q: it -> 0 by a power of n iff p - q/2 < 0,
# and is only O(C0^q) iff p - q/2 == 0. List the latter for every o(1) claim above.
def omega_only(monos):
    return sorted({(p, q) for p, q in monos if q < 0 and p - q / 2 == 0})
claims = {
    "alpha": [alpha],
    "U in R: Y^2/(na)": mul(Y2, [(Fr(-1), Fr(-1))]),
    "Dhat_1 extra / alpha": mul(t1, neg_alpha), "Dhat_2 extra / alpha": mul(t2, neg_alpha),
    "(na)^{-1/2}": [(Fr(-1, 2), Fr(-1, 2))],
    "E_0: Y/sqrt(na)": mul(Yh, [(Fr(-1, 2), Fr(-1, 2))]),
    "E_1 non-root": mul([(Fr(-3, 2), Fr(-1, 2))], ymax, Y2),
    "d-slot": mul([(Fr(-1), Fr(0))], ymax, Yh),
    "F_0": mul([(Fr(-3, 2), Fr(-1, 2))], ymax, Yh),
    "D_0": mul([(Fr(-5, 2), Fr(-1, 2))], ymax, ymax, Y2),
    "d vs tau": mul([(Fr(-1) - eps, Fr(0))], ymax, Yh),
}
dep = {k: omega_only(v) for k, v in claims.items() if omega_only(v)}
assert set(dep) == {"U in R: Y^2/(na)", "E_0: Y/sqrt(na)"}, dep
assert dep["U in R: Y^2/(na)"] == [(Fr(-1), Fr(-2))]          # K^2/(n a^2) = K^2/C0^2
assert dep["E_0: Y/sqrt(na)"] == [(Fr(-1, 2), Fr(-1))]          # K/(n^{1/2} a) = K/C0
print("4. omega-dependent bounds:", {k: [(str(p), str(q)) for p, q in v] for k, v in dep.items()})
print("all r197 checks passed")

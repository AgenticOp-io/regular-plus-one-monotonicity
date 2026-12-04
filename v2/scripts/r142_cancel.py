"""r142: the cancellation (M) in Gao's error term for (Z2), growing d.

Run: python -I v2/scripts/r142_cancel.py   (ends "DONE r142")

A  Exact 2-matching: P(e2 in G | e1 in G) for disjoint e1,e2 in G(n,D) is exact
   (the number of disjoint edge pairs of a D-regular graph is deterministic).
   Compare with Gao20 Thm 6 principal term in product form (1-A)(1-B) and in
   exponential form exp(-A-B) (Conjecture B of r2). Series in 1/n, D symbolic.
B  Smooth-error model: if the per-edge relative error had a smooth part
   kappa*dtilde^2/n^2, its sum over X = F1 u F2 minus twice its sum over F leaves
   (3/2) kappa m^2 D/n (+O(m^3/n)), not o(1) once d >~ (n/log n)^{1/2}.
   Same for a kappa3*dtilde^3/n^3 part: residue O(m^2 D^2/n^2).
C  Budget bookkeeping, d = n^a, m = (d log n)^{1/2} (logs dropped): sup a for
   each budget of thm:growing-degree-gao under the hypotheses compared in the note.
D  Hypergeometric overlap law: Var(a^2) vs the L^4 bound used for class sums.
"""
from fractions import Fraction as Fr
import sympy as sp

# ---------------------------------------------------------------- A
D, e = sp.symbols('D epsilon', positive=True)   # e = 1/n
n = 1 / e
N = n * (n - 1) / 2
both = (sp.Rational(1, 2) * (D * n / 2) * (D * n / 2 - 1) - n * D * (D - 1) / 2) / (
    N * (N - 1) / 2 - n * (n - 1) * (n - 2) / 2)
cond = both / (D / (n - 1))                     # exact P(e2 | e1), e1,e2 disjoint

# Gao's A, B with H1 = {xy}, uv disjoint from xy (hyp:gao6 notation)
M = D * n - 2
M2 = (n - 2) * D * (D - 1) + 2 * (D - 1) * (D - 2)
Wsum = 2 * (D - 1) ** 2                          # ordered pairs (x,y),(y,x)
A = M2 ** 2 / M ** 3 + M2 / M ** 2 + Wsum / M ** 2
phib = -2 * (2 * D) + 2 - (2 * D - 2) * M2 / M + D ** 2
B = phib / M
base = D * D / M

ORDER = 4

def taylor(expr):
    # Taylor coefficients in e of a rational function, via its numerator/denominator polynomials
    num, den = sp.fraction(sp.cancel(sp.together(expr)))
    pn, pd = sp.Poly(sp.expand(num), e), sp.Poly(sp.expand(den), e)
    cn = [pn.coeff_monomial(e ** k) for k in range(ORDER)]
    cd = [pd.coeff_monomial(e ** k) for k in range(ORDER)]
    out = []
    for k in range(ORDER):                           # power-series division
        out.append(sp.cancel((cn[k] - sum(out[j] * cd[k - j] for j in range(k))) / cd[0]))
    return out

def log_series(c):
    # log of a power series with c[0] != 0
    x = [sp.Integer(0)] + [sp.cancel(ck / c[0]) for ck in c[1:]]
    out, pw = [sp.log(c[0])] + [sp.Integer(0)] * (ORDER - 1), [sp.Integer(1)] + [0] * (ORDER - 1)
    for j in range(1, ORDER):
        pw = [sum(pw[i] * x[k - i] for i in range(k + 1)) for k in range(ORDER)]
        for k in range(ORDER):
            out[k] += sp.Rational((-1) ** (j + 1), j) * pw[k]
    return [sp.factor(sp.cancel(v)) for v in out]

lc = log_series(taylor(cond / base))                 # log(exact / (dt_u dt_v / M))
lA, lB = taylor(A), taylor(B)
l1A, l1B = log_series(taylor(1 - A)), log_series(taylor(1 - B))
prod = [sp.factor(sp.cancel(lc[k] - l1A[k] - l1B[k])) for k in range(ORDER)]
expo = [sp.factor(sp.cancel(lc[k] + lA[k] + lB[k])) for k in range(ORDER)]
print("A: log(exact/principal), coefficients of n^0..n^-3")
print("   product form:", prod)
print("   exp form    :", expo)
for c in (prod, expo):
    assert c[0] == 0 and c[1] == 0              # both forms are right to O(1/n^2)
# product form: n^-2 coefficient has a D^2 term (Gao's D^2/n^2 is attained)
assert sp.degree(sp.expand(prod[2]), D) == 2
# exp form: n^-2 coefficient is D-free (Conjecture B holds at this second step)
assert sp.degree(sp.expand(expo[2]), D) <= 0, expo[2]
assert expo[2] == sp.Rational(1, 2)
# n^-3 coefficient of the exp form is bounded in D (-29/3 + O(1/D)): no D^3/n^3 either
assert sp.limit(expo[3], D, sp.oo) == sp.Rational(-29, 3)
# product form n^-3 coefficient grows like -D^2
assert sp.limit(prod[3] / D ** 2, D, sp.oo) == -1

# ---------------------------------------------------------------- B
m, Dd, nn, hb, t, a_, kap = sp.symbols('m D n hbar t abar kappa', positive=True)

def G(hbar, power):
    # sum over the e = n*hbar/2 chain edges of kappa*(D - hbar t)^power / n^power
    return sp.integrate(nn * hbar / 2 * (Dd - hbar * t) ** power / nn ** power, (t, 0, 1))

for power, lead in ((2, sp.Rational(-3, 2) * m ** 2 * Dd / nn),
                    (3, None)):
    res = sp.expand(G(2 * m - a_, power) - 2 * G(m, power))
    res = sp.expand(res.subs(a_, m ** 2 / Dd))       # typical overlap abar = q = m^2/D
    if power == 2:
        # D^2 m/n cancels; leading residue -(3/2) m^2 D/n, rest O(m^3/n, m^4/(Dn))
        assert sp.expand(res).coeff(m, 1) == 0
        assert sp.simplify(res.coeff(m, 2) * nn / Dd) == sp.Rational(-3, 2)
        print("B: power 2 residue =", res)
    else:
        assert sp.expand(res).coeff(m, 1) == 0       # D^3 m/n^2 cancels too
        c2 = sp.simplify(res.coeff(m, 2))
        assert sp.simplify(c2 * nn ** 2 / Dd ** 2) == -2
        print("B: power 3 residue =", res)

# ---------------------------------------------------------------- C
# budgets: m^i D^j n^-k -> 0 with D ~ d = n^a, m = n^{a/2}: i a/2 + j a < k
budgets = {
    'R-step, hyp:gao6 (m D^2/n)':            (1, 2, 1),
    'R-step, Conj B no smooth cancel (m D^3/n^2)': (1, 3, 2),
    'R-step, Conj B + smooth D^3 cancel (m^2 D^2/n^2)': (2, 2, 2),
    'rho Delta^2 e/n^2 (m^3/n)':             (3, 0, 1),
    'B-step McKay as written (L^2 D/n)':     (2, 1, 1),
    'class sums as written (L^4/n)':         (4, 0, 1),
    'F1,F2,F McKay (L^3/n)':                 (3, 0, 1),
    'pairing sums (L^7 = o(D^2 n))':         (7, -2, 1),
    'smooth-kappa residue (m^2 D/n)':        (2, 1, 1),
}
sup = {k: Fr(kk) / (Fr(i, 2) + j) for k, (i, j, kk) in budgets.items()}
for k, v in sup.items():
    print(f"C: {k:52s} sup a = {v}")
assert sup['R-step, hyp:gao6 (m D^2/n)'] == Fr(2, 5)
assert sup['R-step, Conj B no smooth cancel (m D^3/n^2)'] == Fr(4, 7)
assert sup['B-step McKay as written (L^2 D/n)'] == Fr(1, 2)
assert sup['class sums as written (L^4/n)'] == Fr(1, 2)
wall = [sup[k] for k in ('rho Delta^2 e/n^2 (m^3/n)', 'F1,F2,F McKay (L^3/n)',
                         'pairing sums (L^7 = o(D^2 n))',
                         'R-step, Conj B + smooth D^3 cancel (m^2 D^2/n^2)')]
assert all(w == Fr(2, 3) for w in wall)          # architecture wall at n^{2/3}

# ---------------------------------------------------------------- D
def hyp_moments(Dv, Lv):
    # overlap a of two uniform L-subsets of a D-set (law h of lem:factor-one-dim)
    tot = sp.binomial(Dv, Lv)
    pr = {a: Fr(int(sp.binomial(Lv, a) * sp.binomial(Dv - Lv, Lv - a)), int(tot))
          for a in range(0, Lv + 1)}
    assert sum(pr.values()) == 1
    E2 = sum(p * a ** 2 for a, p in pr.items())
    E4 = sum(p * a ** 4 for a, p in pr.items())
    return sum(p * a for a, p in pr.items()), E4 - E2 ** 2

for Dv in (400, 1600, 6400):
    Lv = int(round((Dv * 6) ** 0.5))                 # m = sqrt(d log n), log n ~ 6
    q, v = hyp_moments(Dv, Lv)
    assert q == Fr(Lv * Lv, Dv)
    ratio = v / Lv ** 4
    print(f"D: D={Dv} L={Lv} q={float(q):.2f} Var(a^2)={float(v):.1f} "
          f"/L^4={float(ratio):.2e} /q^3={float(v / q ** 3):.2f}")
    assert ratio < Fr(1, 100) and v < 10 * q ** 3     # L^4 bound loose; true size q^3

print("DONE r142")

"""r198: certificate for lem:sparse-second-diff.

Run: python -I v2/scripts/r198_second_diff.py   (~1 min; exact symbolic only, no numerics)

Loads r195_midfail_symbolic.py (which re-asserts d_m = -m/4 in Q(a,lam) for the five weight -2 packages, contracted
with the FULL Sigma_m^{-1} and the FULL cumulant tensors of pi_m) and adds:
 (1) coverage: Sigma^{-1} used there has nonzero host-host and host-factor entries, the tensors contain the
     one-colour factor kappa_6, and zeroing the host row/column of Sigma^{-1} changes d_2 (so those O(1)
     entries are really contracted, and they matter);
 (2) weight -1: the n^0 limit of E Phi_4 + 1/2 Var Phi_3 equals the c_m of lem:cumulant-constant in Q(a,lam),
     and its second difference is 0 identically;
 (3) edge sums: for every Wick class M of every weight -1 / -2 package, n^{-w} * (exact edge sum) is a rational
     function of n with a finite limit (w = 0 resp. 1), so the remainder after the limit is O(1/n) times the limit
     order (constants depend on M only).
"""
import importlib.util, os
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('r195', os.path.join(here, 'r195_midfail_symbolic.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)   # runs and asserts r195
R, K, a, lam = S.R, S.K, S.a, S.lam
n = R.n

# (1) coverage of the O(1) Sigma^{-1} entries and of three-factor-edge diagrams
for m in (2, 3):
    law = S.SLaw(m)
    assert law.Sinv[0, 0] != K.zero and law.Sinv[0, 1] != K.zero, m          # host-host, host-factor present
    assert law.cum((1,) * 6) != K.zero                                       # one-colour factor kappa_6
    assert sp.cancel(law.Sinv[1, 1].as_expr() - lam / (a * (lam - a))) == 0  # factor-factor = J/a + O(1)
law = S.SLaw(2); tens = {l: law.tensor(l) for l in range(3, 7)}
law.Sinv = law.Sinv.copy(); law.Sinv[0, :] = K.zero; law.Sinv[:, 0] = K.zero
trunc = sp.cancel(sum(S.package(law, v, tens).as_expr() for v in S.PK.values()))
assert sp.cancel(trunc + sp.Rational(1, 2)) != 0                             # differs from d_2 = -1/2
print('host-zeroed d_2 =', sp.factor(trunc), '(true d_2 = -1/2): O(1) entries matter and are contracted')

# (2) weight -1 constant c_m, exactly
def package0(law, ms, tens):
    ells = tuple(sorted(ms, reverse=True)); r = len(ells)
    arr = R.fact(r)
    for l in set(ells): arr //= R.fact(ells.count(l))
    pref = Fr(arr, R.fact(r))
    for l in ells: pref *= Fr(1, R.fact(l))
    pref *= (-1) ** (sum(ells) // 2)
    tot = K.zero
    for M, npair in R.wick_classes(ells).items():
        w = R.edge_const_limit(ells, M)
        tot = tot + K.convert(sp.Rational(npair) * sp.Rational(w.numerator, w.denominator)) * S.contraction(law, ells, M, tens)
    return K.convert(sp.Rational(pref.numerator, pref.denominator)) * tot

L = lam * (1 - lam)
paper_c = {1: -sp.Rational(1, 6) - 1 / (12 * L),
           2: -(5*a**2*lam - 6*a**2 - 5*a*lam**2 + 6*a*lam - lam**2 + lam) / (12*a*(a - lam)*(lam - 1)),
           3: -(8*a**2*lam**2 - 10*a**2*lam + a**2 - 8*a*lam**3 + 10*a*lam**2 - a*lam - 2*lam**3 + 2*lam**2)
              / (12*a*lam*(a - lam)*(lam - 1))}
c = {}
for m in (1, 2, 3):
    law = S.SLaw(m); tens = {l: law.tensor(l) for l in (3, 4)}
    c[m] = sp.cancel(sum(package0(law, v, tens).as_expr() for v in [(4,), (3, 3)]))
    assert sp.cancel(c[m] - paper_c[m]) == 0, m
assert sp.cancel(c[3] + c[1] - 2 * c[2]) == 0
print('weight -1 limit = c_m of lem:cumulant-constant (m=1,2,3); c_3+c_1-2c_2 = 0 identically')

# (3) every edge sum has the claimed order: n^{1-w}*sum -> finite limit, w = weight
def edge_sum(ells, M):
    r = len(ells)
    pairs_ab = [(x, y) for x in range(r) for y in range(x, r)]
    internal = sum(cc for (x, y), cc in zip(pairs_ab, M) if x == y)
    cross = {(x, y): cc for (x, y), cc in zip(pairs_ab, M) if x != y}
    tot = 0
    for prof, cnt in R.edge_profiles(r).items():
        term = cnt * R.GAM[2] ** internal
        k = 0
        for x in range(r):
            for y in range(x + 1, r):
                term *= R.GAM[prof[k]] ** cross.get((x, y), 0); k += 1
        tot += term
    return sp.cancel(sp.together(tot))

ncls = 0
for ells, wt in [((4,), 0), ((3, 3), 0)] + [(tuple(sorted(v, reverse=True)), 1) for v in S.PK.values()]:
    for M in R.wick_classes(ells):
        W = edge_sum(ells, M)
        num, den = sp.fraction(sp.cancel(W * n ** wt))
        assert sp.degree(num, n) <= sp.degree(den, n), (ells, M)            # finite limit at n = oo
        ncls += 1
print(ncls, 'Wick classes: every edge sum is a rational function of n of the claimed order')
print('all r198 asserts passed')

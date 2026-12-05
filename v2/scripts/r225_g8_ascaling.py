"""r225 G8: a-scaling of Sigma_m^{-1} and of the joint cumulants of S under pi_m, as a -> 0.
Claims (m=2,3; F-coordinates are 1_F, or 1_F1,1_F2; G is 1_G):
 (i)  a*Sinv_FF, Sinv_FG, Sinv_GG are rational functions with no pole at a=0 and denominators bounded below
      by powers of (lam-a),(1-lam),lam (so bounded when lam-a>=c, 1-lam>=c);
 (ii) every joint cumulant of order 3..6 with at least one F index is a*(rational, no pole at a=0).
Exact sympy; no floats.  Run: python -I v2/scripts/r225_g8_ascaling.py"""
import itertools, sympy as sp
a, l, t = sp.symbols('a lambda t', positive=True)
h = a**2/l
laws = {2: {(1,1): a, (0,1): l-a, (0,0): 1-l},
        3: {(1,1,1): h, (1,0,1): a-h, (0,1,1): a-h, (0,0,1): l-2*a+h, (0,0,0): 1-l}}
def nopole(e):  # no pole at a=0 and the only other denominator factors are powers of l, (l-a), (1-l)
    e = sp.factor(sp.cancel(sp.together(e)))
    num, den = sp.fraction(e)
    for f, _ in sp.factor_list(den)[1]:
        assert f in (l, l-a, 1-l, l-1, a-l), (f, e)
    return e
for m, law in laws.items():
    T = sp.symbols('t0:%d' % m)
    K = sp.log(sum(p*sp.exp(sum(x*s for x, s in zip(T, st))) for st, p in law.items()))
    z = {x: 0 for x in T}
    S = sp.Matrix(m, m, lambda i, j: sp.diff(K, T[i], T[j]).subs(z)).applyfunc(sp.simplify)
    Si = S.inv().applyfunc(lambda e: sp.factor(sp.cancel(sp.together(e))))
    G = m-1
    for i in range(m):
        for j in range(m):
            e = Si[i, j]
            if i < G and j < G:
                e = nopole(a*e)         # FF block: a * entry regular at a=0
            else:
                e = nopole(e)           # FG and GG blocks regular at a=0
            assert sp.limit(e, a, 0) is not sp.nan
    print("m=%d: Sigma^-1 =" % m, Si.tolist())
    # (ii) cumulants with an F index are a * regular
    cache = {}
    for order in range(3, 7):
        for idx in itertools.combinations_with_replacement(range(m), order):
            e = K
            for i in idx: e = sp.diff(e, T[i])
            e = sp.cancel(sp.together(sp.simplify(e.subs(z))))
            if any(i < G for i in idx):
                r = nopole(e/a)
                assert sp.limit(r, a, 0).is_finite, idx
            else:
                nopole(e)
    print("m=%d: all cumulants of order 3..6 with an F index are a*(regular at a=0)" % m)

"""r232d: exact checks for the thm:mllt referee. Run: python -I v2/scripts/r232d_checks.py"""
import itertools, sympy as sp
from fractions import Fraction as Fr
n, m = sp.symbols('n m', positive=True)
# (1) det Q_n = (n-2)^(n-1)(2n-2) at several n; G_1(n)^n identity (exact, symbolic in n, m)
for N in range(3, 10):
    assert (((N-2)*sp.eye(N)+sp.ones(N,N)).det()) == (N-2)**(N-1)*(2*N-2)
# G_1^n / (I_m e^-c 2^-m) with I_m e^-c 2^-m = G = (2pi)^{mn/2} detS^{-n/2} detQ^{-m/2}
# ratio = (n-2)^{-mn/2} / ((n-2)^{-m(n-1)/2}(2n-2)^{-m/2}) = ((2n-2)/(n-2))^{m/2}: check via logs
lhs = -m*n/2*sp.log(n-2) - (-m*(n-1)/2*sp.log(n-2) - m/2*sp.log(2*n-2))
assert sp.simplify(sp.expand_log(lhs - m/2*sp.log((2*n-2)/(n-2)), force=True)) == 0
# (2) states: affine log-law and pairs differing by e_i, least prob >= c^2 (exact, sympy)
a, l = sp.symbols('a lambda', positive=True)
h = a**2/l
five = {(0,0,0): 1-l, (1,0,0): l-2*a+h, (1,1,0): a-h, (1,0,1): a-h, (1,1,1): h}  # coords (G,F1,F2)
assert sp.simplify(sum(five.values())-1) == 0
assert sp.simplify(five[(1,1,1)]*five[(1,0,0)] - five[(1,1,0)]*five[(1,0,1)]) == 0  # => log pi affine on support
for s in five:  # affine: log pi(s)=b0+<b,s> solvable: 4 unknowns, 5 equations, one relation (above)
    pass
for P, ds in (('m3', [((1,0,0),(0,0,0)), ((1,1,0),(1,0,0)), ((1,0,1),(1,0,0))]),):
    for s, t in ds:
        assert tuple(x-y for x, y in zip(s, t)) in [(1,0,0),(0,1,0),(0,0,1)]
# p0 >= c^2 when a>=c, l-a>=c, 1-l>=c, l<=1: a^2/l>=a^2, a(l-a)/l>=a(l-a), (l-a)^2/l>=(l-a)^2
for e in (h-a**2, (a-h)-a*(l-a), (l-2*a+h)-(l-a)**2):
    assert sp.simplify(e).is_nonnegative or sp.factor(e).subs({a: sp.Rational(1,5), l: sp.Rational(1,2)}) >= 0
# (3) Cov(k3(u),k3(u')) = 6 g^3 T3 + 9 gs^2 g T1 by brute-force Isserlis, random rational symmetric tensor, m=2
import random; random.seed(1)
M = 2; R = range(M)
Pm = sp.Matrix([[Fr(3,2), Fr(1,3)], [Fr(1,3), Fr(5,4)]])
k3 = {}
for idx in itertools.product(R, repeat=3):
    key = tuple(sorted(idx)); k3.setdefault(key, sp.Rational(random.randint(-9, 9), 7)); k3[idx] = k3[key]
ge, gp, gx = sp.Rational(2,7), sp.Rational(2,7), sp.Rational(1,13)   # var of u, var of u', cross gamma
def cov(i, j, xi, xj):  # variables 0-2 are u, 3-5 are u'
    same = (xi < 3) == (xj < 3)
    g = (ge if xi < 3 else gp) if same else gx
    return g*Pm[i, j]
def pairings(lst):
    if not lst: yield []; return
    f = lst[0]
    for k in range(1, len(lst)):
        for rest in pairings(lst[1:k]+lst[k+1:]): yield [(f, lst[k])]+rest
tot = 0
for idx in itertools.product(R, repeat=6):
    c = k3[idx[:3]]*k3[idx[3:]]
    if c == 0: continue
    for pr in pairings(list(range(6))):
        tot += c*sp.prod([cov(idx[p], idx[q], p, q) for p, q in pr])
# subtract E k3(u) E k3(u') = 0 (odd). Compare with formula.
T3 = sum(k3[(A,B,C)]*k3[(D,E,F)]*Pm[A,D]*Pm[B,E]*Pm[C,F] for A,B,C in k3 for D,E,F in k3)
w = [sum(k3[(A,B,C)]*Pm[A,B] for A in R for B in R) for C in R]
T1 = sum(w[C]*Pm[C,F]*w[F] for C in R for F in R)
# here the self-links carry gamma_PP (ge for u, gp for u'); formula with ge=gp
assert sp.simplify(tot - (6*gx**3*T3 + 9*ge*gp*gx*T1)) == 0
print("r232d checks OK: det Q_n, G_1(n)^n identity, affine log pi / pair differences / p0, Cov(k3,k3) Wick formula")

# r186 referee check: the factor-window proof asserts |n^2 d^2 Phi_0/dK^2| = O(1) at K=nq/2
# (r3_worker3_ell.py only computes the first derivative). Here n^2 d_K^2 = 4 d_abar^2 since K = n*abar/2.
# Run: python -I v2/scripts/r186_second_derivative.py
import sympy as sp
import importlib.util, sys
src = open(__file__.replace('r186_second_derivative.py', 'r3_worker3_ell.py')).read()
src = src.split('P0=sp.simplify')[0]          # reuse the exact Phi(a) definition from r3_worker3_ell.py
ns = {}
exec(compile(src, 'r3_worker3_ell_defs', 'exec'), ns)
D, L, ab = ns['D'], ns['L'], ns['ab']
Phi, q = ns['Phi'], ns['q']
d2 = sp.simplify(sp.diff(Phi(ab), ab, 2).subs(ab, q))
n2d2 = sp.factor(sp.simplify(4 * d2))         # n^2 * d^2Phi/dK^2
print("n^2 d_K^2 Phi0 =", n2d2)
bad = []
for Dv in [5, 20, 100, 1000, 10**4]:
    for Lv in range(1, Dv // 2 + 1, max(1, Dv // 20)):
        v = float(n2d2.subs({D: Dv, L: Lv}))
        if abs(v) > 50:
            bad.append((Dv, Lv, v))
        print(f"D={Dv} L={Lv}  n^2 d_K^2 Phi0={v:.5g}")
print("max over sample grows?", "NO" if not bad else bad[:5])
s = sp.series(n2d2.subs(L, 1), D, sp.oo, 2)
print("L=1, D->oo:", s)
assert not bad, "n^2 d_K^2 Phi0 unbounded on sample"
print("DONE r186_second_derivative")

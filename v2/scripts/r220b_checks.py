"""r220b: symbolic checks cited in v2/paper/main.tex (exact CAS, no sampling).

Each assert is a polynomial/series identity, so a pass is a proof of the stated identity.
Run with: python -I v2/scripts/r220b_checks.py
"""
import sympy as sp

a, lam, d, e, N0, A = sp.symbols('a lambda d e N0 A', positive=True)

# lem:two-factor-identities: covariance matrices and their determinants.
# states (F1,F2,G) probabilities restricted to edge: P(F1)=P(F2)=a, P(G)=lam, P(F1&F2)=a^2/lam, P(F1&G)=a, P(F1&F2&G)=a^2/lam
S3 = sp.Matrix([
    [a*(1-a), a**2/lam - a**2, a*(1-lam)],
    [a**2/lam - a**2, a*(1-a), a*(1-lam)],
    [a*(1-lam), a*(1-lam), lam*(1-lam)],
])
S2 = sp.Matrix([[a*(1-a), a*(1-lam)], [a*(1-lam), lam*(1-lam)]])
S1 = lam*(1-lam)
det2 = sp.factor(S2.det()); det3 = sp.factor(S3.det())
assert sp.simplify(det2 - a*(1-lam)*(lam-a)) == 0, det2
assert sp.simplify(det3 - a**2*(1-lam)*(lam-a)**2/lam) == 0, det3
assert sp.simplify(det3*S1 - det2**2) == 0
print('two-factor determinants OK')

# lem:two-factor-identities: 2*lam*H_b(a/lam) = 2h(a)+2h(lam-a)-2h(lam), H_b(p)=h(p)+h(1-p), h(x)=-x log x.
h = lambda x: -x*sp.log(x)
lhs = 2*lam*(h(a/lam) + h(1 - a/lam))
rhs = 2*h(a) + 2*h(lam-a) - 2*h(lam)
assert sp.simplify(sp.expand_log(lhs - rhs, force=True)) == 0
print('entropy chain-rule step OK')

# lem:overlap-mass: n^{-1} log rho(0) principal term, expansion at infinity.
g = (d-2)/2*sp.log((d-2)/d) - (d-1)*sp.log((d-1)/d) + sp.log(d-1) - sp.log(d)
x = sp.symbols('x', positive=True)  # x = 1/d
ser = sp.series(g.subs(d, 1/x), x, 0, 4).removeO()
assert sp.simplify(ser - (-x/2) - x**3/4) == 0, ser  # -1/(2d) + d^-3/4 + O(d^-4)
print('overlap-mass expansion', sp.simplify(ser))

# lem:containment-ratio: psi'(e)=log lambda(e), psi''(e)=-(1-lambda)/(lambda(N0-e)), lambda(e)=(A-e)/(N0-e).
lam_e = (A - e)/(N0 - e)
H = lambda y: -y*sp.log(y) - (1-y)*sp.log(1-y)
psi = (N0 - e)*H(lam_e)
dpsi = sp.diff(psi, e)
assert sp.simplify(sp.expand_log(dpsi - sp.log(lam_e), force=True)) == 0
d2 = sp.simplify(sp.diff(psi, e, 2) + (1-lam_e)/(lam_e*(N0-e)))
assert d2 == 0
print('containment-ratio derivatives OK')

"""r231c: exact total-degree<=3 Taylor polynomial of Psi(x,l)=x^2 F in the variables x=1/n, l=L/n.
Psi is smooth near (0,0) (no negative powers); the lemma in main.tex uses Taylor's theorem with remainder,
so only this finite polynomial is needed. Run: python -I v2/scripts/r231c_taylor.py"""
import sympy as sp
x, l, a, t, L, n = sp.symbols('x l a t L n', positive=True)

def Psi(x, l):
    p = l/(1-x)
    lam = (a-x)/(1-2*x)
    c = -(2*l-x)*(a-1)/a
    z = sp.exp(c)/lam
    w = p*(z-1)
    al = w/(1+w)
    return (l/2*sp.log(1+w) - l**2/2*(1/lam-1)
            + (a-1)*l**2*((a+1)*l+(a-1)*x)/(2*a**2)
            + l*al**2/4 - x**2*al/2 - (l-x)*al**2/2)

# Psi = x^2 F with F the displayed series (checked against the original variables)
Lv, av = sp.symbols('Lv av', positive=True)
def F_orig(Lv, nv):
    D = a*nv; lam = (D-1)/(nv-2); p = Lv/(nv-1); c = -(2*Lv-1)*(a-1)/(a*nv)
    z = sp.exp(c)/lam; u = p*(z-1); al = u/(1+u); s = Lv*nv/2; m = s*al; mu = nv*Lv*(Lv-1)/2*al**2
    return (Lv*nv/2*sp.log(1+u) - Lv**2/2*(1/lam-1) + Lv**2*(a-1)*(Lv*a+Lv+a-1)/(2*a**2*nv)
            + m*(m-1)/(Lv*nv) - mu/Lv)
for (Lv_, n_, a_) in [(3, 50, sp.Rational(1,3)), (5, 400, sp.Rational(7,10))]:
    lhs = Psi(sp.Rational(1, n_), sp.Rational(Lv_, n_)).subs(a, a_)
    rhs = (sp.Rational(1, n_)**2*F_orig(sp.Integer(Lv_), sp.Integer(n_))).subs(a, a_)
    lhs, rhs = lhs.evalf(120), rhs.evalf(120)
    assert abs(lhs-rhs) < 1e-90, (lhs, rhs)

ser = sp.series(Psi(t*x, t*l), t, 0, 4).removeO()
coef = [sp.simplify(ser.coeff(t, k)) for k in range(4)]
A = (a-1)**2/(2*a**2); B = (a-1)/(2*a)
assert coef[0] == 0 and coef[1] == 0 and coef[2] == 0
assert sp.simplify(coef[3] - (x*l**2*A + x**2*l*B)) == 0
print("degree<=3 Taylor polynomial of Psi = x l^2 (a-1)^2/(2a^2) + x^2 l (a-1)/(2a): OK")

# r181: exact symbolic check of the L=1 reduction in thm:matching-linear-rate.
import sympy as sp
a,n,L,k,u=sp.symbols('a n L k u',positive=True)
eta=lambda x:-x*sp.log(x)-(1-x)*sp.log(1-x)
E0=n*(n-1)/2; m0=a*n*n/2
f=lambda e:(E0-e)*eta((m0-e)/(E0-e))
lam=(a*n-1)/(n-2)
expr=f(L*n-k)+f(0)-2*f(L*n/2)
# main part to subtract: k log(1/lam) - L^2/2 (1/lam -1)
main=k*sp.log(1/lam)-L**2/2*(1/lam-1)
d=(expr-main).subs(n,1/u)
ser=sp.series(d,u,0,2).removeO()
c0=sp.simplify(ser.coeff(u,0)); c1=sp.simplify(ser.coeff(u,1))
claim1=L**2*(a-1)*(L*a+L+a-1)/(2*a**2)-(2*L-1)*(a-1)*k/a
assert sp.simplify(c0)==0, c0
assert sp.simplify(c1-claim1)==0, sp.factor(c1-claim1)
# polynomial identity quoted in the proof
num=-(a-1)*(-a*L**3-L**3-a*L**2+L**2+4*a*L*k-2*a*k)-L**2*(a-1)*(a*L+L+a-1)+2*a*(2*L-1)*(a-1)*k
assert sp.expand(num)==0
# L=1 reduction and final cancellation
g=(1-a)/a
W=(4*a**2*k-2*a**2-2*a*k+1)/(2*a**2)
assert sp.simplify(claim1.subs(L,1)-g*(k-1))==0
c=-g+W+sp.Rational(1,2)-k
assert sp.simplify(c.subs(k,1/(2*a))+(1-a)/(2*a))==0
print("r181 reduction OK; c(k)=",sp.factor(c))
# W(k): Gaussian scale at the three hosts, density (m0-e)/(E0-e)
lw=lambda e:sp.log((m0-e)/(E0-e)*(1-(m0-e)/(E0-e)))
G=-(n-1)/2*(lw(n-k)+lw(0)-2*lw(n/2))
Gs=sp.series(G.subs(n,1/u),u,0,2).removeO()
print("G series:",sp.simplify(Gs.coeff(u,0)),sp.simplify(Gs.coeff(u,1)))
assert sp.simplify(Gs.coeff(u,0))==0
assert sp.simplify(Gs.coeff(u,1)-W)==0, sp.simplify(Gs.coeff(u,1)-W)
print("W(k) OK")
# traces (rem:matching-trace-coefficient): second-trace combination and its limit
nn=sp.symbols('nn',positive=True)
def trC2(S,e): return (S*(1-4/(nn-1))+2*e+4*e**2/(nn-1)**2)/(nn-2)**2
comb=(trC2(4*nn-6*k,nn-k)-2*trC2(nn,nn/2))/4
claimed=(2*k**2-4*k*nn**2+16*k*nn-16*k+nn**3-5*nn**2+5*nn)/(2*(nn**4-6*nn**3+13*nn**2-12*nn+4))
assert sp.simplify(comb-claimed)==0
assert sp.limit(nn*claimed,nn,sp.oo)==sp.Rational(1,2)
# first trace: (2(nn-k)/(nn-1)-2*nn/(nn-1))/2 = -k/(nn-1)
assert sp.simplify((2*(nn-k)/(nn-1)-2*nn/(nn-1))/2+k/(nn-1))==0
print("traces OK")

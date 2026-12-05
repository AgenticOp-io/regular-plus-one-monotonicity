# r181: weighted degree of the 1/n^2 coefficient in prop:origin-linear (k ~ L^2 weight 2, L weight 1)
import sympy as sp
a,n,L,k,u=sp.symbols('a n L k u',positive=True)
eta=lambda x:-x*sp.log(x)-(1-x)*sp.log(1-x)
E0=n*(n-1)/2; m0=a*n*n/2
f=lambda e:(E0-e)*eta((m0-e)/(E0-e))
lam=(a*n-1)/(n-2)
d=(f(L*n-k)+f(0)-2*f(L*n/2)-k*sp.log(1/lam)+L**2/2*(1/lam-1)).subs(n,1/u)
c2=sp.simplify(sp.series(d,u,0,3).removeO().coeff(u,2))
P=sp.Poly(sp.expand(sp.numer(sp.together(c2))),L,k)
wd=max(i+2*j for (i,j) in P.monoms())
print("max weighted degree",wd,sorted(P.monoms()))
assert wd<=4

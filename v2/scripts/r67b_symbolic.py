# r67b: closed form of the first-order prediction p_hat and of Phi (predicted M-changing step), and its 1/n series
# against Delta(G0) and Delta(G0+G1).  Base d: d_i = D + delta_i, A_k = sum_i delta_i^k, delta_u=a, delta_v=b.
#   p_hat = d_u d_v (1 + (d_u-1) T/M^2) / (M - d_u + (M+M2) T/M^2),   T = sum_{w!=u,v} d_w (d_w - d_v)
# usage: python r67b_symbolic.py      (prints series coefficients; asserts closed form = loop form of r67b_pair.p_hat)
import sympy as sp
from fractions import Fraction as F
n,D,a,b,e=sp.symbols('n D a b epsilon',positive=True)
def moments(A1,A2,A3):
    M=n*D+A1; Q=n*D**2+2*D*A1+A2; C=n*D**3+3*D**2*A1+3*D*A2+A3
    return M,Q-M,C-3*Q+2*M,Q
def phat(M,M2,Q,du,dv):
    T=(Q-du**2-dv**2)-dv*(M-du-dv)
    return du*dv*(1+(du-1)*T/M**2)/(M-du+(M+M2)*T/M**2)
def G0(M,M2,M3): return -M2/(2*M)-M2**2/(4*M**2)
def G1(M,M2,M3): return -M2**2*M3/(2*M**4)+M2**4/(4*M**5)+M3**2/(6*M**3)
def step(A1,A2,A3):
    du,dv=D+a,D+b
    M,M2,M3,Q=moments(A1,A2,A3)
    # d'' = d - e_u - e_v : delta_u,v drop by 1
    B1,B2,B3=A1-2,A2-2*a-2*b+2,A3-3*a**2-3*b**2+3*a+3*b-2
    M_,M2_,M3_,Q_=moments(B1,B2,B3)
    Phi=sp.log((M-1)*phat(M,M2,Q,du,dv)/(du*dv))-sp.log(1-phat(M_,M2_,Q_,du-1,dv-1))
    return Phi,G0(M_,M2_,M3_)-G0(M,M2,M3),G1(M_,M2_,M3_)-G1(M,M2,M3)
def series(expr,order=4):
    s=sp.series(expr.subs(n,1/e),e,0,order).removeO()
    return [sp.factor(sp.simplify(s.coeff(e,k))) for k in range(order)]
def check_closed_form():
    from r67b_pair import p_hat as loop
    for d,u,v in (([4,4,3,3,3,3,2,2,2,4],0,2),([5,4,4,4,3,5,5,4,4,4],1,4),([3]*10,0,1)):
        M=sum(d);M2=sum(x*(x-1) for x in d);Q=sum(x*x for x in d)
        T=sum(d[w]*(d[w]-d[v]) for w in range(len(d)) if w not in(u,v))
        cf=F(d[u]*d[v])*(1+F((d[u]-1)*T,M*M))/(M-d[u]+F((M+M2)*T,M*M))
        assert cf==loop(d,u,v),(d,u,v)
    print("closed form == loop form: OK")
if __name__=="__main__":
    check_closed_form()
    for name,(A1,A2,A3) in {"j specials (A_k fixed: cycle class)":sp.symbols('A1 A2 A3'),
                            "spread base (A_k = n alpha_k)":tuple(n*x for x in sp.symbols('al1 al2 al3'))}.items():
        Phi,g0,g1=step(A1,A2,A3)
        print("==",name)
        for lab,ex in (("Phi-dG0",Phi-g0),("Phi-dG0-dG1",Phi-g0-g1)):
            c=series(ex)
            for k in range(4): print(f"  {lab}  [n^-{k}]:",c[k])

# r67b: exact edge probability P_d(uv) on NON-regular bases (alternating sum of r56 DP counts, from the Euler identity)
# versus the first-order closed-identity prediction p_hat (r66b identity + first-order kappa, r_w).  Claim: p/p_hat-1 = O(D/n^2).
# usage: python r67b_pair.py D n1 n2 ...      (self-checks run first)
import sys, math
from fractions import Fraction as F
from functools import lru_cache
from r56_dp import count
@lru_cache(None)
def N(d): return count(list(d)) if min(d)>=0 and sum(d)%2==0 else 0
def Nedge(d,u,v):  # #graphs of degree d containing uv:  N_d(uv) = N(d'') - N_{d''}(uv),  d''=d-e_u-e_v
    d=list(d); t=0; s=1
    while d[u]>0 and d[v]>0:
        d[u]-=1; d[v]-=1; t+=s*N(tuple(d)); s=-s
    return t
def p_exact(d,u,v): return F(Nedge(d,u,v),N(tuple(d)))
def p_hat(d,u,v):
    # p_uv (1+sum_w rho_w) = d_u - sum_w r_w (1-rho_w) - sum_w z_w   (r66b, exact);  first-order inputs:
    n=len(d); M=sum(d); M2=sum(x*(x-1) for x in d); du,dv=d[u],d[v]
    if du==0 or dv==0: return F(0)
    num=F(du); den=F(1)
    for w in range(n):
        if w in(u,v): continue
        dw=d[w]
        kap=F((dv-1)*dw,M)+F((dv-1)*dw*M2,M*M)          # E[K_vw | uv in G, uw notin G], first order
        rho=F(dw,dv)+((dw-dv)*kap/(dv*(dv-1)) if dv>1 else 0)
        num-=F(du*(du-1)*dv*dw,M*M)*F(dv-dw,dv)         # r_w (1-rho_w), leading part
        den+=rho
    return num/den
def Phi(d,u,v):  # predicted ln P(d-e_u-e_v) - ln P(d)
    M=sum(d); d2=list(d); d2[u]-=1; d2[v]-=1
    return math.log(F(M-1,d[u]*d[v])*p_hat(d,u,v)/(1-p_hat(d2,u,v)))
def selfcheck():
    for d in ([3,3,2,2,4,3,1,2],[4,2,3,3,2,3,3,2],[3]*8,[4,4,3,3,3,3,2,2,2]):
        for u in range(len(d)):  # Euler identity: sum_v N_d(uv) = d_u N(d)
            assert sum(Nedge(d,u,v) for v in range(len(d)) if v!=u)==d[u]*N(tuple(d)),(d,u)
    assert p_exact([3]*8,0,1)==F(3,7) and p_hat([3]*8,0,1)==F(3,7)
    print("selfcheck OK (Euler identity on 4 sequences, regular p exact)")
if __name__=="__main__":
    selfcheck()
    from r56_dp import lnP,G0,G1
    D=int(sys.argv[1])
    for n in map(int,sys.argv[2:]):
        cases={"2low(u,v low)":(lambda b:(b.__setitem__(0,D-1),b.__setitem__(1,D-1)),0,1),
               "2low(u low,v gen)":(lambda b:(b.__setitem__(0,D-1),b.__setitem__(1,D-1)),0,2),
               "4low(u,v low)":(lambda b:[b.__setitem__(i,D-1) for i in range(4)],0,1),
               "cyc3(D-2 x3; u,v)":(lambda b:[b.__setitem__(i,D-2) for i in range(3)],0,1),
               "cyc3(u spec, v gen)":(lambda b:[b.__setitem__(i,D-2) for i in range(3)],0,4)}
        for name,(f,u,v) in cases.items():
            b=[D]*n; f(b)
            if sum(b)%2: b[-1]-=1
            p=p_exact(b,u,v); ph=p_hat(b,u,v); r=float(p/ph-1)
            b2=b[:]; b2[u]-=1; b2[v]-=1
            ex=lnP(b2)-lnP(b); ph_err=ex-Phi(b,u,v); g=ex-(G0(b2)-G0(b))-(G1(b2)-G1(b))
            print(f"D={D} n={n} {name:20s} (p/p_hat-1)n^2/D={r*n*n/D:+.3f}  (step-Phi)n^2/D={ph_err*n*n/D:+.3f}  (step-dG01)n^2/D={g*n*n/D:+.3f}",flush=True)

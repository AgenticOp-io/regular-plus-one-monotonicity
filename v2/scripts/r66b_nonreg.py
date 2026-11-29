# Where the switching route stops for a NON-regular base b = (D-1 at u,v ; D elsewhere): exact P_b(uv) via the r56 DP versus the
# first-order value from the closed identity (rho_w ~ d_w/d_v):  p_hat = d_u d_v/(M-d_u).  Also dlnP for the NEXT M-changing step b -> b-e_u-e_v.
# Needed for the step: N(b'')/N(b) = P_b(uv)/(1-P_{b''}(uv)); ln needs P_b(uv) to ABSOLUTE accuracy ~ D/n^2 * P_b(uv), i.e. relative D/n^2.
import sys, math
from fractions import Fraction as F
from r56_dp import count
def p_uv(d,u,v):
    # P_d(uv): process u first; S = neighbours of u, v in S, other d_u-1 neighbours among W (all vertices except u,v; assumed equal degrees w0)
    n=len(d); W=[i for i in range(n) if i not in(u,v)]; assert len({d[i] for i in W})==1
    k=d[u]-1; tot=0
    r=[d[i] for i in W]; res=[d[v]-1]+[r[0]-1]*k+[r[0]]*(len(W)-k)
    tot=math.comb(len(W),k)*count(res)   # u removed with all its edges
    return F(tot,count(d))
for D in map(int,sys.argv[1].split(',')):
    for n in map(int,sys.argv[2:]):
        if n*D%2 or n<D+4: continue
        b=[D]*n; b[0]=b[1]=D-1
        p=p_uv(b,0,1); M=sum(b); ph=F(b[0]*b[1],M-b[0])
        print(D,n,"p=%.6g  p/p_hat-1: *n=%.3f *n^2=%.3f"%(float(p),float(p/ph-1)*n,float(p/ph-1)*n*n),flush=True)

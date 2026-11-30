# r76: edge probability P_d(uv) on bases WITH degree-1/2 vertices (no lower degree bound), exact r56 DP via r67b Euler identity.
# Claim (r76 Thm P''): if the SWITCH endpoint has degree >= cD, p_hat with the roles oriented (degree-sum at the other endpoint,
# 2-switch compared at the big endpoint) has relative error O((1+sbar)D/n^2) whatever the other degrees are.
# r67b's script p_hat(d,a,b) = degree sum at a, switch at b.  So for pair (big h, low l) the r76 formula is p_hat(d,l,h).
# usage: python -I r76_lowdeg.py D n1 n2 ...
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from r67b_pair import N, p_exact, p_hat, Nedge
import itertools

def brute_N(d):  # all simple graphs with degree sequence d (tiny n only)
    n=len(d); pairs=list(itertools.combinations(range(n),2)); m=sum(d)//2; c=0
    for E in itertools.combinations(pairs,m):
        deg=[0]*n
        for a,b in E: deg[a]+=1; deg[b]+=1
        c+= deg==list(d)
    return c

def r62_zcheck():
    # r62 identity misses graphs G' (degree d+e_u-e_v) with K'=codeg+1{uv}=d_u+1: N(d')(1-P'(K'=d_u+1)) = N(d) E_d[(d_v-K)/(d_u+1-K)].
    # Smallest witness: d=(u0,x2,y2) has N=0 but d'=(1,1,2) has N=1 (u's only neighbour is y=v).
    assert brute_N([0,2,2])==0 and brute_N([1,1,2])==1
    print("r62 boundary term check OK: N(0,2,2)=0 but N(1,1,2)=1")

def p76(d,u,v):
    # r76 formula: switch at the larger-degree endpoint b, degree sum at a; if d_b==1 add the first-order z term
    # Z1 = d_a M2 (M+M2)/M^3 (z_w = P(aw,bw)+sum_y P(aw,by,yw)); then den = 1+sum_w rho_w = M-d_a exactly.
    a,b=(u,v) if d[u]<=d[v] else (v,u)
    p=p_hat(d,a,b)
    if d[b]==1:
        M=sum(d); M2=sum(x*(x-1) for x in d)
        p-=F(d[a]*M2*(M+M2),M**3)/(M-d[a])
    return p

def Phi76(d,u,v):  # predicted ln P(d-e_u-e_v)-ln P(d), (E3) with p76 on d and d''
    import math
    M=sum(d); d2=list(d); d2[u]-=1; d2[v]-=1
    q=p76(d2,u,v) if min(d2[u],d2[v])>0 else 0
    return math.log(F(M-1,d[u]*d[v])*p76(d,u,v)/(1-q))

def selftest():
    # two degree-1 vertices: exact identity P(ab)(M-1)=1-Q (Q=P(N(a)=N(b) or N(a)~N(b))), so p76 must be close; brute-force sanity
    d=[1,1,2,2,3,3]; assert brute_N(d)==N(tuple(d)); print("DP==brute on",d)

def base(n,D,frac1,frac2):
    # n1 vertices of degree 1, n2 of degree 2, rest degree D; vertex 0 is degree D (big), last vertex low.
    n1=int(round(frac1*n)); n2=int(round(frac2*n)); b=[D]*(n-n1-n2)+[2]*n2+[1]*n1
    if sum(b)%2: b[1]-=1
    return b

if __name__=="__main__":
    r62_zcheck(); selftest()
    from r56_dp import lnP,G0,G1
    D=int(sys.argv[1])
    fams=[("1/4 deg1",0.25,0.0),("1/2 deg1",0.5,0.0),("1/4 deg2",0.0,0.25),("1/4 deg1+1/4 deg2",0.25,0.25)]
    for n in map(int,sys.argv[2:]):
        for name,f1,f2 in fams:
            b=base(n,D,f1,f2); hi=0; lo=n-1; lo2=n-2; mid=2
            p=p_exact(b,hi,lo)
            e_new=float(p/p_hat(b,lo,hi)-1)     # r76 orientation (switch at big endpoint)
            e_old=float(p/p_hat(b,hi,lo)-1)     # r67b orientation (switch at low endpoint): z first order
            ph=p_exact(b,hi,mid); e_hh=float(ph/p_hat(b,mid,hi)-1)  # both big
            pl=p_exact(b,lo,lo2); e_ll=float(pl/p_hat(b,lo,lo2)-1)  # both low: outside the theorem
            sb=sum(abs(x-D) for x in b)/n
            k=n*n/D
            e_ll76=float(pl/p76(b,lo,lo2)-1)
            st=[]  # M-changing steps d -> d-e_u-e_v: exact minus Phi76, exact minus d(G0+G1)
            for (x,y) in ((hi,lo),(lo,lo2),(hi,mid)):
                b2=b[:]; b2[x]-=1; b2[y]-=1
                ex=lnP(b2)-lnP(b)
                st.append(f"{(ex-Phi76(b,x,y))*k:+7.3f}/{(ex-(G0(b2)-G0(b))-(G1(b2)-G1(b)))*k:+7.3f}")
            print(f"D={D} n={n:2d} {name:18s} sbar={sb:.2f} | hi-lo r76 {e_new*k:+7.3f} r67b-orient {e_old*k:+8.3f} | hi-hi {e_hh*k:+7.3f} | lo-lo p_hat {e_ll*k:+8.3f} p76 {e_ll76*k:+7.3f} | step-Phi76/step-dG01 hi-lo,lo-lo,hi-hi {' '.join(st)}   (x n^2/D)",flush=True)

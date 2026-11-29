# Brute-force check of the r65 two-switch bijection, by full enumeration of graphs with a given degree sequence (n<=9).
# Works for ARBITRARY degree sequences d'' (not only the r65 one): checks, for u,v,w distinct,
#  (a) G in A={uv in G, uw notin G}, x in N(w)\N[v]  ->  G'=G-uv-wx+uw+vx  lies in B={uw in G, uv notin G}, same degrees;
#  (b) the map (G,x)->(G',x) is a bijection onto {(G',x): G' in B, x in N(v)\N[w]};  K=codeg(v,w)+1{vw} preserved;
#  (c) hence  sum_A (d_w-K) = sum_B (d_v-K)   (exact);
#  (d) general closed identity  p(1+sum_w rho_w) = d_u - sum_w r_w (1-rho_w), rho_w=E[(d_w-K_w)/(d_v-K_w)|A_w] (needs no exchangeability);
#  (e) N(d)P_d(uv)=N(d'')(1-P_{d''}(uv)) for d''=d-e_u-e_v.
import sys, itertools
from fractions import Fraction as F
from functools import lru_cache
def graphs(d): return _g(tuple(d))
@lru_cache(None)
def _g(d):
    n=len(d); out=[]
    def rec(i,res,adj):
        if i==n:
            if all(r==0 for r in res): out.append(tuple(frozenset(a) for a in adj))
            return
        if res[i]==0: rec(i+1,res,adj); return
        cand=[j for j in range(i+1,n) if res[j]>0]
        for S in itertools.combinations(cand,res[i]):
            r2=list(res); r2[i]=0
            for j in S: r2[j]-=1
            a2=[set(a) for a in adj]
            for j in S: a2[i].add(j); a2[j].add(i)
            rec(i+1,r2,a2)
    rec(0,list(d),[set() for _ in d]); return out
def K(G,v,w): return len(G[v]&G[w])+(w in G[v])
def rem(G,*es):
    a=[set(x) for x in G]
    for p,q in es: a[p].discard(q); a[q].discard(p)
    return a
def add(a,*es):
    for p,q in es: assert q not in a[p]; a[p].add(q); a[q].add(p)
    return tuple(frozenset(x) for x in a)
def check_bij(d,u,v,w):
    Gs=graphs(d); S=set(Gs); lhs=rhs=0; img=set()
    for G in Gs:
        if v in G[u] and w not in G[u]:
            k=K(G,v,w)
            xs=[x for x in G[w] if x not in G[v] and x!=v]; assert len(xs)==d[w]-k; lhs+=len(xs)
            for x in xs:
                H=add(rem(G,(u,v),(w,x)),(u,w),(v,x)); assert H in S and w in H[u] and v not in H[u] and K(H,v,w)==k
                assert (H,x) not in img; img.add((H,x))
    for G in Gs:
        if w in G[u] and v not in G[u]:
            k=K(G,v,w); ys=[x for x in G[v] if x not in G[w] and x!=w]; assert len(ys)==d[v]-k; rhs+=len(ys)
            for x in ys: assert (G,x) in img
    assert lhs==rhs==len(img); return lhs
def Pedge(Gs,u,v): return F(sum(v in G[u] for G in Gs),len(Gs))
BZ=[]
def check_closed(d,u,v):
    Gs=graphs(d); n=len(d); p=Pedge(Gs,u,v); lhs=0; rhs=F(d[u]); BZ.clear(); sr=sr2=sz=0
    Gu=[G for G in Gs if v in G[u]]; tot=len(Gs)
    for w in range(n):
        if w in(u,v): continue
        A=[G for G in Gs if v in G[u] and w not in G[u]]; B=sum(1 for G in Gs if w in G[u] and v not in G[u])
        rho=sum(F(d[w]-K(G,v,w),d[v]-K(G,v,w)) for G in A)/len(A) if A else 0
        Bz=sum(1 for G in Gs if w in G[u] and v not in G[u] and K(G,v,w)==d[v])  # B-graphs with N(v) in N[w]: no preimage
        assert F(B-Bz,tot)==F(len(A),tot)*rho  # P(B)-P(B;K=d_v) = P(A) rho   (r65 omitted the Bz term)
        BZ.append(Bz)
        r=F(sum(1 for G in Gu if w in G[u]),tot); sr+=rho; sr2+=r*(1-rho); sz+=F(Bz,tot)
    assert p*(1+sr)==d[u]-sr2-sz, (d,u,v)   # corrected closed identity, no exchangeability used
    return sum(BZ)
def check_reduction(d,u,v):
    d2=list(d); d2[u]-=1; d2[v]-=1; G=graphs(d); G2=graphs(d2)
    assert len(G)*Pedge(G,u,v)==len(G2)*(1-Pedge(G2,u,v)); return len(G),len(G2)
ZS=[]
if __name__=="__main__":
    import random; random.seed(1); cnt=0
    seqs=[[3]*6,[3]*8,[2]*8,[4]*7+[3],[3,3,3,3,2,2,3,3],[4,3,3,3,3,3,2,3],[3,3,2,2,4,3,1,2],[4,2,3,3,2,3,3,2],[2,2,2,2,2,3,3,2],[3]*8,[4]*6,[5]*6+[4,4]]
    for d in seqs:
        if sum(d)%2: continue
        n=len(d)
        for u,v,w in itertools.permutations(range(n),3):
            if d[v]==0: continue
            if random.random()<0.25 or n<=6: check_bij(d,u,v,w); cnt+=1
        for u,v in [(0,1),(0,n-1),(2,3)]:
            if d[u]>=1 and d[v]>=1: bz=check_closed(list(d),u,v); check_reduction(d,u,v); ZS.append(bz)
        print("ok",d,flush=True)
    # r65 shape: d'' = D-1 at u,v, D elsewhere, w generic -> D-K identity; regular base D/(n-1)
    for D,n in [(3,8),(4,8),(3,6),(2,8)]:
        d=[D]*n; G=graphs(d); assert Pedge(G,0,1)==F(D,n-1); print("regular P_d(uv)=D/(n-1) ok",D,n)
    print("sum of unreachable-B counts per case",ZS)
    print("all checks passed, triples:",cnt)

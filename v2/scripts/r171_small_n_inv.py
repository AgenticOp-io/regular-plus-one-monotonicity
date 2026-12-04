# Exact check of rem:small-n-inv (n=6, D=2): intervals over p in {1/4,1/3,1/2,2/3,3/4}.
from fractions import Fraction as F
from itertools import combinations, product
n=6; V=range(n); E=list(combinations(V,2)); idx={e:i for i,e in enumerate(E)}
def mask(es): 
    m=0
    for e in es: m|=1<<idx[tuple(sorted(e))]
    return m
# all simple 2-regular graphs on 6 labelled vertices
cands=[c for c in combinations(range(15),6) if all(sum(1 for i in c if v in E[i])==2 for v in V)]
masks=[sum(1<<i for i in c) for c in cands]; assert len(masks)==70
def is_c3c3(m):
    es=[E[i] for i in range(15) if m>>i&1]
    # connected? 
    adj={v:set() for v in V}
    for a,b in es: adj[a].add(b); adj[b].add(a)
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)<6
c33=[m for m in masks if is_c3c3(m)]; c6=[m for m in masks if not is_c3c3(m)]
assert (len(c6),len(c33))==(60,10)
def a_of(g,p):
    # E[1/N | g subset G*]: free edges are the other 9 independent Bernoulli(p)
    free=[i for i in range(15) if not g>>i&1]; tot=F(0)
    for bits in product([0,1],repeat=9):
        G=g
        w=F(1)
        for b,i in zip(bits,free):
            if b: G|=1<<i; w*=p
            else: w*=1-p
        N=sum(1 for m in masks if m&G==m)
        tot+=w/N
    return tot
def pN1(p):
    tot=F(0)
    for bits in product([0,1],repeat=15):
        G=sum(b<<i for i,b in enumerate(bits)); k=sum(bits)
        if any(m&G==m for m in masks): tot+=p**k*(1-p)**(15-k)
    return tot
lo=[9,9,9,9]; hi=[0,0,0,0]
for p in [F(1,4),F(1,3),F(1,2),F(2,3),F(3,4)]:
    a6=a_of(c6[0],p); a33=a_of(c33[0],p); abar=(60*a6+10*a33)/70
    cn=pN1(p)/(70*p**6)
    r=[a6/a33, a33/abar, a6/cn, a33/cn]
    print(p, [round(float(x),4) for x in r], 'abar==cn', abar==cn)
    for i,x in enumerate(r): lo[i]=min(lo[i],float(x)); hi[i]=max(hi[i],float(x))
print('ranges a6/a33, a33/abar, a6/cn, a33/cn:'); 
for l,h in zip(lo,hi): print(round(l,4),round(h,4))

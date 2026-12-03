# r102: zeros of g_{F,H}(x)=E_sigma x^{|sigma F cap H|} for fixed L-regular pair (F,H) (sigma-relabelling, r92c 6.1)
import itertools, random, numpy as np
from collections import Counter
def pm(n):
    p=list(range(n)); random.shuffle(p); return {frozenset((p[2*i],p[2*i+1])) for i in range(n//2)}
def nu(n,L):
    while True:
        F=set(); ok=True
        for _ in range(L):
            M=pm(n)
            if M&F: ok=False;break
            F|=M
        if ok: return F
def g(n,F,H):
    c=Counter(sum(frozenset((s[a],s[b])) in H for a,b in map(tuple,F)) for s in itertools.permutations(range(n)))
    N=sum(c.values()); return np.array([c.get(k,0)/N for k in range(max(c)+1)])
random.seed(1)
for n,L in [(8,2),(8,3),(10,2)]:
    r=[]
    for _ in range(12 if n==8 else 3):
        co=g(n,nu(n,L),nu(n,L)); z=np.roots(co[::-1]); r.append(min(abs(z-1))*L/n)
    assert all(np.isfinite(r))
    print(n,L,"min rho_L/n per pair: min %.3f med %.3f"%(min(r),sorted(r)[len(r)//2]))

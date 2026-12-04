# Check: for U = union of l disjoint perfect matchings of K_n (N=l n/2 edges),
# N^k/k! * exp(-4k(k-1)/n) <= m_k(U) <= N^k/k!  (k <= n/8), by exact enumeration.
import itertools, math, random
def pm_union(n, l, rng):
    while True:
        edges=set(); ok=True
        for _ in range(l):
            for _t in range(1000):
                p=list(range(n)); rng.shuffle(p)
                m={tuple(sorted((p[2*i],p[2*i+1]))) for i in range(n//2)}
                if not (m & edges): edges|=m; break
            else: ok=False
        if ok: return sorted(edges)
def mk(edges,k):
    c=0
    def rec(start,used,left):
        nonlocal c
        if left==0: c+=1; return
        for i in range(start,len(edges)):
            a,b=edges[i]
            if a in used or b in used: continue
            rec(i+1,used|{a,b},left-1)
    rec(0,frozenset(),k); return c
rng=random.Random(1); bad=0; worst=0
for n,l in [(8,1),(8,2),(8,3),(12,2),(12,4),(16,3),(16,5),(20,4)]:
    E=pm_union(n,l,rng); N=len(E)
    for k in range(1,n//8+1+2):
        m=mk(E,k); up=N**k/math.factorial(k)
        lo=up*math.exp(-4*k*(k-1)/n) if k<=n//8 else 0
        if m>up+1e-9 or m<lo-1e-9: bad+=1; print("VIOLATION",n,l,k,m,lo,up)
        worst=max(worst,-math.log(m/up)*n/(k*k))
print("violations:",bad,"max -log(m/up)*n/k^2 =",round(worst,3),"(bound 4)")
# the old (false) identity at n=4, l=2 (4-cycle): actual vs formula
E=[(0,1),(1,2),(2,3),(0,3)]; print("n=4 l=2 k=2 actual",mk(E,2),"old formula",2**2/2*(4*2)/4)

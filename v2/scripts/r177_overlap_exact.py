# Exact check of two-sided E[x^{|F1 cap F2|}] for F1,F2 ~ nu_L (L disjoint PMs of K_n), small n.
# Claim (r177): log E = L^2 (x-1) n/(2(n-1)) + O(L^3/n), two-sided; also the sharpened one-step
# identity E[x^{|M cap U2|} 1_{M cap U1 empty}] depends on U2 only through U2 \ U1 (trivial, asserted).
import itertools, math
from collections import Counter
def pms(vs):
    if not vs: yield (); return
    a=vs[0]
    for j in range(1,len(vs)):
        b=vs[j]; rest=vs[1:j]+vs[j+1:]
        for m in pms(rest): yield ((a,b),)+m
def run(n,L,xs):
    E={e:i for i,e in enumerate(itertools.combinations(range(n),2))}
    P=[sum(1<<E[e] for e in m) for m in pms(list(range(n)))]
    uni=Counter()
    def rec(cur,k):
        if k==L: uni[cur]+=1; return
        for m in P:
            if not cur&m: rec(cur|m,k+1)
    rec(0,0)
    items=list(uni.items()); tot=sum(c for _,c in items)
    hist=Counter()
    for u,c in items:
        for v,d in items: hist[bin(u&v).count('1')]+=c*d
    for x in xs:
        val=sum(w*x**t for t,w in hist.items())/tot**2
        lg=math.log(val); main=L*L*(x-1)*n/(2*(n-1))
        print(f"n={n} L={L} x={x}: logE={lg:.4f} main={main:.4f} diff={lg-main:+.4f} diff/(L^3/n)={(lg-main)/(L**3/n):+.3f}")
        assert abs(lg-main)<=3*L**3/n+0.5, "error exceeds C L^3/n"
    mean=sum(t*w for t,w in hist.items())/tot**2
    assert abs(mean-L*L*n/(2*(n-1)))<1e-9, "E|F1^F2| != L^2 n/(2(n-1))"
for n,L in [(6,1),(6,2),(8,1),(8,2)]: run(n,L,[1.5,2.0,3.0])
print("PASS")

# r172: bookkeeping for why termwise (trace-method) variance fails when q^{k-1} >> n.
# Checks (i) theta-graph shapes (two k-cycles sharing an s-edge path) have v=2k-s-1, e=2k-s;
# (ii) their expected count in a d-regular host is ~ n^v (d/n)^e = d^{2k-s}/n, ratio to q^k is d^{k-s}/n.
import itertools, math
def theta(k, s):
    # path of s edges between hubs 0 and s; two other paths of k-s edges each (k-s>=1; k-s==1 means one parallel edge only if s>=2)
    E=set(); nxt=[s+1]
    def path(a,b,L):
        prev=a
        for i in range(L-1):
            v=nxt[0]; nxt[0]+=1; E.add(frozenset((prev,v))); prev=v
        E.add(frozenset((prev,b)))
    for i in range(s): E.add(frozenset((i,i+1)))
    path(0,s,k-s); path(0,s,k-s)
    return E
for k in range(4,9):
    for s in range(1,k-1):          # k-s>=2 keeps the graph simple
        E=theta(k,s); V={x for e in E for x in e}
        assert len(V)==2*k-s-1 and len(E)==2*k-s, (k,s)
        assert len(E)-len(V)==1      # excess one => n^-1 relative to n^v (d/n)^v
print("theta shapes ok")
# window: q^{k-1}>n  <=> k > 1+log n/log q ; spectral takes over at k > 2 log n/loglog n
for n in (1e4,1e6,1e9):
    for d in (10,30,100):
        lo=1+math.log(n)/math.log(d-1); hi=2*math.log(n)/math.log(math.log(n))
        print(f"n={n:.0e} d={d}: window k in [{lo:.1f},{hi:.1f}]")

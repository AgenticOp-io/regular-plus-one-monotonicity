"""r88: Hypothesis R via one-edge weighted switching. Run: python -I scripts/r88_hypR.py
Part 1: exact Fraction brute force of the switching identity and every intermediate inequality (n=10,12).
Part 2: explicit-constant evaluation of the per-edge bound A0 over the regime (Fractions)."""
import random, itertools, math
from fractions import Fraction as Fr

def pms(vs):
    if not vs: yield {}; return
    a=vs[0]
    for i in range(1,len(vs)):
        b=vs[i]; rest=vs[1:i]+vs[i+1:]
        for m in pms(rest): d=dict(m); d[a]=b; d[b]=a; yield d

def rgraph(n,D,rng,forbid=()):
    deg=[0]*n; E=set(); pairs=list(itertools.combinations(range(n),2)); rng.shuffle(pairs)
    for a,b in pairs:
        if (a,b) in forbid or deg[a]>=D or deg[b]>=D or rng.random()<0.5: continue
        E.add((a,b)); deg[a]+=1; deg[b]+=1
    return E,max(deg+[0])

def key(a,b): return (a,b) if a<b else (b,a)

def trial(n,Lu,Lf,y,rng,allM):
    U,L=rgraph(n,Lu,rng); F,L1=rgraph(n,Lf,rng,forbid=U)
    sup=[m for m in allM if all(key(a,m[a]) not in U for a in m)]
    ed=lambda m:{key(a,m[a]) for a in m}
    w=[y**len(ed(m)&F) for m in sup]; Z=sum(w)
    # B1 for every g not in U
    N=n
    for g in itertools.combinations(range(n),2):
        if g in U: continue
        pg=sum(wi for m,wi in zip(sup,w) if m[g[0]]==g[1])/Z
        assert pg<=Fr(9,N-2-2*L),(pg,)
    # pick e=uv not in U, F
    cand=[g for g in itertools.combinations(range(n),2) if g not in U and g not in F]
    if not cand: return
    e=rng.choice(cand); u,v=e
    p=sum(wi for m,wi in zip(sup,w) if m[u]==v)/Z
    # identity: p*E[S|e in M]=(1-p)(1-delta)
    lhs=Fr(0)
    xs=[]
    for m,wi in zip(sup,w):
        if m[u]!=v: continue
        S=Fr(0); X=len(ed(m)&F)  # e not in F so X=|(M-e) cap F|
        for a in range(n):
            if a in (u,v): continue
            b=m[a]
            if key(u,a) in U or key(v,b) in U: continue
            ap=(key(u,a) in F)+(key(v,b) in F)-(key(a,b) in F)
            S+=y**ap
        lhs+=wi*S/Z
        # S bounds (B5)
        Adm=sum(1 for a in range(n) if a not in (u,v) and key(u,a) not in U and key(v,m[a]) not in U)
        assert S>=n-2-2*L-2*L1-2*X and S<=n-2+16*L1+2*X
        xs.append((wi,X))
    rhs=Fr(0)
    for m,wi in zip(sup,w):
        if m[u]==v: continue
        if key(m[u],m[v]) not in U: rhs+=wi/Z
    assert lhs==rhs,(lhs,rhs)
    if p>0:
        pm=sum(wi for wi,_ in xs)/Z  # = p
        assert pm==p
        xbar=sum(wi*X for wi,X in xs)/ (p*Z)
        # B4 on K_{n-2}: |F'| <= (n-2)L1/2 edges each p<=9/(n-4-2L)
        if n-4-2*L>0: assert xbar<=Fr(9*(n-2)*L1,2*(n-4-2*L))
    # B3: delta(1-p) <= nL*81/((n-2-2L)(n-4-2L))
    if n-4-2*L>0:
        dl=sum(wi/Z for m,wi in zip(sup,w) if m[u]!=v and key(m[u],m[v]) in U)
        assert dl<=Fr(81*n*L,(n-2-2*L)*(n-4-2*L))

def part1():
    rng=random.Random(88); cnt=0
    for n,trials in ((10,60),(12,12)):
        allM=list(pms(list(range(n))))
        for _ in range(trials):
            for y in (Fr(1,2),Fr(1),Fr(2),Fr(3)):
                trial(n,1,rng.choice([1,2]),y,rng,allM); cnt+=1
        for _ in range(trials//3):
            trial(n,2,2,Fr(3),rng,allM); cnt+=1   # L=2: n-4-2L small, B2-types skipped
    print("part1 ok, trials:",cnt)

def A0(n,L):
    """explicit per-edge constant: n^2/L * bound on |dlnZ - (y-1)/(n-1)| for y in [1/2,3], U deg<=L, F1 deg<=2L=L1."""
    L1=2*L; n=Fr(n); L=Fr(L)
    d1=n-2-2*L; d2=n-4-2*L
    assert d2>0
    xbar=9*(n-2)*L1/(2*d2)
    p_cr=9/d1
    dmax=(81*n*L/(d1*d2))/(1-p_cr)
    sL=n-2-2*L-2*L1-2*xbar; sU=n-2+16*L1+2*xbar
    pU=1/(sL+1-dmax); pL=(1-dmax)/(sU+1); pb=1/(n-1)
    dp=max(pU-pb,pb-pL)
    t2=4*pU*pU/(1-2*pU)            # |ln(1+t)-t|<=t^2/(1-|t|)... <=t^2/(1-2pU)
    return (2*dp+t2)*n*n/L

def part2():
    worst=0
    for n in [10**6,4*10**6,10**8,10**10,10**14]:
        Lmax=int(math.isqrt(n))//2
        for L in sorted({1,2,10,Lmax//100 or 1,Lmax//10 or 1,Lmax}):
            a=A0(n,L); worst=max(worst,a)
            assert a<=420,(n,L,float(a))
    print("part2 ok: max A0 over grid = %.2f (asserted <=420)"%float(worst))

part1(); part2()

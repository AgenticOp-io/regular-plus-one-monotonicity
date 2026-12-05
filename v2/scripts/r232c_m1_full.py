# r232c: exact finite-n evaluation of sum_{r<=4} kappa_r(R_6(Y))/r! for IM25 Thm 1.2 at K_n, d=L*1, delta=0.
# R_6 = sum_{l=3}^6 c_l sum_e Z_e^l, Z_{jk}=Y_j+Y_k, Y Gaussian, Cov = (Lam((n-2)I+J))^{-1}.
# Edge covariances (r232b): same s=2/(Lam(n-1)), share a=(n-3)/(Lam(n-1)(n-2)), disjoint b=-2/(Lam(n-1)(n-2)).
# kappa_r = sum over ordered edge tuples, grouped by vertex-equality pattern (count ff(n,v)/2^r); the joint cumulant
# of Gaussian powers is an integer polynomial in (s,a,b) by exact Isserlis recursion. Lambda scales out: total
# degree sum(l)/2 in covariances gives Lam^{-sum(l)/2}. All arithmetic exact (python ints / sympy rationals).
import itertools, functools, sympy as sp
from fractions import Fraction
n, lam = sp.symbols('n lambda', positive=True)
Lam = lam*(1-lam)
S0 = 2/(n-1); A0 = (n-3)/((n-1)*(n-2)); B0 = -2/((n-1)*(n-2))
z = sp.symbols('z')
ser = sp.series(sp.log(1+lam*(sp.exp(sp.I*z)-1)), z, 0, 7).removeO()
c = {l: sp.simplify(ser.coeff(z, l)) for l in range(2, 7)}
assert sp.simplify(c[2]+Lam/2)==0 and sp.simplify(c[3]+sp.I*(1-2*lam)*Lam/6)==0
assert sp.simplify(c[4]-(1-6*Lam)*Lam/24)==0
def ff(m,v):
    r=1
    for i in range(v): r*= (m-i)
    return r
def partitions(k):
    def rec(i,mx,cur):
        if i==k: yield tuple(cur); return
        for v in range(mx+2): yield from rec(i+1,max(mx,v),cur+[v])
    yield from rec(0,-1,[])
def setparts(items):
    if not items: yield []; return
    f,rest=items[0],items[1:]
    for p in setparts(rest):
        yield [[f]]+p
        for i in range(len(p)): yield p[:i]+[[f]+p[i]]+p[i+1:]
IDX={'S':0,'A':1,'B':2}
def padd(p,q,m=1):
    r=dict(p)
    for k,v in q.items():
        r[k]=r.get(k,0)+m*v
        if r[k]==0: del r[k]
    return r
def pmul(p,q):
    r={}
    for k1,v1 in p.items():
        for k2,v2 in q.items():
            k=(k1[0]+k2[0],k1[1]+k2[1],k1[2]+k2[2]); r[k]=r.get(k,0)+v1*v2
    return {k:v for k,v in r.items() if v}
def make_moment(M):
    r=len(M)
    @functools.lru_cache(None)
    def mom(a):
        if sum(a)%2: return {}
        if sum(a)==0: return {(0,0,0):1}
        i=next(j for j in range(r) if a[j]>0)
        a1=list(a); a1[i]-=1
        tot={}
        for k in range(r):
            if a1[k]==0: continue
            a2=list(a1); a2[k]-=1
            mono=[0,0,0]; mono[IDX[M[i][k]]]=1
            tot=padd(tot,pmul({tuple(mono):a1[k]},mom(tuple(a2))))
        return tot
    return mom
def cumulant(M, ls, mom):
    r=len(ls); tot={}
    for p in setparts(list(range(r))):
        t={(0,0,0):(-1)**(len(p)-1)*sp.factorial(len(p)-1)}
        t={k:int(v) for k,v in t.items()}
        for blk in p:
            e=[0]*r
            for i in blk: e[i]=ls[i]
            t=pmul(t,mom(tuple(e)))
        tot=padd(tot,t)
    return tot
def counts(r):
    d={}
    for pat in partitions(2*r):
        ed=[(pat[2*i],pat[2*i+1]) for i in range(r)]
        if any(x==y for x,y in ed): continue
        v=max(pat)+1
        M=tuple(tuple('S' if set(ed[i])==set(ed[j]) else ('A' if len(set(ed[i])&set(ed[j]))==1 else 'B') for j in range(r)) for i in range(r))
        d[M]=d.get(M,0)+ff(n,v)
    return {M:sp.Rational(1,2**r)*sp.expand(v) for M,v in d.items()}
total=0; res={}
for r in range(1,5):
    cnt=counts(r); moms={M:make_moment(M) for M in cnt}
    for ls in itertools.combinations_with_replacement(range(3,7),r):
        if sum(ls)%2: 
            res[(r,ls)]=0; continue          # odd total degree: all cumulants vanish
        mult=len(set(itertools.permutations(ls)))
        coef=sp.prod([c[l] for l in ls])/Lam**(sum(ls)//2)
        acc=0
        for M,ct in cnt.items():
            k=cumulant(M,ls,moms[M])
            if k: acc+=ct*sum(v*S0**i*A0**j*B0**kk for (i,j,kk),v in k.items())
        acc=sp.cancel(sp.together(acc*mult/sp.factorial(r)))
        L=sp.simplify(coef*sp.limit(acc,n,sp.oo))
        res[(r,ls)]=L
        print(r,ls,"limit:",L,flush=True)
Ltot=sp.simplify(sum(res.values()))  # finite sum of termwise limits
print("TOTAL limit",Ltot)
assert sp.simplify(Ltot-(-sp.Rational(1,6)-1/(12*Lam)))==0
nz=[k for k,v in res.items() if sp.simplify(v)!=0]
print("nonzero limit terms:",nz)
assert set(nz)<={(1,(4,)),(2,(3,3))}
print("PROVED-EXACT: sum_{r<=4} kappa_r/r! -> c_1")

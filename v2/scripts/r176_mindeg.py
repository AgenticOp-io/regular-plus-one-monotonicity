# Necessary condition for (U_k): P(N_k(X)>=1) -> 1 forces min-degree >= k, i.e. n*P(Bin(n-1,p)<k) small.
from math import lgamma, log, exp, sqrt
def logpmf(n,p,j): return lgamma(n+1)-lgamma(j+1)-lgamma(n-j+1)+j*log(p)+(n-j)*log(1-p)
def exp_low(n,k,eps):  # expected number of vertices with degree<k in G(n,(1+eps)k/n)
    p=(1+eps)*k/n; return n*sum(exp(logpmf(n-1,p,j)) for j in range(k))
def eps_min(n,k):  # smallest eps with expected #low-degree vertices <= 1/10
    lo,hi=0,2.0
    for _ in range(80):
        m=(lo+hi)/2
        if exp_low(n,k,m)>0.1: lo=m
        else: hi=m
    return hi
# fixed k, fixed eps: expected number of deficient vertices grows linearly in n
for k in (3,10,30):
    for eps in (0.5,1.0,3.0):
        a,b=exp_low(10**4,k,eps),exp_low(10**6,k,eps)
        assert a>0 and 50<b/a<300, (k,eps,a,b)  # linear in n: fraction of deficient vertices is a positive constant
# Chernoff scale is sharp: eps_min ~ sqrt(2 log n/k) for k >> log n
for n in (10**6,10**9):
    for k in (10**3,10**4,10**5):
        r=eps_min(n,k)/sqrt(2*log(n)/k); print(n,k,round(r,3)); assert 0.6<r<1.1
print("ok")

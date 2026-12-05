# sanity only: -S(f) vs n/delta using lgamma
from math import lgamma,log
def h(m): return lgamma(m+1)-lgamma(m/2+1)-m/2*log(2)
def f(g,n): return h(g*n)-n*lgamma(g+1)
for n in (10**4,10**6):
  for d in (10,30):
    S=f(d+2,n)-f(d+1,n)-f(d,n)+f(d-1,n); r=-S/(n/d); print(n,d,r); assert 0.8<r<1.1

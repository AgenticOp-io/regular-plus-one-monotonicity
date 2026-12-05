# Exact check of the leading-order prefactor algebra (no asymptotic claim).
# Config prefactor P(g) = (g n - 1)!! / (g!)^n ; E_g Y = (n-1)!! * P(g-1)/P(g) (times subexp corrections).
# Compare log-ratio L(g) := log[(n-1)!! P(g-1)/P(g)] with the paper's claimed n log(n/delta).
from fractions import Fraction
import math
def dfact(m):  # (m-1)!! for even m, via log-gamma (float only for the sanity print)
    # (m-1)!! = m! / (2^{m/2} (m/2)!)
    return math.lgamma(m+1) - (m//2)*math.log(2) - math.lgamma(m//2+1)
def logP(g, n):
    return dfact(g*n) - n*math.lgamma(g+1)
def logE(g, n):
    return dfact(n) + logP(g-1, n) - logP(g, n)
for n in [10**4, 10**6, 10**8]:
    for d in [10, 30]:
        r = logE(d+2, n) - logE(d, n)
        print(n, d, round(r, 3), "n/d=", round(n/d,3), "paper n log(n/d)=", round(n*math.log(n/d),1))

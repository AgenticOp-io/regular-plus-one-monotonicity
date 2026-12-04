# r173: compare exact pairing-model log ratio with the one-loop guess -0.5 log(1-th), th=(d-1)u^2, u=(1-eps)/(eps d). Run: python -I v2/scripts/r173_fitcheck.py
import sys; sys.path.insert(0,'v2/scripts')
from r173_ratio import *
from math import log
for eps,d,n in ((0.75,8,16),(0.75,12,14),(0.5,12,14),(0.5,8,20),(0.25,8,16)):
    if (n*d)%2: continue
    M=int(round(eps*n*d/2)); e=2*M/(n*d)
    u=(1-e)/(e*d); th=(d-1)*u*u
    print(f"eps={e:.3f} d={d} n={n} logRat={lograt(n,d,M):.5f}  -0.5log(1-th)={-0.5*log(1-th) if th<1 else float('nan'):.5f} th={th:.4f}",flush=True)

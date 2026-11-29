# r66: k-cycle class (D-2 on k vertices) vs D-regular: exact err of G0 and of G0+G1, scaled by n^2/(kD)
import sys
from r56_dp import lnP, G0, G1
for D in map(int,sys.argv[1].split(',')):
    for k in map(int,sys.argv[2].split(',')):
        for n in map(int,sys.argv[3:]):
            if n*D%2: continue
            d=[D]*n; x=d[:]
            for i in range(k): x[i]-=2
            e0=lnP(x)-lnP(d)-(G0(x)-G0(d)); e1=e0-(G1(x)-G1(d))
            print(D,k,n,"err0*n^2/(kD)=%.4f err01*n^2/(kD)=%.4f"%(e0*n*n/(k*D),e1*n*n/(k*D)),flush=True)

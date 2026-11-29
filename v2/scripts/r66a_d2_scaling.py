# r66a: G0-only error of the k-cycle degree class, scaled by n^2 k D^2 and by n^2 k D (is it O(D^2/n^2)? bounded in n?)
import sys
from r56_dp import lnP, G0
for D in map(int,sys.argv[1].split(',')):
    for k in map(int,sys.argv[2].split(',')):
        for n in map(int,sys.argv[3:]):
            if n*D%2: continue
            d=[D]*n; x=d[:]
            for i in range(k): x[i]-=2
            e=lnP(x)-lnP(d)-(G0(x)-G0(d))
            print(D,k,n,"err=%.3e  err*n^2/(kD^2)=%.4f  err*n^2/(kD)=%.4f"%(e,e*n*n/(k*D*D),e*n*n/(k*D)),flush=True)

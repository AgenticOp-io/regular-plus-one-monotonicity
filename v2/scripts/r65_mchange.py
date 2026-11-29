# M-changing step d -> d-e_u-e_v on a D-regular base: exact err and p''=P_{d''}(uv)
import sys, math
from fractions import Fraction
from r56_dp import count, lnP, G0, G1
for D in map(int,sys.argv[1].split(',')):
    for n in map(int,sys.argv[2:]):
        if n*D%2 or n<D+3: continue
        d=[D]*n; x=d[:]; x[0]-=1; x[1]-=1
        err=lnP(x)-lnP(d)-(G0(x)-G0(d))
        # p'' = 1 - p_d N(d)/N(d'') , p_d=D/(n-1)
        p2=1-Fraction(D,n-1)*count(d)/count(x)
        pt=(D-1)**2/(D*(n-2))
        err1=err-(G1(x)-G1(d))
        print(D,n,"err*n^2/D=%.4f"%(err*n*n/D),"(err-dG1)*n^2/D=%.4f"%(err1*n*n/D),"p''=%.6f ptilde=%.6f (p''-pt)n^2/D=%.4f"%(float(p2),pt,(float(p2)-pt)*n*n/D),flush=True)

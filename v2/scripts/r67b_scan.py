# r67b: uniformity scan of the explicit step formulas at large n (no DP): Phi-dG0-dG1 (M-changing) and Psi-dG0 (M-preserving)
# for D up to ~sqrt n, on the cycle-class base (j vertices at D-1, rest D) and on a spread base (half D, half D-1).
# Also: exact-DP check of Psi (M-preserving step) on non-regular bases, small n.   usage: python r67b_scan.py
import mpmath as mp
mp.mp.dps=60
def G0(M,M2,M3): return -M2/(2*M)-M2**2/(4*M**2)
def G1(M,M2,M3): return -M2**2*M3/(2*M**4)+M2**4/(4*M**5)+M3**2/(6*M**3)
def mom(h):  # h: {degree: count}
    M=sum(k*c for k,c in h.items()); M2=sum(k*(k-1)*c for k,c in h.items()); M3=sum(k*(k-1)*(k-2)*c for k,c in h.items())
    return mp.mpf(M),mp.mpf(M2),mp.mpf(M3),mp.mpf(M+M2)
def phat(h,du,dv):
    M,M2,M3,Q=mom(h); T=(Q-du**2-dv**2)-dv*(M-du-dv)
    return du*dv*(1+(du-1)*T/M**2)/(M-du+(M+M2)*T/M**2)
def mv(h,changes):
    h=dict(h)
    for k,dk in changes: h[k]-=1; h[k+dk]=h.get(k+dk,0)+1
    return h
def Phi(h,du,dv):  # M-changing step d -> d-e_u-e_v
    h2=mv(h,[(du,-1),(dv,-1)]); M=mom(h)[0]
    return mp.log((M-1)*phat(h,du,dv)/(du*dv))-mp.log(1-phat(h2,du-1,dv-1)),h2
def Psi(h,du,dv):  # M-preserving step d -> d+e_u-e_v
    M,M2,M3,Q=mom(h); a,b=du+1,dv
    return mp.log(1-(a-b)*du*dv*(M+M2)/M**2/(b*(a-1))),mv(h,[(du,1),(dv,-1)])
def dG(h,h2,G): return G(*mom(h2)[:3])-G(*mom(h)[:3])
if __name__=="__main__":
    for n in (10**4,10**5,10**6):
        for D in (12,int(n**.25),int(n**.5)):
            for name,h,du,dv in (("2spec u,v",{D:n-2,D-1:2},D-1,D-1),("spread u low v high",{D:n//2,D-1:n-n//2},D-1,D)):
                if sum(k*c for k,c in h.items())%2: h=mv(h,[(D,-1)])
                f,h2=Phi(h,du,dv); g0=dG(h,h2,G0); g1=dG(h,h2,G1)
                p,h3=Psi(h,du,dv); q0=dG(h,h3,G0)
                print(f"n={n:.0e} D={D:5d} {name:22s} (Phi-dG0)n^2/D^2={float((f-g0)*n*n/D**2):+.4f}  (Phi-dG01)n^2/D={float((f-g0-g1)*n*n/D):+.4f}  (Psi-dG0)n^2/D={float((p-q0)*n*n/D):+.5f}",flush=True)
    # exact check of Psi on non-regular bases (small n, r56 DP)
    from r56_dp import lnP
    for D in (3,4,5):
        for n in (16,24,32):
            for name,d,u,v in (("u low,v gen",[D-1,D-1]+[D]*(n-2),0,2),("u gen,v low",[D-1,D-1]+[D]*(n-2),2,0),("cyc u,v low",[D-1]*4+[D]*(n-4),0,1)):
                if sum(d)%2: continue
                d2=d[:]; d2[u]+=1; d2[v]-=1
                h={};[h.__setitem__(x,h.get(x,0)+1) for x in d]
                p,_=Psi(h,d[u],d[v]); ex=lnP(d2)-lnP(d)
                print(f"exact D={D} n={n} {name:12s} (step-Psi)n^2/D={float((ex-p)*n*n/D):+.4f}",flush=True)

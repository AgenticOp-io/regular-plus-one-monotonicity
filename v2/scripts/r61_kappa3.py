# r61: tilted 3rd cumulant of t on C=(0,4/(3n+6)] vs rigorous bound 170 n^-4.5 (strong log-concavity, kappa=n^3/8)

import mpmath as mp; mp.mp.dps=30; np=mp
def cum(n,s):
    ag=(n+1)/2; top=4/(3*n+6); c=1/n
    f=lambda t,k:np.exp(-(ag+1)*np.log(t)-1/(2*t)+s*t-(-(ag+1)*np.log(c)-n/2+s*c))*t**k 
    sc=1/n
    M=[mp.quad(lambda u:f(u*sc,0)*sc*(u*sc-c)**k,[0,0.5,1,2,top/sc]) for k in range(4)]
    m0=M[0]; mu=M[1]/m0  # centred about c
    k2=M[2]/m0-mu**2; k3=M[3]/m0-3*mu*M[2]/m0+2*mu**3
    return k2,k3
for n in (100,400,1600):
    for L in (1,10,n//200):
        s=n*L/2; k2,k3=cum(n,s)
        print(n,L,"k2*n^3=%.3f k3*n^5=%.2f bound170n^-4.5/k3=%.1f"%(k2*n**3,k3*n**5,170*n**-4.5/abs(k3)))

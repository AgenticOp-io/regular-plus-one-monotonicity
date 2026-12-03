"""r101: exact structure of Lambda(S): CS decomposition, Cov(Lambda,h)=Cov(E[Lambda|N],h), and sd(R)/c^2 vs L. python -I scripts/r101_lam.py"""
import sys; sys.path.insert(0, 'scripts')
from r96_sgas import nu, ptable, gas, pc
import numpy as np
for (n, L) in ((6, 2), (8, 2), (6, 3)):
    cnt, idx = nu(n, L); p, Z = ptable(cnt); E = n*(n-1)//2; mp = n*L//2
    for u in (0.3, 1.0, 2.0):
        keys, w, Xi, lam, N = gas(p, E, u)
        # exact: sum_e p(S+e) = (mp - s) p(S), so Lambda/u = (mp-s)^2/(E-s) + V, V = sum (rho_e - rhobar)^2 >= 0
        g = u*(mp-N)**2/(E-N)
        for j in range(0, len(keys), max(1, len(keys)//50)):
            s = keys[j]; tot = sum(p.get(s | 1 << e, 0.0) for e in range(E) if not s >> e & 1)
            assert abs(tot - (mp-pc(s))*p[s]) < 1e-12
        assert (lam - g >= -1e-10).all()
        m = (w*N).sum(); h = (N-m)**2 - N
        cov = lambda a, b: (w*a*b).sum() - (w*a).sum()*(w*b).sum()
        k3 = cov(lam, h)
        # conditional mean phi(N)
        phi = np.zeros_like(lam)
        for s in set(N): msk = N == s; phi[msk] = (w[msk]*lam[msk]).sum()/w[msk].sum()
        k3b = cov(phi, h)
        assert abs(k3-k3b) < 1e-10
        # LSQ residual and c
        c = -cov(lam, N)/cov(N, N); R = lam - lam.mean() + c*(N-m)
        sdR = np.sqrt((w*R*R).sum()); sdRphi = np.sqrt(((w*(phi-phi.mean()+c*(N-m))**2)).sum())
        print(f"n={n} L={L} u={u}: k3={k3:.4g} 2c^2m={2*c*c*m:.4g} sdR/c^2={sdR/c**2:.2f} sd(E[R|N])/c^2={sdRphi/c**2:.2f} Cov(g,h)={cov(g,h):.4g} Cov(uV,h)={cov(lam-g,h):.4g}")

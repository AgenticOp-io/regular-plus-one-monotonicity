"""r162: spread over d-regular hosts G of H(G)=E_{Y|G} W(Y), W = McKay main term of N^+(Y).
Y = uniform subset of E(G) of fixed size |Y|=round(q nd/2), q=1-eps (fixed size removes the G-independent m-factor).
log W = -sum_i log g_i! - lam - lam^2 - mu_Y,  g=d-deg_Y, m=nd/2-|Y|, lam=sum g_i(g_i-1)/(4m), mu_Y=sum_{ij in Y} g_i g_j/(2m).
(my simplified reading of McKay's main term; exact form in Gao21 Thm 14 NOT checked.)
Noise from finite Y-samples is subtracted: relspread^2 = Var_G(Hhat)/mean^2 - mean_G(Var_Y(w)/M)/mean^2."""
import math, sys, numpy as np, networkx as nx
rng = np.random.default_rng(162)
LG = np.array([math.lgamma(k + 1) for k in range(400)])

def run(n, d, eps, NG, M):
    q = 1 - eps; Hs = []; nv = []; Ls = []; Lv = []; ref = None
    for _ in range(NG):
        G = nx.random_regular_graph(d, n, seed=int(rng.integers(2**31)))
        E = np.array(G.edges()); ne = len(E); k = int(round(q * ne)); m = ne - k
        L = np.empty(M)
        for s in range(M):
            Y = E[rng.permutation(ne)[:k]]
            deg = np.bincount(Y.ravel(), minlength=n); g = d - deg
            lam = (g * (g - 1)).sum() / (4 * m)
            mu = (g[Y[:, 0]] * g[Y[:, 1]]).sum() / (2 * m)
            L[s] = -LG[g].sum() - lam - lam**2 - mu
        if ref is None: ref = L.mean()
        w = np.exp(L - ref); Hs.append(w.mean()); nv.append(w.var(ddof=1) / M)
        Ls.append(L.mean()); Lv.append(L.var(ddof=1) / M)
    Hs = np.array(Hs); mu_ = Hs.mean()
    obs = Hs.var(ddof=1) / mu_**2; noise = np.mean(nv) / mu_**2
    # secondary statistic: A(G)=E_Y log W, spread in absolute units (log-H scale), noise-subtracted
    Ls = np.array(Ls); aobs = Ls.var(ddof=1); anoise = np.mean(Lv)
    return obs, noise, aobs, anoise

if __name__ == "__main__":
    NG, M = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (40, 1500)
    print("n d eps eps2d | H: obs_relvar noise_relvar net_relsd | A=E_Y logW: obs_var noise_var net_sd | (eps2d)^-1.5")
    for n, d, eps in ([(200,16,.5),(200,40,.5),(200,40,.3)] if len(sys.argv) > 2 else [(200,6,.5),(200,10,.5),(200,16,.5),(200,24,.5),(200,40,.5),(200,16,.3),(200,40,.3),(100,16,.5),(100,40,.5)]):
        obs, noise, aobs, anoise = run(n, d, eps, NG, M)
        f = lambda o, z: f"{math.sqrt(o - z):.3e}" if o - z > 2 * z * math.sqrt(2 / (NG - 1)) else f"<{math.sqrt(o):.2e}(noise-limited)"
        print(n, d, eps, round(eps**2 * d, 2), "|", f"{obs:.3e} {noise:.3e}", f(obs, noise), "|", f"{aobs:.3e} {anoise:.3e}", f(aobs, anoise), "|", f"{(eps**2*d)**-1.5:.3e}", flush=True)

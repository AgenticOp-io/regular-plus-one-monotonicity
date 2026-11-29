# r62: sharp tilted third cumulant of t=1/chi2_{n+1} on J=[3/(4n),5/(4n)], |s|<=n^2/100.
# Lemma (notes/r62.md): p=e^{-V}/Z on [alpha,beta], V''>=kap, |V'''|<=B  =>  |kappa3| <= M3+3*M1*M2+2*M1^3 (~4B/kap^3).
# Prints the proved bound C3(n)=bound*n^5, the true kappa3*n^5 by quadrature, and the Chernoff masses of J^c.
import mpmath as mp
mp.mp.dps = 30

def consts(n):
    n = mp.mpf(n); ag = (n + 1) / 2
    al, be = 3 / (4 * n), 5 / (4 * n)
    V2 = lambda t: t**-3 - (ag + 1) * t**-2
    V3 = lambda t: t**-4 * ((n + 3) * t - 3)
    grid = [al + (be - al) * i / 400 for i in range(401)]
    kap = min(V2(t) for t in grid); K = max(V2(t) for t in grid); B = max(abs(V3(t)) for t in grid)
    assert abs(kap - V2(be)) < 1e-9 * kap and abs(B - abs(V3(al))) < 1e-9 * B  # monotone on J
    smax = n**2 / 100; m0 = 1 / (n + 3); sh = smax / kap
    d = min(m0 - sh - al, be - m0 - sh); assert d > 0 and 1 / mp.sqrt(K) < d
    ell = be - al
    eps = mp.e**0.5 * mp.sqrt(K) * mp.exp(-kap * d**2 / 2)
    M2 = (1 + 2 * eps * ell) / kap
    M4 = (3 * M2 + 2 * eps * ell**3) / kap
    M1 = (B * M2 / 2 + 2 * eps) / kap
    M3 = (2 * M1 + B * M4 / 2 + 2 * eps * ell**2) / kap
    k3b = M3 + 3 * M1 * M2 + 2 * M1**3
    return dict(n=n, al=al, be=be, kap=kap, K=K, B=B, smax=smax, d=d, eps=eps, M2=M2, k3b=k3b, ag=ag)

def chernoff(n):
    a = mp.mpf(n + 1) / 2
    up = lambda y: mp.exp(-(y - a - a * mp.log(y / a)))     # P(G>y), y>a
    lo = lambda y: mp.exp(a * mp.log(y / a) + a - y)         # P(G<y), y<a
    pl, pr = up(mp.mpf(2) * n / 3), lo(mp.mpf(2) * n / 5)    # t<alpha <=> G>2n/3 ; t>beta <=> G<2n/5
    if n <= 10000:  # sanity vs exact incomplete gamma (mpmath fails to converge for larger n)
        assert mp.gammainc(a, 2 * mp.mpf(n) / 3, mp.inf, regularized=True) <= pl
        assert mp.gammainc(a, 0, 2 * mp.mpf(n) / 5, regularized=True) <= pr
    return pl, pr

def true_k3(c, s):
    n, ag = c['n'], c['ag']; m0 = 1 / (n + 3)
    lw = lambda t: -(ag + 1) * mp.log(t / m0) - 1 / (2 * t) + 1 / (2 * m0) + s * (t - m0)
    pts = mp.linspace(c['al'], c['be'], 9)
    M = [mp.quad(lambda t: mp.exp(lw(t)) * (t - m0)**k, pts) for k in range(5)]
    mu = M[1] / M[0]; e2 = M[2] / M[0]; e3 = M[3] / M[0]
    k2 = e2 - mu**2; k3 = e3 - 3 * mu * e2 + 2 * mu**3
    return k2, k3, e2

print("n      C3(n)=bound*n^5   4B/kap^3*n^5   eps        P(t<al)   P(t>be)")
for n in (10000, 50000, 100000, 10**6):
    c = consts(n); pl, pr = chernoff(n)
    print(n, mp.nstr(c['k3b'] * c['n']**5, 6), mp.nstr(4 * c['B'] / c['kap']**3 * c['n']**5, 6),
          mp.nstr(c['eps'], 3), mp.nstr(pl, 3), mp.nstr(pr, 3))
print("\ntrue tilted kappa3*n^5 on J vs proved bound (s in [-smax,smax]):")
for n in (10000, 50000, 100000):
    c = consts(n); N = c['n']
    for s in (-c['smax'], -c['smax'] / 10, 0, c['smax'] / 10, c['smax']):
        k2, k3, e2 = true_k3(c, s)
        assert abs(k3) <= c['k3b'] and k2 <= c['M2']  # Var <= E(t-m_s)^2 <= M2
        print(" n=%d s/n^2=%+.4f  k2*n^3=%.4f  k3*n^5=%.3f  bound/|k3|=%.0f" % (
            n, float(s / N**2), float(k2 * N**3), float(k3 * N**5), float(c['k3b'] / abs(k3))))
print("all asserts ok")

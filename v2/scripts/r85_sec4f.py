"""r85: exact re-audit of every sec 4(f) step of thm:kcycle-r68 (first-run marginals p_us), on the laws r82 proved
(max deg<=D, deficit<=4k, |F|<=3, first run |F_s|=3, d_s>=D-3 in Q). Run: python -I v2/scripts/r85_sec4f.py
Taken as given (flagged): the two-switch identity p=(t-z)/(1+delta(1-q)) (r84), T/Zs (r74/r79; recomputed here D<=400 only),
Lemma A'_gen and the moment bound (r82). Parts: 0 regime, 1 denominators, 2 tau, 3 zeta, 4 A/B, 5 eta+eps, 6 R_sigma, 7 brute force n=8."""
from fractions import Fraction as F
from math import factorial
from itertools import combinations

x = F(1, 30); c1 = F(25, 24); nk = F(1000, 999); NMIN = 3900
T = F("129.6"); Zs = F("66.3552")
dvs = lambda D: range(max(2, D - 2), D + 1)       # d_v range (v-role has d_v>=2)
Ds = range(3, 3001)

# ---- 0. regime facts
for k in range(3, 3000):
    n = 100 * k * k + 1000 * k
    assert n >= NMIN and F(k, n) <= F(1, 1300) and F(n, n - k) <= nk
    assert F(12, 10) * F(1, 10 * k) <= F(1, 25) and (k - 1) * F(12, 10) / (10 * k) < F(12, 100)   # b<=1/25, (k-1)b<0.12
print("0 regime: k/n<=1/1300, n/(n-k)<=1000/999, b<=1/25, (k-1)b<0.12 ok")

# ---- 1. Lemma A'_gen denominator for EVERY event used in (f), incl. first-run Q (|F|=3, d=D-3), h<=2D+2, deficit<=4k
# den/(nD) >= 1 - 2(D+1)/n - (Fx+Fy)/n - 2h/(nD) - 4k/(nD)  (M>=nD-4k); sum of separate maxima (D<=n/(10k), D>=3)
for k in list(range(3, 400)) + [10**3, 10**4, 10**6]:
    n = 100 * k * k + 1000 * k; Dm = n // (10 * k)
    ratio = 1 - F(2 * (Dm + 1), n) - F(6, n) - F(4, n) - F(4, 3 * n) - F(4 * k, 3 * n)
    assert ratio >= F(9, 10), k
print("1 den>=0.9nD for |F_x|+|F_y|<=6, h<=2D+2, deficit<=4k, all k tested  => P(xy|H0)<=D^2/(0.9nD)=1.111D/n<=b=1.2D/n")

# ---- 2. tau = tn/d_u-1 = (k - n sigma_u/d_u)/(n-k); 0<=n sigma<=(k-1)1.2D ; D/d_u<=3 for d_u in [max(1,D-2),D]
assert all(F(D, d) <= 3 for D in Ds for d in range(max(1, D - 2), D + 1))
assert all(max(k, F(36, 10) * (k - 1)) <= F(36, 10) * k for k in range(3, 100))
tau_c = F(36, 10) * nk                         # |tau|<=3.6k/(n-k)<=3.6036k/n
print("2 |tau| <= %.4f k/n  (text 3.7k/n)" % float(tau_c)); assert tau_c <= F("3.7")

# ---- 3. zeta = z/t. t>=(d_u-0.12)/n, z<=(11/6) b lam^dv/dv! (r82; r68/r77 used 2), lam^dv/dv!<=Zs D/n^2<=Zs/(30n)
bt = max(F(12, 10) * D / (d - F(12, 100)) for D in Ds for d in range(max(1, D - 2), D + 1))
print("3a sup b/t = %.4f (D=3,d_u=1)  text 4.1" % float(bt)); assert bt <= F("4.1")
zeta2 = 2 * F("4.1") * Zs * x; zeta82 = F(11, 6) * bt * Zs * x
print("3b zeta <= %.3f/n (r77 form, factor 2)   %.3f/n (r82 factor 11/6, exact b/t)   text 20/n" % (float(zeta2), float(zeta82)))
assert zeta2 <= 20

# T, Zs recomputed on D<=400, n=30D (sup at x=1/30: lam^m n^2/D ~ n^(2-m), m>=2); proved for all D in r74/r79
def ratio(D, m): return (F(144, 100) * D * D / (30 * D)) ** m / factorial(m) * (30 * D) ** 2 / D
Zc = max(ratio(D, d) for D in range(3, 401) for d in dvs(D))
Tc = max(ratio(D, d // 2 + 1) for D in range(3, 401) for d in dvs(D))
print("3c recomputed Zs=%s T=%s (D<=400); r74/r79 values %s, %s" % (float(Zc), float(Tc), float(Zs), float(T)))
assert Zc == Zs and Tc == T

# ---- 4. delta-a_v/d_v = A - B, A=a_v E[K/(d(d-K))|A] >=0, B=E[f/(d-K)|A] >=0   (1/(d-K)-1/d=K/(d(d-K)))
# inputs on A: E[K|A]<=c1(lam+b); P(K>=m|A)<=ct lam^m/m!, ct=2c1 (r77) or 275/144 (r82); E[1_ws K|A]<=c_ws b(lam+b);
# f<=|F_v|<=2, a_v<=2, D/d_v<=2.  Coefficients of 1/n (D/n<=1/30 used for the D/n^2 terms):
assert all(F(D, d) <= 2 for D in Ds for d in dvs(D))
def ab(ct, c_ws=F("2.1")):
    A_small = max(2 * 2 * c1 * 4 * (F(144, 100) + F(12, 10) / D) for D in Ds)       # a_v (2/d^2) E K, 1/d^2<=4/D^2
    A_tail = 2 * ct * T * x                                                         # K/(d(d-K))<=1 on K>d/2, a_v<=2
    B_f = 2 * c1 * F(12, 10) * 2                                                    # E f/d <= 2 c1 b/d, D/d<=2
    B_small = max(8 * 2 * c_ws * (F(1728, 1000) + F(144, 100) / D) for D in Ds) * x  # (2/d^2) E[fK], f=sum_s 1_ws
    B_tail = 2 * ct * T * x                                                         # f/(d-K)<=f<=2 on K>d/2
    return A_small, A_tail, B_f, B_small, B_tail
for name, ct in (("r77 ct=2c1", 2 * c1), ("r82 ct=275/144", F(275, 144))):
    As, At, Bf, Bs, Bt = ab(ct)
    A, B = As + At, Bf + Bs + Bt
    print("4 [%s] A=%.2f+%.2f=%.2f/n  B=%.2f+%.2f+%.2f=%.2f/n  |delta-a_v/d_v|<=%.2f/n (text 100/n)" % (
        name, float(As), float(At), float(A), float(Bf), float(Bs), float(Bt), float(B), float(max(A, B))))
    assert max(A, B) <= 100
bs = 8 * 2 * F("2.1") * (F(1728, 1000) + F(144, 100) / 3)
print("  r77's B_small coefficient 74.19: my D=3 value %.3f (x1/30 = %.3f/n, text 2.5/n)" % (float(bs), float(bs * x)))
assert abs(bs - F("74.19")) < F(1, 10)

# ---- 5. eta = (d_v/D)[(delta-a_v/d_v) - delta q] (1+a_v/d_v=D/d_v), q<=b; eps=(tau-zeta-tau zeta-eta)/(1+eta)
def eps_bound(ct, zeta):
    As, At, Bf, Bs, Bt = ab(ct); dd = max(As + At, Bf + Bs + Bt)
    eta = dd + (2 + dd * x) * F(12, 10)                       # (d_v delta) q/D <= (a_v + D dd/n) 1.2/n
    infl = 1 / (1 - eta / NMIN); cross = tau_c * zeta / 1300   # tau*zeta<= tau_c k/n * zeta/n, k/n<=1/1300
    return dd, eta, tau_c * infl, (zeta + eta + cross) * infl
for name, ct, z_ in (("r77 inputs", 2 * c1, zeta2), ("r82 inputs", F(275, 144), zeta82)):
    dd, eta, ek, ec = eps_bound(ct, z_)
    print("5 [%s] |delta-a_v/d_v|<=%.2f/n  |eta|<=%.2f/n  |eps_us|<=(%.3fk+%.2f)/n  (text 3.7k+150)" % (name, float(dd), float(eta), float(ek), float(ec)))
    assert ek <= F("3.7") and ec <= 150
assert eps_bound(2 * c1, zeta2)[2] < F("3.66") and eps_bound(2 * c1, zeta2)[3] < F("72.4")

# ---- 6. R_sigma: sigma_u/d_u = sum_s p_us/d_u = sum_s d_s(1+eps)/(nD) = S_u/(nD)+R, |R|<=(k-1)(3.7k+150)/n^2 (d_s<=D)
print("6 |R_sigma| <= (k-1)(3.7k+150)/n^2 (d_s<=D, <=k-1 terms); with derived eps: (k-1)(3.653k+72.4)/n^2")

# ---- 7. brute force n=8 (D=3,4; k=4; chain j=3,4): t-formula, exchangeability, identity (given), signs, algebra of (f)
n_, kk = 8, 4; S = range(kk); W = [w for w in range(n_) if w >= kk]
def reg_graphs(D):
    out, deg, adj = [], [0] * n_, [0] * n_
    def rec(i):
        if i == n_: out.append(tuple(adj)); return
        need = D - deg[i]
        cand = [j for j in range(i + 1, n_) if deg[j] < D]
        if need < 0 or need > len(cand): return
        for c in combinations(cand, need):
            for j in c: adj[i] |= 1 << j; adj[j] |= 1 << i; deg[j] += 1
            deg[i] += need; rec(i + 1); deg[i] -= need
            for j in c: adj[i] &= ~(1 << j); adj[j] &= ~(1 << i); deg[j] -= 1
    rec(0); return out
pc = lambda m: bin(m).count("1")
def strip(G, H):
    G = list(G)
    for a, b in H: G[a] &= ~(1 << b); G[b] &= ~(1 << a)
    return tuple(G)
def check(base, deg, forb, ur, vr, w, D_):
    N = len(base); has = lambda G, a, b: G[a] >> b & 1
    dv = deg[vr]; du = deg[ur]; av = D_ - dv; Fv = [s for s in range(n_) if (min(vr, s), max(vr, s)) in forb]
    P = lambda cond: F(sum(1 for G in base if cond(G)), N)
    p = P(lambda G: has(G, ur, vr)); t = P(lambda G: has(G, ur, w)); r = P(lambda G: has(G, ur, vr) and has(G, ur, w))
    q = r / p; Gs = [G for G in base if has(G, ur, vr) and not has(G, ur, w)]
    Kf = lambda G: pc(G[vr] & G[w]) + has(G, vr, w)
    assert all(Kf(G) <= dv - 1 for G in Gs)                                     # K<=d_v-1 on A (r82 Lemma Q ii)
    fs = [sum(1 for s in Fv if has(G, w, s)) for G in Gs]
    delta = sum(F(av - f, dv - Kf(G)) for G, f in zip(Gs, fs)) / len(Gs)
    z = P(lambda G: has(G, ur, w) and not has(G, ur, vr) and Kf(G) == dv)
    assert p == (t - z) / (1 + delta * (1 - q))                                  # two-switch identity (r84 proves; consistent)
    sig = sum(P(lambda G, s=s: has(G, ur, s)) for s in S if s != ur and (min(ur, s), max(ur, s)) not in forb)
    assert t == (du - sig) / (n_ - kk)                                           # t=(d_u-sigma_u)/(n-k)
    assert all(P(lambda G, w2=w2: has(G, ur, w2)) == t for w2 in W)              # exchangeability of W
    Aterm = av * sum(F(Kf(G), dv * (dv - Kf(G))) for G in Gs) / len(Gs)
    Bterm = sum(F(f, dv - Kf(G)) for G, f in zip(Gs, fs)) / len(Gs)
    assert delta - F(av, dv) == Aterm - Bterm and Aterm >= 0 and Bterm >= 0
    tau = t * n_ / du - 1; zeta = z / t; eta = F(dv, D_) * ((delta - F(av, dv)) - delta * q)
    assert p == F(du * dv, n_ * D_) * (1 + tau) * (1 - zeta) / (1 + eta)         # 1+eps=(1+tau)(1-zeta)/(1+eta)
    assert 1 + delta * (1 - q) == F(D_, dv) * (1 + eta)
    return 1
cnt = 0
for D in (3, 4):
    full = reg_graphs(D)
    for j in (3, 4):                                                              # H_{j-1} = path 0-1-..-(j-1)
        H = {(i, i + 1) for i in range(j - 1)}
        base = [strip(G, H) for G in full if all(G[a] >> b & 1 for a, b in H)]
        deg = [D - sum(1 for e in H if i in e) for i in range(n_)]
        u = j - 1
        for s in S:                                                               # first-run pairs: u-role=s, v-role=u
            if s == u or (min(u, s), max(u, s)) in H or deg[u] < 2: continue
            cnt += check(base, deg, H, s, u, W[0], D)
        print("7 D=%d j=%d |base|=%d" % (D, j, len(base)))
print("7 brute force n=8: %d (base,pair) cases exact" % cnt)
assert cnt >= 4
print("r85 PASS")

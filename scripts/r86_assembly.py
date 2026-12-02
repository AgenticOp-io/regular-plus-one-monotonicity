"""r86: end-to-end exact assembly of thm:kcycle-r68. Run: python -I scripts/r86_assembly.py   (Fractions only; prints 'r86 PASS').
Regime R: k>=3, 3<=D<=n/(10k), n>=100k^2+1000k.  b=1.2D/n<=1/25, lam=1.44D^2/n, c1=25/24, x=D/n<=1/30, k/n<=1/1300, n/(n-k)<=1000/999.
Inputs (round): Lemma A'_gen, law Q, E[(K)_m|A], P(K>=m|A)<=(275/144)lam^m/m!, z<=(11/6)b lam^d/d! (r82); two-switch identity (r84);
sec 4(f) first-run marginals (r77, r85); T, Zs (r74/r79); (c),(q) constants (r77); sec 4(d) constants (r81/r82).
Sections: 0 regime/T,Zs | 1 bookkeeping identity & chain brackets | 2 e3 pieces | 3 l1,l2,cross term,theta | 4 closed-form product bound | 5 grid."""
from fractions import Fraction as F
from math import factorial

nk = F(1000, 999); c1 = F(25, 24); X30 = F(1, 30); N0 = lambda k: 100 * k * k + 1000 * k
T = F(10368, 10000) * 125; Zs = F(10368, 10000) * 64
assert T == F("129.6") and Zs == F("66.3552")
# ---------------- 0. regime facts ----------------
assert F(6, 5) * X30 == F(1, 25)                                   # b<=1/25
assert all(F(k, N0(k)) <= F(1, 1300) and F(N0(k), N0(k) - k) <= nk for k in range(3, 3000))
assert F(275, 144) <= 2 * c1                                       # r82 tail constant is below the 2c1 used below
Ds = range(3, 6000); dvs = lambda D: range(max(2, D - 2), D + 1)
assert all(F(D, d) <= 2 for D in Ds for d in dvs(D)) and all(d * (d - 1) * 18 >= D * D for D in Ds for d in dvs(D))
assert all(F(D ** 3, d * d * (d - 1)) <= 54 for D in Ds for d in dvs(D))
# Lemma A'_gen denominator (r82): L(3)>=0.9 and L increasing in k
L = lambda k: 1 - F(1, 15) - F(12, 1000 * k) - F(4 + 4 * k, 3000 * k)
assert L(3) >= F(9, 10) and all(L(k + 1) >= L(k) for k in range(3, 3000))
# T, Zs (r79): j=2 sups attained; 3<=j<=7 exact at x=1/30 (increasing in x); j>=8 tail g(j)=2700 j .432^j decreasing, g(8)<40
Fj = lambda j, D, x: F(144, 100) ** j * D ** (j + 1) * x ** (j - 2) / factorial(j)
assert max(Fj(2, D, 1) for D in range(3, 6)) == T and max(Fj(2, D, 1) for D in range(3, 5)) == Zs
for j in range(3, 8):
    for D in range(3, 3 * j + 1):
        for d in dvs(D):
            if d // 2 + 1 == j: assert Fj(j, D, X30) < 40
            if d == j: assert Fj(j, D, X30) < 40
g = lambda j: 2700 * j * F(432, 1000) ** j
assert g(8) < 40 and F(432, 1000) * F(9, 8) < 1 and all(j ** j <= 3 ** j * factorial(j) for j in range(8, 200))

# ---------------- 1. bookkeeping: brackets b_j, identity k-S_u/D-X=B/D, prefactors, f1 ----------------
def step(k, j, D):
    nb = {s: [] for s in range(k)}
    for i in range(j - 1): nb[i].append(i + 1); nb[i + 1].append(i)             # H_{j-1}: path v_0..v_{j-1}
    a = {s: len(nb[s]) for s in nb}; d = {s: D - a[s] for s in nb}
    u = j - 1; v = j if j < k else 0
    assert v not in nb[u] and d[v] >= 2 and a[u] <= 2 and a[v] <= 2          # uv not in F, orientation d_v>=2 (r68 sec 6)
    Phi = lambda s: sum(d[y] for y in nb[s]); A = sum(a.values())
    B = D + A - a[u] - a[v] - a[u] * a[v] + Phi(u) + Phi(v)
    Su = sum(d[s] for s in range(k) if s != u and s not in nb[u])
    assert k * D - Su - a[v] * D + Phi(v) + a[v] * (d[u] - 1) == B           # (g): k - S_u/D - X = B/D, X=[a_vD-Phi_v-a_v(d_u-1)]/D
    X = F(a[v] * D - Phi(v) - a[v] * (d[u] - 1), D); assert abs(X) <= 2
    assert 1 + F(a[v], d[v]) == F(D, d[v]) and abs(B) <= 5 * D + 2 * k + 8
    return B, d[u] * d[v], A
for k in range(3, 41):
    for D in list(range(3, 14)) + [50, 301]:
        bs = []
        for j in range(1, k + 1):
            B, dud, A = step(k, j, D); bs.append(B)
            exp = D if j == 1 else 2 * D if j == 2 else 2 * D + 2 * j - 5 if j < k else 3 * D + 2 * k - 9
            assert B == exp, (k, j, D)
        assert sum(bs) == k * (2 * D + k - 4)
        assert F(k * (2 * D + k - 4), D) - F(k * (k - 1), 2) == F(k * (D * (5 - k) + 2 * k - 8), 2 * D)   # f1
        pf = F(1)
        for j in range(1, k + 1): pf *= F(step(k, j, D)[1], D)
        assert pf == (D - 1) ** k                                           # prod_j d_u d_v/(nD) = (D-1)^k/n^k
# |B|/(nD)<=1/100 on R (|B|<=5D+2k+8), decreasing in k and in n
assert all(F(5, N0(k)) + F(2 * k + 8, 3 * N0(k)) <= F(1, 100) for k in range(3, 20000))
assert (lambda k: F(5, N0(k)) + F(2 * k + 8, 3 * N0(k)))(3) >= (lambda k: F(5, N0(k)) + F(2 * k + 8, 3 * N0(k)))(4)

# ---------------- 2. e3 pieces (error of 1+delta(1-q) relative to (D/d_v)(1+X/n)) ----------------
# (c) r77 sec 3: |E_Q K - D(d_v-1)/n| <= (first+second); first in [0,nk kD^2/n^2], second<=nk(3.6D+1.44D^2)k/n^2 ; opposite signs
first = nk; second = max(nk * (F(36, 10) / D + F(144, 100)) for D in Ds); assert first + second <= F("3.74")
bl = max(F(1728, 1000) + F(144, 100) / D for D in Ds); assert c1 * bl <= F("4.7")       # E[K|A]-E_QK <= c1 b(lam+b)
R1k, R1D = 2 * 18 * F("3.74"), 2 * 18 * F("4.7")                    # a_v<=2, 1/(d(d-1))<=18/D^2
qc = nk * F(12, 10); assert qc <= F("2.21"); qk = 2 * F("2.21")      # a_v * q-expansion error
# (d) small-K part of a_v R2: 2c1(1+5/(3D))*lam2*54, lam2=1.44^2 (r81/r82); tail part a_v*P(K>=m|A) (coefficient 1, since (K)_2/(d(d-1)(d-K))<=1 on K<d)
R2s = 2 * 2 * c1 * F(14, 9) * F(144, 100) ** 2 * 54; assert R2s == F("725.76")
R2T = 2 * 2 * c1                                                    # a_v * 2c1 * (lam^m/m!)  [text had 18x this; r75 says 18 is stray]
# (e) f-terms: E f/d_v  (e1: k,D parts), small-K of E[fK/(d_v(d_v-K))] (e2), tail (eT)
e1k = 2 * 2 * (1 + F(12, 10)) * nk; e1D = 2 * 2 * F("2.1") * F(144, 100)
e2D = 2 * 2 * F("2.1") * 4 * (F(1728, 1000) + F(144, 100) / 3); eJT = 2 * 2 * c1
# first-run |delta-a_v/d_v| <= dd/n (r77 5c; r85 re-derived):  A-part (30.7+tail), B-part
x = X30
A_ = 2 * 2 * c1 * 4 * max(F(144, 100) + F(12, 10) / D for D in Ds) + 2 * 2 * c1 * T * x
B_ = 2 * c1 * F(12, 10) * 2 + e2D * x + 2 * 2 * c1 * T * x
dd = max(A_, B_); assert dd <= F("48.7") and dd >= F("48.6")
e3k = R1k + e1k + qk
e3D = R1D + R2s + e1D + e2D + dd * F(1001, 1000)                    # last: (delta-a_v/d_v)q, q<=1.001D/n  (r77 sec 6 correction)
e3T = R2T + eJT                                                     # multiplies tau=lam^m/m! n^2 <= T D
print("e3: k %.2f  D %.1f  T %.3f  (dd=%.2f)" % (float(e3k), float(e3D), float(e3T), float(dd)))

# ---------------- 3. R_t, l1, l2, cross term, theta ----------------
# R_t = k^2/(n(n-k)) - (k/(n-k)) S_u/(nD) - (n/(n-k)) R_sigma ; S_u/(nD)<=k/n ; |R_sigma|<=(k-1)(3.7k+150)/n^2 (r77 5, r85)
Rk2 = nk + nk + nk * F("3.7"); assert Rk2 <= F("5.71")
Rk1 = nk * F("146.3")
lam1 = 1 + Rk2 / 1300 + Rk1 / 3900                                  # |l1| <= lam1 k/n
L2 = 2 + e3k / 1300 + e3D / 30 + e3T * T / 30                       # |l2| <= L2/n, l2 = X/n + e3, tau/n<=T/30
l2m = L2 / 3900; assert l2m <= F(1, 20)
mu = (1 + lam1 / 1300) / (1 - l2m)
Ck = 2 * lam1 + (lam1 / 1300 + mu * L2 / 3900) * e3k                # |C|<=|l1 l2|+(1+l1)l2^2/(1-l2), as k,D coefficients /n^2
CD = 2 * mu * L2 / 3 + (lam1 / 1300 + mu * L2 / 3900) * (e3D + e3T * T)   # pure constant 2 mu L2 absorbed into D (D>=3)
# n|Y'| <= (n|R_t| + n e3 + n C)(100/99) <= 0.0205 n^-1.. : check |Y'|<=1/40
nRt = max(F(Rk2 * k + Rk1, 100 * k + 1000) for k in range(3, 5000)); nC = lam1 * L2 / 1300 + mu * L2 ** 2 / 3900
Ymax = (nRt + (L2 - 2) + nC) * F(100, 99) / 3900; assert Ymax <= F(1, 40), float(Ymax)
inv = F(100, 99)                                                    # 1/(1+B/nD), |B|/(nD)<=1/100
th2 = Rk2 * inv; th1 = (Rk1 + e3k + Ck) * inv; thD = (e3D + CD) * inv; thT = e3T * inv
thZ = F("8.2") * (1 + F(1, 40))                                     # zeta<=8.2 Zs D/n^2 (z<=2b lam^d/d!, b/t<=4.1), times (1+Y')
cD = thD + thT * T + thZ * Zs
print("theta: k^2 %.3f  k %.2f  cD %.1f  [thD %.1f thT*T %.1f thZ*Zs %.1f]" % tuple(map(float, (th2, th1, cD, thD, thT * T, thZ * Zs))))
print("r77 values for comparison: 5.76 / 304.4 / 12162.5 (r77 used 75T-tail and |l2|<=2.01/n)")
assert th2 <= F("7.1") and th1 <= 327 and cD <= 12727

# ---------------- 4. product (sec 5), closed form over the whole regime ----------------
# P1=(n)_k/n^k=1-c/n+r', c=k(k-1)/2, 0<=r'<=k^2(k-1)^2/(8n^2); P2=prod(1+beta_j)=1+s/n+rho, 0<=rho<=0.52 (s/n)^2, s=k(2D+k-4)/D<=2k+k^2/3;
# Theta=prod(1+theta_j)-1, |Theta|<=e^y-1<=y/(1-y), y=k theta_max;  eps = [P1P2-1-f1/n] + P1P2 Theta
Smax = F(1, 300); assert all(F(2 * k + F(k * k, 3), 1) / N0(k) < Smax for k in range(3, 20000))  # (2k+k^2/3)/n0<1/300
P2 = 1 + Smax + F(52, 100) * Smax ** 2
ymax = F(th2 * 27 + th1 * 9, N0(3) ** 2) + cD / 39000      # sup over R: first part decreasing in k (checked), second = cD/(10 n0(3))
assert all(F(th2 * k + th1, (100 * k + 1000) ** 2) >= F(th2 * (k + 1) + th1, (100 * k + 1100) ** 2) for k in range(3, 5000))
assert all(F(1, 1) / (10 * N0(k)) <= F(1, 10 * N0(3)) for k in range(3, 5000))
Phi = P2 / (1 - ymax)
print("ymax %.4f  Phi %.4f" % (float(ymax), float(Phi)))
# polynomial in k for n^2|rem| : 1.01 (0.52 s^2 + k^2(k-1)^2/8) + c s  with s=2k+k^2/3, c=k(k-1)/2
def pmul(p, q):
    r = {}
    for a, u in p.items():
        for b_, v in q.items(): r[a + b_] = r.get(a + b_, 0) + u * v
    return r
def padd(*ps):
    r = {}
    for p in ps:
        for a, u in p.items(): r[a] = r.get(a, 0) + u
    return r
sP = {1: F(2), 2: F(1, 3)}; cP = {2: F(1, 2), 1: F(-1, 2)}
q2 = {2: F(1, 8), 3: F(-1, 4), 4: F(1, 8)}
rem = padd({a: F(101, 100) * u for a, u in pmul({0: F(52, 100)}, pmul(sP, sP)).items()}, {a: F(101, 100) * u for a, u in q2.items()}, pmul(cP, sP))
tot = padd(rem, {3: Phi * th2, 2: Phi * th1})
stated = {4: F("0.53"), 3: F("10.5"), 2: F(365)}; gam = F("1.41e4")
print("final k-poly:", {a: round(float(c), 4) for a, c in sorted(tot.items())}, " kD coeff Phi*cD = %.1f" % float(Phi * cD))
assert all(tot.get(a, 0) <= stated[a] for a in (4, 3, 2)) and set(tot) <= {2, 3, 4} and Phi * cD <= gam
# regime-wide D-part: k*D term only; k-poly and kD term are separate summands, each bounded by the statement's.

# ---------------- 5. grid with the exact product (no closed-form shortcuts) ----------------
def stated_bound(k, D, n): return (stated[4] * k ** 4 + stated[3] * k ** 3 + stated[2] * k ** 2 + gam * k * D) / F(n * n)
cnt = 0
for k in [3, 4, 5, 6, 8, 12, 20, 50, 200]:
    for mult in [1, 2, 10, 1000]:
        n = N0(k) * mult; Dm = n // (10 * k)
        for D in sorted({3, 4, 5, 6, 7, 10, Dm // 4, Dm // 2, Dm}):
            if D < 3 or D > Dm: continue
            P1 = F(1)
            for i in range(k): P1 *= F(n - i, n)
            bj = [D, 2 * D] + [2 * D + 2 * j - 5 for j in range(3, k)] + [3 * D + 2 * k - 9]
            if k == 3: bj = [D, 2 * D, 3 * D - 3]
            assert sum(bj) == k * (2 * D + k - 4)
            P2e = F(1)
            for bb in bj: P2e *= 1 + F(bb, n * D)
            f1 = F(k * (D * (5 - k) + 2 * k - 8), 2 * D)
            thm = (th2 * k * k + th1 * k + cD * D) / F(n * n)
            hi = P1 * P2e * (1 + thm) ** k - 1 - f1 / n; lo = P1 * P2e * (1 - thm) ** k - 1 - f1 / n
            assert max(abs(hi), abs(lo)) <= stated_bound(k, D, n), (k, D, n)
            cnt += 1
print("grid points", cnt)
print("r86 PASS")

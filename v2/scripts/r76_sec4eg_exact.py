"""r76: re-derive r68 sec 4(e),(g) constants from the proof text, exact Fractions. Run: python v2/scripts/r76_sec4eg_exact.py
Inputs taken AS GIVEN (not derivable from text): |Q(ws|uw out)-Q(ws)|<=2.1b^2; E[1_{ws}K|A]<=2.1b(lam+b); |R_sigma|<=k(3.7k+150)/n^2;
q=(d_u-1)/n+O(2.21kD/n^2); T,Zs (r74); lam^m/m! <= T D/n^2 resp. Zs D/n^2; 135-type bounds from (c) with 3.74, 4.7."""
from fractions import Fraction as F
b2 = F(144, 100)            # b^2 n^2 / D^2 ;  b = 1.2D/n, lam = 1.44 D^2/n
T = F(10368, 10000) * 125; Zs = F(10368, 10000) * 64
# D/dv <= 2 for D>=3, dv>=max(2,D-2)  (analytic: D<=4 -> D/2<=2; D>=5 -> D/(D-2)<=5/3)
assert all(F(D, max(2, D - 2)) <= 2 for D in range(3, 20000))
nk = F(1000, 999)           # n/(n-k) <= 1000/999 (n>=1000k)
# ---- (e) part 1: |E f/dv - Phi_v/(n dv)| <= (|F_v|<=2) * (1/dv) * (2.1 b^2 + dk/(n(n-k)) + sigma'/(n-k)),  d<=D, sigma'<=kb
ek = 2 * 2 * (1 + F(12, 10)) * nk            # k D / n^2 coefficient: 2 sets * (D/dv<=2)/D... => 2*2*(1+1.2)*nk
eD = 2 * 2 * F(21, 10) * b2                  # D^2/n^2 coeff times (D/dv<=2)/D*2
assert (ek, eD) == (ek, eD) and ek <= F(138, 10) and eD <= 18
print("(e1) k,D coeffs", float(ek), float(eD), "<= 13.8, 18")
# ---- (e) part 2: small-K part, f<=2, 1/dv^2<=4/D^2, 2 sets, 2/dv^2 factor, 2.1 b(lam+b);  b(lam+b)=(1.728 D^3+1.44 D^2)/n^2
e2 = 2 * 2 * F(21, 10) * 4 * (F(1728, 1000) + b2 / 3)   # D>=3 => 1.44D^2 <= 0.48 D^3/ D ... coefficient of D
assert e2 <= 85; print("(e2) small-K D coeff", float(e2), "<= 85")
tailJ = 2 * F(104, 100) * 2                              # f<=2, P(K>=m|A)<=1.04*2*lam^m/m!
assert tailJ <= F("4.2"); print("(e2) tail", float(tailJ), "<= 4.2 T")
# ---- (g) R_t:  tn/d_u = (n/(n-k))(1 - sigma_u/d_u),  sigma_u/d_u = S_u/(nD)+R_sigma
Rk2 = F(1001, 1000) + F(37, 10) * F(1001, 1000) + 1 + F(1, 500)   # k^2 coeff: n/(n-k)-1-k/n part, R_sigma*1.001, (k/n)(S_u/nD)<=k^2, tiny
Rk1 = 150 * F(1001, 1000)
assert Rk2 <= 7 and Rk1 <= 153; print("(g) R_t k^2,k coeffs", float(Rk2), float(Rk1), "<= 7, 153")
assert F(82, 10) * F(1001, 1000) <= F("8.5")             # z/t <= 8.2 Zs D/n^2, times tn/d_u<=1.001
# ---- (g) e3 (error of 1+delta(1-q) relative to D/dv): k part
e3k = 2 * 18 * F(374, 100) + ek + 2 * F(221, 100)        # a_v R1 (135 -> 2*18*3.74) + (e1) + q-correction a_v*2.21k
e3k_old = 135 + F(138, 10) + F(442, 100)
print("e3 k coeff", float(e3k), "(with 135:", float(e3k_old), ")  claimed 153")
assert e3k <= 153 and e3k_old > 153          # 153 holds only with 134.64, not with the rounded 135
# D part: a_v*4.7*36 + R2 (932) + e1 D + e2 D + (delta-a_v/dv)q, |delta-a_v/dv|<=8/n (aD/dv<=4, Phi/dv<=4), q<=1.001 D/n
e3D = 2 * 18 * F(47, 10) + 932 + eD + e2 + 8 * F(1001, 1000)
e3D_claim_style = 170 + 932 + 18 + 85 + 100 * F(1001, 1000)     # with the text's 100/n
e3T = 75 + tailJ
print("e3 D coeff", float(e3D), "(text-style with 100/n:", float(e3D_claim_style), ") claimed 1260; T coeff", float(e3T), "claimed 82.4")
assert e3D <= 1260 and e3D_claim_style > 1260 and e3T <= F("82.4")
# ---- cross term (1+l1)/(1+l2)-(1+l1-l2) = -l1 l2 + (1+l1) l2^2/(1+l2),  |l1|<=1.001k/n, |l2|<=2.01/n
lk = F(1001, 1000) * F(201, 100); lc = F(201, 100) ** 2 * F(101, 100)
assert lk <= F("4.5") and lc <= F("4.5") ; print("cross", float(lk), "k +", float(lc), " <= 4.5(k+1)")
# ---- total theta = (R_t - e3 + cross)/(1+B/nD), 1/(1-0.01)
inv = F(100, 99)
th_k2 = Rk2 * inv; th_k = (Rk1 + e3k + lk + lc / 3) * inv         # const 4.x <= (4.x/3)k since k>=3
th_D = e3D * inv; th_Zs = F("8.2") * F(1001, 1000) * inv; th_T = e3T * inv
print("derived theta: k^2 %.3f  k %.2f  D %.1f  Zs %.3f  T %.2f" % tuple(map(float, (th_k2, th_k, th_D, th_Zs, th_T))))
print("claimed      : k^2 7.1    k 327   D 1270  Zs 8.6    T 84")
assert th_k2 <= F("7.1") and th_k <= 327 and th_D <= 1270 and th_Zs <= F("8.6") and th_T <= 84
# the text's own pieces do NOT give 1270: 1260/0.99
assert F(1260) * inv > 1270
cD = th_D + th_Zs * Zs + th_T * T; cD_claim = 1270 + F("8.6") * Zs + 84 * T
print("derived c_D", float(cD), " 1.1*c_D", float(F(11, 10) * cD), "| claimed c_D", float(cD_claim), "1.1*", float(F(11, 10) * cD_claim))
assert F(11, 10) * cD < 14000 and F(11, 10) * cD_claim <= 14000
print("ALL r76 CHECKS PASSED")

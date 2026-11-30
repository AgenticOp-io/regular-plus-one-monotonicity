"""r77: exact-Fraction check of the inputs r76 took as given (r68 sec 4(c),(e),(f),(g)). Run: python -I v2/scripts/r77_inputs.py
Regime: k>=3, 3<=D<=n/(10k) (so D/n<=1/30), n>=100k^2+1000k (n>=3900, k/n<=1/1300, n/(n-k)<=1000/999). b=1.2D/n<=1/25,
lam=1.44D^2/n, c1=1/(1-b)<=25/24. Facts used from r68 sec 2 (Lemma A', 'P(H|H0)<=b^|H|') and r74 (T, Zs) are NOT re-proved here."""
from fractions import Fraction as F
nk = F(1000, 999); c1 = F(25, 24); T = F("129.6"); Zs = F("66.3552"); x = F(1, 30)   # x=D/n max
Ds = range(3, 5000)
dvs = lambda D: range(max(2, D - 2), D + 1)

# 0. b-lemma denominator for |H|+|H0|<=3 (h<=2), base degrees >=D-3 so M>=nD-2k-2: den/(nD) >= 1-2D/n-(6D+2k+6)/(nD)  at worst D/n=1/30,n>=3900,k=3
for k in range(3, 400):
    n = 100 * k * k + 1000 * k
    den = 1 - 2 * x - F(6 * 3 + 2 * k + 6, n * 3) * 1 - F(6, n)  # D>=3 crude; (6D)/(nD)=6/n
    assert D_ok if (D_ok := den >= F(9, 10)) else False
print("0 Lemma A' denominator >=0.9nD also with degrees D-3 and h<=2: ok")

# 1. |Q(ws|uw out)-Q(ws)| = |Q(ws)Q(uw)-Q(ws,uw)|/(1-Q(uw)) <= b^2 * c1   (both terms in [0,b^2])
assert c1 <= F("2.1"); print("1  2.1 b^2 input: true bound %.4f b^2" % float(c1))
# 2. E[1_ws K|A] <= c1 (Q(ws,vw)+sum_x Q(ws,vx,wx)) <= c1 (b^2 + n b^3) = c1 b(lam+b)
assert c1 <= F("2.1"); print("2  2.1 b(lam+b) input: true bound %.4f b(lam+b)" % float(c1))

# 3. (c): E_Q K - D(dv-1)/n = (dv-1)kD/(n(n-k)) - (eta+sigma')/(n-k), eta+sigma'<=3kb+k lam. Coeffs of kD^2/n^2 (worst D=3):
first = nk                                                   # (dv-1)<=D
second = max(nk * (F(36, 10) / D + F(144, 100)) for D in Ds)   # k(3.6D+1.44D^2)/(n(n-k)) / (kD^2/n^2)
print("3a 3.74 input: terms opposite in sign, max=%.4f, sum=%.4f <= 3.74" % (float(max(first, second)), float(first + second)))
assert first + second <= F("3.74")
bl = max(F(1728, 1000) + F(144, 100) / D for D in Ds)         # b(lam+b)=(1.728D^3+1.44D^2)/n^2 in D^3/n^2 units
print("3b 4.7 input: E[K|A]-E_QK true bound c1*b(lam+b)=%.4f D^3/n^2, text 1.05*2*%.3f=%.3f <= 4.7" % (float(c1 * bl), float(bl), float(F(105, 100) * 2 * bl)))
assert c1 * bl <= F("4.7") and F(105, 100) * 2 * bl <= F("4.7")
assert all(d * (d - 1) * 18 >= D * D for D in Ds for d in dvs(D)); assert 2 * 18 * F("3.74") <= F("134.64") and 2 * 18 * F("4.7") <= F("169.2")
print("3c d(d-1)>=D^2/18 all D<5000: 135k+170D ok (134.64k+169.2D)")

# 4. q=(d_u-1-sigma')/(n-k): q-(d_u-1)/n = [k(d_u-1)-n sigma']/(n(n-k)), 0<=n sigma'<=1.2kD, k(d_u-1)<kD
qc = nk * F(12, 10); print("4  q expansion: |q-(d_u-1)/n| <= %.4f kD/n^2 <= 2.21" % float(qc)); assert qc <= F("2.21")

# 5. first run (f): p_us=d_u d_s/(nD)(1+eps), eps=(1+tau)(1-zeta)/(1+eta)-1
# tau: tn/d_u=(n/(n-k))(1-sigma/d_u), sigma<=kb, D/d_u<=3  => |tau|<=max(k/(n-k), 3.6 nk k/n)
assert all(F(D, d) <= 3 for D in Ds for d in range(max(1, D - 2), D + 1))
tau = nk * F(36, 10); print("5a |tn/d_u-1| <= %.4f k/n <= 3.7k/n" % float(tau)); assert tau <= F("3.7")
# D/d_v<=2 for d_v>=max(2,D-2)
assert all(F(D, d) <= 2 for D in Ds for d in dvs(D))
# zeta=z/t<=8.2*Zs*D/n^2 <= 8.2 Zs/(30 n); z<=2b lam^dv/dv!, b/t<=4.1
zeta = F("8.2") * Zs * x; print("5b z/t <= %.3f/n <= 20/n" % float(zeta)); assert zeta <= 20
# A part: a_v E[K/(dv(dv-K))|A], a_v<=2.  K<=dv/2: <=2K/dv^2 (D/dv<=2); K>dv/2: <=1{K>=m}, P(K>=m|A)<=c1*2*lam^m/m!<=2c1 T D/n^2
A_small = 2 * 2 * c1 * 4 * max(F(144, 100) + F(12, 10) / D for D in Ds)
A_tail = 2 * 2 * c1 * T * x
A = A_small + A_tail
# B part: E f/dv + E[fK/(dv(dv-K))],  f<=2, E f<=2 c1 b, small K: (2/dv^2)*2*2.1 b(lam+b) ; tail: f*P(K>=m|A)
B_f = 2 * c1 * F(12, 10) * 2
B_small = 2 * 2 * F("2.1") * 4 * max(F(1728, 1000) + F(144, 100) / D for D in Ds) / 1  # coefficient of D/n^2 (r76: 74.19 with 0.48D)
B_small = F("74.19") * x   # D<=n/30 -> D/n^2<=1/(30n)
B_tail = 2 * 2 * c1 * T * x
B = B_f + B_small + B_tail
print("5c |delta-a_v/d_v|: A=%.2f/n  B=%.2f/n  (delta-a_v/d_v=A-term minus B-term, both >=0) -> <= %.2f/n  [text: 100/n]" % (float(A), float(B), float(max(A, B))))
dd = max(A, B); assert dd <= 100
# eta=(d_v/D)[(delta-a_v/dv)-delta q], q<=b, d_v delta <= a_v + D*A/n
eta = dd + (2 + dd * x * 1) * F(12, 10)   # last: (a_v + d_v*(delta-a_v/dv))*1.2/n, d_v<=D<=n/30 so d_v*dd/n<=dd/30
eta = dd + (2 + dd * x) * F(12, 10)
nmin = 3900; ee = (tau * 1 + zeta + eta) * (1 / (1 - eta / nmin))
# k-part and constant part separated: eps <= [ (tau k) + (zeta+eta) + cross ] * 1/(1-eta/n)
infl = 1 / (1 - eta / nmin); cross = tau * zeta / 1300
ek_, ec_ = tau * infl, (zeta + eta + cross) * infl
print("5d eps_us <= (%.3f k + %.1f)/n  [text: 3.7k+150]" % (float(ek_), float(ec_))); assert ek_ <= F("3.7") and ec_ <= 150
# R_sigma: sigma_u/d_u = sum_s p_us/d_u = sum_s d_s(1+eps)/(nD) => |R_sigma| <= (k-1)(3.7k+150)/n^2 trivially (d_s<=D)

# 6. re-assembly of e3 with the corrected (delta-a_v/dv)*q term: (d_v/D)|delta-a_v/dv| q <= dd*1.001 D/n^2 (r76 used 8/n; unproved)
b2 = F(144, 100)
ek = 2 * 2 * (1 + F(12, 10)) * nk; eD = 2 * 2 * F("2.1") * b2; e2 = F("33.6") * (F(1728, 1000) + F(48, 100))
e3k = 2 * 18 * F("3.74") + ek + 2 * F("2.21")
e3D_r76 = 2 * 18 * F("4.7") + 932 + eD + e2 + 8 * F(1001, 1000)
e3D = 2 * 18 * F("4.7") + 932 + eD + e2 + dd * F(1001, 1000)
tailJ = 2 * 2 * c1; e3T = 2 * 2 * c1 * 18 + 1 * tailJ   # 75 + tail
assert 2 * c1 * 18 == F("37.5") and e3T <= F("82.4")
inv = F(100, 99)
th_k = (nk * 150 + e3k + F("4.5") + F("4.5") / 3) * inv
th_D = e3D * inv; th_T = e3T * inv; th_Zs = F("8.2") * F(1001, 1000) * inv
cD = th_D + th_Zs * Zs + th_T * T
print("e3D: r76 %.1f (used unproved 8/n) -> corrected %.1f ; theta_D %.1f <= 1270 ; e3k %.2f ; T-coeff %.2f" % (float(e3D_r76), float(e3D), float(th_D), float(e3k), float(e3T)))
print("c_D(derived, corrected)=%.1f  1.1c_D=%.1f  (<= 1.41e4: %s; <=1.4e4: %s); claimed c_D(1270,8.6,84)=%.2f" % (float(cD), float(F(11,10)*cD), F(11,10)*cD <= 14100, F(11,10)*cD <= 14000, float(1270 + F("8.6")*Zs + 84*T)))
assert e3D <= 1260 and th_D <= 1270 and th_k <= 327 and F(11, 10) * cD <= 14000
# 7. side check: text's P(.|A)<=1.04 P(.) is 1/(1-b)=1.0417 at b=0.04 (slightly false); effect on 37.5 and 4.2:
print("7  1/(1-0.04)=%.5f (text 1.04): 37.5 attained exactly (18*2*c1=%s), tail 4.1667<=4.2" % (float(c1), 18 * 2 * c1))
print("ALL r77 CHECKS PASSED")

"""r78: re-derive r68 sec 4(d) constants 466 and 932 from first principles (exact Fractions). Run: python -I scripts/r78_sec4d.py
Setting (r68): b=1.2D/n<=1/25, lam=n b^2, a_v<=2, d_v in [max(2,D-2),D], A={uv in,uw out}, Q(uw)<=b so P(.|A)<=1/(1-b)<=25/24.
R2 = E[(K)_2/(d(d-1)(d-K)) | A]. Small part: K<=d/2, so 1/(d-K)<=2/d.
Input used (NOT re-proved here): Lemma A' (P(H|H0)<=b^|H|), via E_Q[(K)_2] <= n^2 b^4 = lam^2:
ordered pairs (x1,x2), x1!=x2, <=n^2 choices, 4 distinct edges vx1,wx1,vx2,wx2 each pair prob <= b^4."""
from fractions import Fraction as F
c = F(25, 24)                      # P(.|A)/P(.) <= 1/(1-b), b<=1/25
lam2 = (F(6, 5)**2)**2             # lam^2 = (1.44 D^2/n)^2 = lam2 * D^4/n^2   (=2.0736)
assert lam2 == F(20736, 10000)
av = 2

# 1) sup over regime of D^3/(d^2(d-1)), d in [max(2,D-2),D], D>=3
def g(D): return max(F(D**3, d*d*(d-1)) for d in range(max(2, D-2), D+1))
sup = max(g(D) for D in range(3, 20001))
assert sup == 16 == g(4)                         # worst case D=4, d=2
# tail D>=6: d>=4, g(D)<=D^3/((D-2)^2(D-3)); (D-2)^2(D-3)/D^3 is increasing (log-derivative 2/(D-2)+1/(D-3)-3/D>0)
assert all(g(D) <= F(9, 2) for D in range(6, 20001))
# text's cruder inputs d>=D/3 and d(d-1)>=D^2/18 give D^3/(d^2(d-1)) <= 54
assert all(F(D**3, d*d*(d-1)) <= 54 for D in range(3, 20001) for d in range(max(2, D-2), D+1))
assert all(F(d*(d-1)*18) >= D*D and 3*d >= D for D in range(3, 20001) for d in range(max(2, D-2), D+1))

# 2) small part coefficient: (2/d) * c*lam^2 /(d(d-1)) = 2 c lam2 D^3/(d^2(d-1)) * D/n^2
for name, s in (("text bound 54", 54), ("true sup", sup)):
    no_av = 2*c*lam2*s
    print(f"{name}: without a_v {float(no_av):.4f} D/n^2 (<=466), with a_v=2 {float(av*no_av):.4f} (<=932)")
    assert no_av <= 466 and av*no_av <= 932
no_av_text = 2*c*lam2*54
assert no_av_text == F(2*25*20736*54, 24*10000) and float(no_av_text) == 233.28

# 3) literal text line: (2/d)(2.08 lam^2)/(d(d-1)) with 2.08 = 2*1.04 (extra factor 2 over Lemma A' route)
lit = 2*F(208, 100)*lam2*54
print("literal 2.08 line:", float(lit), float(av*lit))
assert lit <= 466 and av*lit <= 932             # 465.8 and 931.6: holds
lit_exact = 2*2*c*lam2*54
print("same with exact 25/24 instead of 1.04:", float(lit_exact), float(av*lit_exact))
assert lit_exact > 466 and av*lit_exact > 932   # DISCREPANCY: 466.56, 933.1 -- the literal chain only holds with 1.04

# 4) tail side check (K>d/2): ratio (K)_2/(d(d-1)(d-K)) <= 1 for 1<=K<=d-1, so a_v*tail <= 2 P(K>=m|A) <= 2*(25/24)*2 lam^m/m!
assert all(F(K*(K-1), d*(d-1)*(d-K)) <= 1 for d in range(2, 400) for K in range(0, d))
assert av*c*2 == F(25, 6) and F(25, 6) <= F(42, 10) <= 75
assert 18*2*c == F(75, 2)                        # text's 37.5 (18 itself is not derived; it is slack)
print("OK")

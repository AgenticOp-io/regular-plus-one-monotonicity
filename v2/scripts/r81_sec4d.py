"""r81 (redone after r82): 466/932 with E[(K)_2|A] <= (25/24)(1+5/(3D)) lam^2. Run: python -I v2/scripts/r81_sec4d.py
Small part R2 <= 2c*lam2*(1+5/(3D))*D^3/(d^2(d-1)) * D/n^2 (normalised), a_v<=2."""
from fractions import Fraction as F
c, lam2 = F(25, 24), F(6, 5)**4
def val(D, d): return 2*c*lam2*(1+F(5, 3*D))*F(D**3, d*d*(d-1))
pts = [(D, d) for D in range(3, 20001) for d in range(max(2, D-2), D+1)]
sup = max(val(*p) for p in pts)
assert sup == F(9792, 100) and val(4, 2) == sup           # 97.92, a_v R2 -> 195.84
assert 2*sup == F(19584, 100) and sup <= 466 and 2*sup <= 932
# text's crude ratio <=54 with factor <=14/9 (D=3): 362.88 / 725.76
crude = 2*c*lam2*F(14, 9)*54
assert crude == F(36288, 100) and crude <= 466 and 2*crude <= 932
# r81's old chain (no 1+5/(3D)) is the slip: 69.12 is NOT a valid constant
assert 2*c*lam2*16 == F(6912, 100) < sup
print("OK", float(sup), float(2*sup), float(crude), float(2*crude))

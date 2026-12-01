"""r81: settle 466/932 with exact Fractions. Run: python -I v2/scripts/r81_sec4d.py
Chain (Lemma A' as input): E[(K)_2|A] <= c*lam^2, c=25/24 (NOT 2*c). Small part R2<=(2/d)*E[(K)_2|A]/(d(d-1)), a_v<=2."""
from fractions import Fraction as F
c, lam2 = F(25, 24), F(6, 5)**4          # lam^2 = 1.44^2 D^4/n^2
assert F(144, 100)**2 == lam2 == F(20736, 10000)
def g(D): return max(F(D**3, d*d*(d-1)) for d in range(max(2, D-2), D+1))
N = 20001
sup = max(g(D) for D in range(3, N))
assert sup == 16 == g(4)
assert all(F(D**3, d*d*(d-1)) <= 54 for D in range(3, N) for d in range(max(2, D-2), D+1))
res = {}
for name, s in (("text-input 54", 54), ("true sup 16", sup)):
    r2, avr2 = 2*c*lam2*s, 4*c*lam2*s
    res[name] = (r2, avr2); print(name, float(r2), float(avr2))
    assert r2 <= 466 and avr2 <= 932
assert res["text-input 54"][0] == F(23328, 100) and res["true sup 16"][1] == F(13824, 100)
# a literal "2*c" (doubled) factor would break the constants: that is the unneeded factor in the old text line
assert 2*2*c*lam2*54 > 466 and 2*4*c*lam2*54 > 932
# smallest valid constants from this chain: 69.12 (R2) and 138.24 (a_v R2); 466/932 are valid, not tight
print("OK")

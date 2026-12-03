"""r91: Taylor route for (R2*) gap 4. Run: python -I scripts/r91_taylor.py
Checks (exact nu_L, n<=10): (1) identity R_tail(y)=int_1^y (y-x)^2/2 K3(x)dx, K3=x^-3 kappa_[3]^{(x)};
(2) kappa_[3]^{(x)} via tilted factorial moments; (3) sup_{x in [1,y]} |kappa_[3]^{(x)}| vs L^4/n^2."""
import math, os, mpmath as mp
mp.mp.dps = 30
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r90_gap4.py')).read()
exec(src.split("print('== A/B")[0])          # reuse nu, T_law, fm, log_coeffs (no r90 output)

def tilt_fk(dist, x, K=3):                   # tilted factorial moments E_x (T)_k, tilt ∝ x^T
    w = [mp.mpf(p.numerator)/p.denominator * mp.mpf(x)**t for t, p in enumerate(dist)]; Z = sum(w)
    return [sum(wt*mp.ff(t, k) for t, wt in enumerate(w))/Z for k in range(K+1)]

def k3(dist, x):                             # factorial cumulant 3 of tilted T
    m = tilt_fk(dist, x); return m[3] - 3*m[1]*m[2] + 2*m[1]**3

for n, L in [(6, 2), (8, 2), (8, 3), (10, 2), (10, 1), (8, 1)]:
    cnt, idx = nu(n, L); dist = T_law(cnt, idx, L); assert sum(dist) == 1
    f = lambda x: sum(mp.mpf(p.numerator)/p.denominator * mp.mpf(x)**t for t, p in enumerate(dist))
    l = log_coeffs(fm(dist, 4), 4)
    assert abs(k3(dist, 1) - 6*mp.mpf(l[3].numerator)/l[3].denominator) < mp.mpf(10)**-20   # x=1 consistency
    # (log f)''' = kappa_[3]^{(x)} / x^3 (numerically differentiate)
    for x in (1, 1.7, 3):
        d3 = mp.diff(lambda t: mp.log(f(t)), x, 3)
        assert abs(d3 - k3(dist, x)/mp.mpf(x)**3) < mp.mpf(10)**-12, (n, L, x)
    row = []
    for y in (2, 3):
        rt = mp.log(f(y)) - (y-1)*mp.mpf(l[1].numerator)/l[1].denominator - (y-1)**2*mp.mpf(l[2].numerator)/l[2].denominator
        integ = mp.quad(lambda x: (y-x)**2/2 * k3(dist, x)/mp.mpf(x)**3, [1, y])
        assert abs(rt - integ) < mp.mpf(10)**-15, (n, L, y)                      # identity PROVED+checked
        sup = max(abs(k3(dist, 1+(y-1)*j/20)) for j in range(21))
        row.append((y, float(rt), float(sup)))
    print(f'n={n:2d} L={L} k3(1)={float(k3(dist,1)):8.4f} 5L^4/n^2={5*L**4/n**2:7.3f} L^4/n^2={L**4/n**2:6.3f}',
          ' '.join(f'y={y}: Rtail={r:8.4f} sup|k3|={s:8.4f}' for y, r, s in row))
print('all asserts passed')

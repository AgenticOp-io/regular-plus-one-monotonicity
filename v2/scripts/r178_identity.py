"""r178: independent exact check of prop:seq-gao Step 5, built from per-edge sums (not the closed-form
integrand of r2_worker3_sharp.py). For random rational (D,hbar,v2,s11): integrate the main term of A+B
over t in [0,1] exactly (sympy rational Laurent integral) and compare with -lam-lam^2-mu+(D^2-1)/4 + 1/2 log(D/(D-hbar))."""
import sympy as sp, random
from fractions import Fraction as Fr
t = sp.symbols('t')
def check(D, hb, v2, s11):
    D, hb, v2, s11 = map(sp.Rational, (D, hb, v2, s11))
    e = hb/2                                   # per-vertex normalisation: edges/n
    X = D - hb*t                               # Mtilde/n
    m2 = D*(D-1) - t*hb*(2*D-1) + t**2*v2 + t*(1-t)*hb   # E Mtilde2 / n  (Bin(h,t) moments)
    # sum over edges f=uv of the replaced terms, per n (each is a vertex/edge/2-path sum of H)
    P1 = v2 - hb; P2 = s11 - v2 + e
    SW = 2*t*(e*(D-1)**2 - (D-1)*t*P1 + t**2*P2)
    Nsum = t*((D-1)*P1 - 2*t*P2)               # sum_f (sum_{x in N(u)}+sum_{y in N(v)}) of d_x, expectation
    du_sum = 2*D*e - t*P1                      # sum_f (E d_u + E d_v)
    dudv = e*D**2 - D*t*P1 + t**2*P2           # sum_f E d_u E d_v
    A = e*(m2**2/X**3 + m2/X**2) + e*SW/X**2
    B = (-2*du_sum + 2*e - Nsum - (du_sum - 2*e)*m2/X + dudv)/X
    I = sp.integrate(sp.apart(sp.together(A + B), t), (t, 0, 1))
    lam = (D*(D-1) - hb*(2*D-1) + v2)/(2*(D-hb))
    mu = (hb*D**2/2 - D*v2 + s11)/(D-hb)
    rhs = -lam - lam**2 - mu + (D**2-1)/4 + sp.log(D/(D-hb))/2
    d = sp.expand(sp.expand_log(-I - rhs, force=True))
    assert d == 0 or abs(sp.N(d, 40)) < 1e-35 and d.is_number and sp.nsimplify(d) == 0, d
random.seed(1)
for _ in range(6):
    D = random.randint(4, 30); hb = Fr(random.randint(1, 3*D//4*10), 10)
    check(D, hb, hb**2 + Fr(random.randint(0, 50), 10), hb**2*Fr(random.randint(1,9),10)*3)
print("r178 identity PASS (6 random exact points)")

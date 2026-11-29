# r68: certifies the tail suprema T, Zs used in notes/r68_verified.md (lambda = 1.44 D^2/n, regime 3<=D<=n/30, n>=3000).
# T  = sup lambda^m/m! * n^2/D,  m = floor(dv/2)+1,  dv in [max(2,D-2), D]
# Zs = sup lambda^dv/dv! * n^2/D
import math, sys
def lt(l, m): return m*math.log(l) - math.lgamma(m+1)
T = Zs = 0.0
ns = [3000, 3500, 5000, 10**4, 3*10**4, 10**5, 3*10**5, 10**6]
for n in ns:
    for D in range(3, n//30 + 1):
        lam = 1.44*D*D/n
        for dv in range(max(2, D-2), D+1):
            m = dv//2 + 1
            T  = max(T,  math.exp(lt(lam, m) + 2*math.log(n) - math.log(D)))
            Zs = max(Zs, math.exp(lt(lam, dv) + 2*math.log(n) - math.log(D)))
print("T =", T, " Zs =", Zs)
cD = 1270 + 8.6*Zs + 84*T
print("c_D =", cD, " coefficient of kD in eps:", 1.1*cD)
# r69: closed form (notes/r69.md): T = 1.0368*5^3 (m=2, D=5), Zs = 1.0368*4^3 (dv=2, D=4); every m>=3 term <= h(3) < 40.
h = lambda j: math.exp(math.log(900*(2*j+1)) + j*math.log(0.048*(2*j+1)) - math.lgamma(j+1))
assert h(3) < 40 and all(h(j+1) < h(j) for j in range(3, 200))
assert abs(T - 1.0368*125) < 1e-6 and abs(Zs - 1.0368*64) < 1e-6
print("closed form agrees: T = 129.6, Zs = 66.355")

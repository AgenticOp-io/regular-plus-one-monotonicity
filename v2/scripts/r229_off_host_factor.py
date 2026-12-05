# r229 G37 item: off-host factor log(1-pi^2+pi^2/p)^{C(n,2)-s} with pi=D/(n-1), s=Dn/2,
# p=(1+eps)D/n (main.tex ~7752). Checks that the residual after Dn/(2(1+eps)) is O(D^2)
# uniformly in n, numerically at high precision. Numerical evidence at finite n, not a proof.
from mpmath import mp, mpf, log
mp.dps = 60
for D, eps in [(3, mpf('0.5')), (5, mpf('1.5')), (10, mpf('0.25'))]:
    worst = 0
    for n in [10**3, 10**4, 10**5, 10**6]:
        n = mpf(n)
        pi = D/(n-1)
        p = (1+eps)*D/n
        s = D*n/2
        N = n*(n-1)/2 - s
        val = N*log(1 - pi**2 + pi**2/p)
        resid = val - D*n/(2*(1+eps))
        worst = max(worst, abs(resid)/D**2)
        print(f"D={D} eps={float(eps)} n={int(n)}: value/(Dn)={float(val/(D*n)):.6f}, resid/D^2={float(resid/D**2):.4f}")
    print(f"  max |resid|/D^2 over n: {float(worst):.4f}")

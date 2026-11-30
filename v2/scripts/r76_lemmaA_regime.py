# r76: exact-Fraction proof-check of the regime arithmetic of Lemma A' (notes/r76_lemmaA_regime.md).
# Claim: in R (k>=3, 3<=D<=n/(10k), n>=100k^2+1000k), M>=nD-m, m<=4k, h<=2D+2:
#   den := M-2D^2-6D-2h >= 0.9 nD, hence D^2/den <= (10/9) D/n <= b := 1.2 D/n <= 0.04.
from fractions import Fraction as Fr
def L(k, m):  # lower bound on den/(nD) with D<=n/30 and n>=1000k substituted termwise (step 2 of the note)
    k = Fr(k); return 1 - Fr(1, 15) - 10/(1000*k) - (4 + m)/(3*1000*k)
# step 3: L(k,m) with m=c*k is decreasing in k (terms 10/(1000k), (4+ck)/(3000k) = c/3000 + 4/(3000k)), so min at k=3 -- exact check
for c in (2, 4):
    assert L(3, 3*c) >= Fr(9, 10), c
    # monotone in k: difference of consecutive values is >=0 symbolically; spot check a long range as sanity only
    assert all(L(k, c*k) <= L(k+1, c*(k+1)) for k in range(3, 5000))
    print("c=%d: lower bound at k=3: %s = %.5f >= 0.9" % (c, L(3, 3*c), float(L(3, 3*c))))
# step 4: independent exact brute check of the unsubstituted inequality at the extreme corners (n minimal, D at both ends, h=2D+2, M=nD-4k)
bad = 0
for k in list(range(3, 60)) + [100, 500, 1000, 10**4]:
    nmin = 100*k*k + 1000*k
    for mult in (1, 2, 10, 1000):
        n = nmin*mult
        for D in {3, 4, 5, n//(10*k)//2, n//(10*k)}:
            if D < 3 or D > n//(10*k): continue
            den = n*D - 4*k - 2*D*D - 6*D - 2*(2*D+2)
            assert den >= Fr(9, 10)*n*D, (k, n, D)
            assert Fr(D*D, den) <= Fr(12, 10)*D/n <= Fr(4, 100)
# step 5: tightness: worst case slack (den/(nD) at k=3,D=n/30,n=3900)
print("worst corner den/(nD) =", float(Fr(3900*130 - 12 - 2*130**2 - 780 - 2*262, 3900*130)))
print("PASS")

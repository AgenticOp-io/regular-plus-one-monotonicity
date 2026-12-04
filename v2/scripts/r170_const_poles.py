"""r170: the order-1/a constants K4, T3, T1 (contractions of kappa_4, kappa_3 against Sigma^{-1}).
Their second differences over m=1,2,3 must be pole-free in a, so the O(1/n) finite-n
corrections to c_m (exact n/(n-1), S_3, covariance factors) only add O(1/n) to Delta Re h.
Run: python v2/scripts/r170_const_poles.py
"""
import itertools, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import sympy as sp
from r170_residues_symbolic import K, A, LAM, laws, cumulant_tensors, inverse, ZERO

def consts(kap, S):
    m = S.shape[0]; R = range(m)
    K4 = sum((kap[4][a,b,c,d]*S[a,b]*S[c,d] for a,b,c,d in itertools.product(R,repeat=4)), ZERO)
    T3 = sum((kap[3][a,b,c]*kap[3][d,e,f]*S[a,d]*S[b,e]*S[c,f] for a,b,c,d,e,f in itertools.product(R,repeat=6)), ZERO)
    w = [sum((kap[3][a,b,c]*S[a,b] for a in R for b in R), ZERO) for c in R]
    T1 = sum((w[c]*S[c,f]*w[f] for c in R for f in R), ZERO)
    return K4, T3, T1

rows = []
for states, probs in laws(A, LAM):
    kap = cumulant_tensors(states, probs, 4)
    rows.append(consts(kap, inverse(kap[2])))
a, lam = sp.symbols("a lam")
names = ["K4", "T3", "T1"]
D = [rows[2][i] + rows[0][i] - 2*rows[1][i] for i in range(3)]
for n_, d in zip(names, D):
    e = sp.factor(d.as_expr()); print(n_, "second difference =", e)
    print("   pole at a=0:", sp.limit(a*e, a, 0))
c = (D[0]/4 - D[1]/12 - D[2]/4).as_expr()
print("K4/4 - T3/12 - T1/4 second difference:", sp.simplify(c))

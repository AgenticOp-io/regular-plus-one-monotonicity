"""r233: per-step expansion of Gao20 Thm 6 summed over edge exposure (contain-short).

Checks (exact, sympy/Fraction; python -I):
 (1) combinatorial identity  M2 = sum_i dt_i(dt_i-1) = n L(L-1) - 4t(L-1) + 2Q_t  on random H1 (max deg <= L).
 (2) symbolic 1/n expansion of the Gao20 per-step ratio  q/p  (eta = 0, W-term dropped: it is O(t/n^2)):
       log(q/p) - log((L-ru)(L-rv)/L^2) = (2t + N - ru*rv - ru - rv)/(L n) + O(1/n^2)
     where N = N_u + N_v, the 1/n coefficient is extracted exactly.
 (3) sum over k steps of t_j = j-1 gives k(k-1); sum over edges of log((L-r)/L) gives log((L)_d/L^d).
"""
import random
from fractions import Fraction
import sympy as sp

# ---- (1) identity on random graphs -------------------------------------------------
def check_identity(trials=300, seed=1):
    rng = random.Random(seed)
    for _ in range(trials):
        n = rng.randint(6, 14)
        L = rng.randint(2, 5)
        # random simple graph with max degree <= L
        deg = [0] * n
        H = set()
        pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
        rng.shuffle(pairs)
        for a, b in pairs:
            if deg[a] < L and deg[b] < L and rng.random() < 0.6:
                H.add((a, b)); deg[a] += 1; deg[b] += 1
        t = len(H)
        Q = sum(d * (d - 1) // 2 for d in deg)
        dt = [L - d for d in deg]
        M2 = sum(x * (x - 1) for x in dt)
        assert M2 == n * L * (L - 1) - 4 * t * (L - 1) + 2 * Q, (n, L, t, Q, M2)
        assert sum(dt) == n * L - 2 * t
    return trials

# ---- (2) symbolic expansion -------------------------------------------------------
L, n, t, ru, rv, N, Q = sp.symbols('L n t r_u r_v N Q', positive=True)
Mt = L * n - 2 * t                       # exact: sum of remaining degrees
M2 = n * L * (L - 1) - 4 * t * (L - 1) + 2 * Q   # exact (checked above)
A = M2 / Mt**2 + M2**2 / Mt**3           # W-term omitted: O(t/n^2) per step
phibar = (-2 * ((L - ru) + (L - rv)) + 2 - N
          - ((L - ru) + (L - rv) - 2) * M2 / Mt + (L - ru) * (L - rv))
B = phibar / Mt
ratio = (L - ru) * (L - rv) / L**2 * (n - 1) * L / Mt * (1 - A) * (1 - B)   # q/p with eta=0
x = sp.symbols('x', positive=True)      # x = 1/n
r = sp.series(sp.log(ratio.subs(n, 1 / x) * 1) - sp.log((L - ru) * (L - rv) / L**2), x, 0, 2).removeO()
r = sp.expand(sp.simplify(r))
c0 = sp.simplify(r.coeff(x, 0))
c1 = sp.simplify(r.coeff(x, 1))
assert c0 == 0, c0
target = (2 * t + N - ru * rv - ru - rv) / L
assert sp.simplify(c1 - target) == 0, sp.simplify(c1 - target)

# (3) bookkeeping sums
k = sp.symbols('k', integer=True, nonnegative=True)
j = sp.symbols('j', integer=True)
assert sp.simplify(sp.summation(2 * (j - 1), (j, 1, k)) - k * (k - 1)) == 0
# sum over the d edges at a vertex of log((L-r)/L), r=0..d-1, equals log((L)_d/L^d)
d = 4
assert sp.simplify(sp.prod([(L - r_) / L for r_ in range(d)]) - sp.ff(L, d) / L**d) == 0

if __name__ == '__main__':
    print('identity trials passed:', check_identity())
    print('symbolic: 1/n coefficient of log(q/p) - log((L-ru)(L-rv)/L^2) =', sp.factor(c1))
    print('equals (2t+N-ru*rv-ru-rv)/(L n): True')
    print('k(k-1) and falling-factorial bookkeeping: True')
    print('ALL ASSERTS PASS')

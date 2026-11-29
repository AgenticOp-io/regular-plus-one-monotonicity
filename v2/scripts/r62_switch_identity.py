# r62: check the exact switching identity N(d+e_u-e_v)/N(d) = E_d[(d_v-K)/(d_u+1-K)], K=codeg(u,v)+1{uv},
# by brute-force enumeration of all graphs with degree sequence d; then refit r59 data with a0=-(2D^2+D-2)/(4D).
import itertools, os, re, sys
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r56_dp import count

def graphs(d):
    n = len(d); pairs = list(itertools.combinations(range(n), 2))
    res = list(d); cur = []
    def rec(i):
        if i == len(pairs):
            if not any(res): yield frozenset(cur)
            return
        a, b = pairs[i]
        if res[a] and res[b]:
            res[a] -= 1; res[b] -= 1; cur.append((a, b))
            yield from rec(i + 1)
            cur.pop(); res[a] += 1; res[b] += 1
        if b == n - 1 and res[a]: return  # a can never be completed
        yield from rec(i + 1)
    yield from rec(0)

def check(d, u, v):
    gs = list(graphs(d)); n = len(d)
    assert len(gs) == count(d)
    tot = Fraction(0)
    for g in gs:
        adj = lambda a, b: (min(a, b), max(a, b)) in g
        K = sum(1 for x in range(n) if x not in (u, v) and adj(u, x) and adj(v, x)) + adj(u, v)
        tot += Fraction(d[v] - K, d[u] + 1 - K)
    lhs = Fraction(count([x + (i == u) - (i == v) for i, x in enumerate(d)]), len(gs))
    rhs = tot / len(gs)
    print(d, u, v, "N'/N =", lhs, " E[(d_v-K)/(d_u+1-K)] =", rhs, "OK" if lhs == rhs else "FAIL")
    assert lhs == rhs

check([3] * 6, 0, 1)
check([3] * 8, 0, 1)
check([4] * 7, 0, 1)
check([4] * 8, 0, 1)
check([3, 3, 2, 2, 4, 3, 1, 2], 0, 4)   # non-regular base, d_u<d_v
check([4, 2, 3, 3, 2, 3, 3, 2], 0, 1)   # non-regular base, d_u>d_v

base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes')
print("refit r59 data: a(n)=n^2 err/2, a0 fixed; rms of 2-term fit in 1/n")
for D in (3, 4, 5, 6):
    rows = [l.split() for l in open(os.path.join(base, f'r59_D{D}.txt')) if re.match(r'^\d+ ', l)]
    n = np.array([float(r[0]) for r in rows]); a = np.array([float(r[3].split('=')[1]) for r in rows]); m = n >= 20
    for name, a0 in (("r62 -(2D^2+D-2)/(4D)", -(2*D*D + D - 2) / (4*D)), ("r59 -(13D-1)/24", -(13*D - 1) / 24)):
        A = np.vander(1 / n[m], 3, increasing=True)[:, 1:]; c = np.linalg.lstsq(A, a[m] - a0, rcond=None)[0]
        print(D, name, round(a0, 4), "rms", "%.2e" % np.sqrt(np.mean((A @ c - (a[m] - a0))**2)))

# r67a numerics (exact r56 DP, n<=~32): the k-cycle path  D-regular -> D-2 on {0..k-1}, one M-changing step per cycle edge.
# Step j<k removes (j-1, j): v=j still generic (Case 1).  Step k removes (k-1, 0): both endpoints at D-1 (Case 2).
# For every step print   n^2/D^2 * err_G0   (err_G0 = dlnP - dG0, the quantity (H) bounds)
#                        n^2/D^2 * err_F    (err_F  = dlnP - ln F, F = the explicit step factor of r67a.md)
# and, for the Case-2 base, the exact P(uv) against p_F (relative error *n^2), plus r66b's p_hat for comparison.
import sys, math, itertools
from fractions import Fraction as Fr
from r56_dp import count, lnP, G0
def p_uv(d, u, v):  # exact P_d(uv): force uv, choose the other d_u-1 neighbours of u by degree class of W = V\{u,v}
    W = [i for i in range(len(d)) if i not in (u, v)]; cls = {}
    for i in W: cls[d[i]] = cls.get(d[i], 0) + 1
    degs = sorted(cls); tot = 0
    for cs in itertools.product(*[range(min(cls[x], d[u] - 1) + 1) for x in degs]):
        if sum(cs) != d[u] - 1 or any(c and x == 0 for c, x in zip(cs, degs)): continue
        res = [d[v] - 1]
        for c, x in zip(cs, degs): res += [x - 1] * c + [x] * (cls[x] - c)
        tot += math.prod(math.comb(cls[x], c) for c, x in zip(cs, degs)) * count([r for r in res if r])
    return Fr(tot, count(d))
def pF(d, u, v, D):
    M = sum(d); a, b = d[u], d[v]; ng = sum(1 for i in range(len(d)) if d[i] == D and i != u)
    if b == D: return Fr(a * (a + ng * D), M * ng)                     # Case 1 (exact up to the S' edge probabilities)
    m = D - 1; assert a == b == m
    s2 = sum(x * (x - 1) for x in d)
    kap = Fr((m - 1) * D * (M + s2 - 2 * m * (m - 1) - D * (D - 1)), M * M)  # leading E[K_vg | A]
    rho = 1 + Fr(1, m) + kap / (m * (m - 1)); q = Fr((m - 1) * D, M)
    return Fr(m * (2 * m + ng * D), M) / (1 + ng * (rho - q * (rho - 1)))  # Case 2
def lnF(d, u, v, D):
    M = sum(d); a, b = d[u], d[v]; p2 = Fr((a - 1) * (b - 1), M - 2)
    return math.log(Fr(M - 1, a * b) * pF(d, u, v, D) / (1 - p2))
if __name__ == "__main__":
    Ds = list(map(int, sys.argv[1].split(','))); ks = list(map(int, sys.argv[2].split(','))); ns = list(map(int, sys.argv[3:]))
    for D in Ds:
        for k in ks:
            for n in ns:
                if n * D % 2 or n < k + D + 3: continue
                d = [D] * n; lp = lnP(d); out = []; tot = 0
                for j in range(1, k + 1):
                    u, v = (j - 1, j) if j < k else (k - 1, 0)
                    d2 = d[:]; d2[u] -= 1; d2[v] -= 1; lp2 = lnP(d2)
                    eG = lp2 - lp - (G0(d2) - G0(d)); eF = lp2 - lp - lnF(d, u, v, D); tot += eG
                    if j == k: pr = float(p_uv(d, u, v) / pF(d, u, v, D) - 1) * n * n
                    out.append("%+.3f/%+.3f" % (eG * n * n / D**2, eF * n * n / D**2)); d, lp = d2, lp2
                print("D=%d k=%d n=%2d  step err_G0/err_F *n^2/D^2: %s | total err_G0*n^2/(kD^2)=%+.3f | Case2 (p/p_F-1)n^2=%+.3f"
                      % (D, k, n, " ".join(out), tot * n * n / (k * D * D), pr), flush=True)
    # r66b's base (D-1 at two vertices): exact p vs r66b's p_hat=d_ud_v/(M-d_u) and vs p_F
    for D in Ds:
        for n in ns:
            if n * D % 2: continue
            b = [D] * n; b[0] = b[1] = D - 1; p = p_uv(b, 0, 1); M = sum(b)
            print("r66b base D=%d n=%d: (p/p_hat-1)n=%+.3f  (pred -2/D=%+.3f)   (p/p_F-1)n^2=%+.3f"
                  % (D, n, float(p / Fr((D - 1)**2, M - D + 1) - 1) * n, -2 / D, float(p / pF(b, 0, 1, D) - 1) * n * n), flush=True)

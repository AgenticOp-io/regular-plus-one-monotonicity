"""r115: Var(Z|G) for Z = #m-factors of a Bernoulli(p) residual R on host C is >= Var(E[Z|k]).
Exact: E[Z|k=|R|] = F(C)*(k)_j/(N)_j, j=nm/2, N=|E(C)|, so relvar(Z|G) >= E[(k)_j^2]/E[(k)_j]^2 - 1 with k~Bin(N,p).
Run: python -I v2/scripts/r115_bim.py"""
from fractions import Fraction as Fr
from itertools import combinations
from math import comb, factorial, lgamma, log, exp

def ff(x, j):  # falling factorial
    r = 1
    for i in range(j): r *= x - i
    return r

def lb_exact(N, p, j):  # E[(k)_j^2]/E[(k)_j]^2 - 1, using (k)_a(k)_b = sum_r C(a,r)C(b,r) r! (k)_{a+b-r}
    num = sum(comb(j, r)**2 * factorial(r) * ff(N, 2*j - r) * p**(2*j - r) for r in range(j + 1))
    return num / (ff(N, j) * p**j)**2 - 1

def lb_brute(N, p, j):
    pm = [comb(N, k) * p**k * (1 - p)**(N - k) for k in range(N + 1)]
    e1 = sum(w * ff(k, j) for k, w in enumerate(pm)); e2 = sum(w * ff(k, j)**2 for k, w in enumerate(pm))
    assert e1 == ff(N, j) * p**j
    return e2 / e1**2 - 1

def factors(edges, n, m):  # number of m-regular spanning subgraphs of edge list (brute force, small)
    cnt = 0
    for S in combinations(edges, n * m // 2):
        deg = [0] * n
        for u, v in S: deg[u] += 1; deg[v] += 1
        cnt += all(x == m for x in deg)
    return cnt

# 1. exact formula vs brute force over the binomial law
for N, p, j in [(12, Fr(1, 3), 3), (12, Fr(1, 3), 6), (10, Fr(1, 5), 4), (15, Fr(2, 7), 5)]:
    assert lb_exact(N, p, j) == lb_brute(N, p, j)

# 2. full enumeration on a small host: C = K_6 minus a perfect matching (4-regular, N=12), p=1/3
n = 6
C = [(u, v) for u in range(n) for v in range(u + 1, n) if (u ^ 1) != v]; N = len(C); p = Fr(1, 3)
for m in (1, 2):
    j = n * m // 2
    Fc = factors(C, n, m)
    by_k = {}  # k -> (count of R, sum Z, sum Z^2)
    for mask in range(1 << N):
        R = [C[i] for i in range(N) if mask >> i & 1]; k = len(R)
        z = factors(R, n, m) if k >= j else 0
        c, s1, s2 = by_k.get(k, (0, 0, 0)); by_k[k] = (c + 1, s1 + z, s2 + z * z)
    EZ = EZ2 = 0
    var_cond = 0
    for k, (c, s1, s2) in by_k.items():
        w = p**k * (1 - p)**(N - k)
        assert Fr(s1, c) == Fr(Fc * ff(k, j), ff(N, j))        # E[Z|k] = F(C)(k)_j/(N)_j exactly
        EZ += w * s1; EZ2 += w * s2
    assert EZ == Fc * p**j
    rel = EZ2 / EZ**2 - 1
    assert rel >= lb_exact(N, p, j) >= 0
    print(f"n=6 m={m}: F(C)={Fc} relvar(Z|G)={float(rel):.4f} >= LB={float(lb_exact(N,p,j)):.4f}")

# 3. asymptotics: log(1+LB) ~ j^2 (1-p)/(N p) ; BIM scale: j=nm/2, Np=n*delta/2 => n m^2/(2 delta)
def log1p_lb(N, p, j):  # log of E[(k)_j^2]/E[(k)_j]^2 via logsumexp, floats
    t = [2*log(comb(j, r)) if False else 2*(lgamma(j+1)-lgamma(r+1)-lgamma(j-r+1)) + lgamma(r+1)
         + (lgamma(N+1)-lgamma(N-(2*j-r)+1)) + (2*j-r)*log(p) for r in range(j+1)]
    mx = max(t); s = mx + log(sum(exp(x-mx) for x in t))
    return s - 2*((lgamma(N+1)-lgamma(N-j+1)) + j*log(p))
for n_, d_, m_ in [(400, 8, 2), (2000, 10, 2), (2000, 20, 4)]:
    dl = max(m_ + 1, round(d_**(2/3))); N = n_*(n_-1)//2 - n_*d_//2; p = (n_*dl/2)/N; j = n_*m_//2
    print(f"n={n_} d={d_} m={m_} delta={dl}: log(1+LB)={log1p_lb(N,p,j):.1f}  n m^2/(2 delta)={n_*m_*m_/(2*dl):.1f}")
    assert log1p_lb(N, p, j) > 5
print("PASS")

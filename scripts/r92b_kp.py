"""r92b: Mayer/polymer representation of f(1+u)=E_{F,H~nu_L} (1+u)^{|F cap H|} and checks of the
Kotecky-Preiss / Barvinok routes against exact enumeration (small n).
nu_L = law of the union of L uniform perfect matchings of K_n conditioned to be pairwise disjoint."""
import itertools, math, random
from fractions import Fraction as Fr
from collections import Counter
import numpy as np

def pms(n):
    def rec(rest):
        if not rest: yield []; return
        a = rest[0]
        for b in rest[1:]:
            r = [x for x in rest if x not in (a, b)]
            for m in rec(r): yield [(a, b)] + m
    return list(rec(list(range(n))))

def edge_index(n):
    return {e: i for i, e in enumerate(itertools.combinations(range(n), 2))}

def nu(n, L):
    """Counter: union bitmask -> number of ordered disjoint L-tuples."""
    E = edge_index(n); M = [sum(1 << E[e] for e in m) for m in pms(n)]
    cnt = Counter()
    def rec(k, used):
        if k == L: cnt[used] += 1; return
        for m in M:
            if not m & used: rec(k + 1, used | m)
    rec(0, 0)
    return cnt

pc = lambda x: bin(x).count('1')

def f_coeffs_direct(cnt):
    """exact law of |F cap H| for F,H iid nu_L (Fractions)."""
    keys = list(cnt); tot = sum(cnt.values()); law = Counter()
    for a in keys:
        for b in keys: law[pc(a & b)] += cnt[a] * cnt[b]
    m = max(law); return [Fr(law[t], tot * tot) for t in range(m + 1)]

def to_u(c):  # sum c_t x^t -> coefficients in u = x-1
    m = len(c) - 1
    return [sum(c[t] * math.comb(t, k) for t in range(k, m + 1)) for k in range(m + 1)]

def mayer_coeffs(cnt):
    """sum_S u^{|S|} p(S)^2, p(S)=P(S subset F): the polymer representation (independence of F,H)."""
    tot = sum(cnt.values()); p = Counter()
    for a, w in cnt.items():           # every subset S of a gets weight w
        bits = [i for i in range(a.bit_length()) if a >> i & 1]
        for r in range(len(bits) + 1):
            for S in itertools.combinations(bits, r): p[sum(1 << i for i in S)] += w
    out = Counter()
    for S, w in p.items(): out[pc(S)] += Fr(w, tot) ** 2
    return [out[k] for k in range(max(out) + 1)], {S: Fr(w, tot) for S, w in p.items()}

def rho_u(cu):
    r = np.roots([float(c) for c in cu[::-1]]); return min(abs(r)), r[np.argmin(abs(r))]

if __name__ == '__main__':
    # 1. PROVED identity check: f(1+u) = sum_S u^|S| p(S)^2
    for n, L in [(6, 1), (6, 2), (8, 1), (8, 2), (8, 3)]:
        cnt = nu(n, L)
        cu = to_u(f_coeffs_direct(cnt)); cm, p = mayer_coeffs(cnt)
        assert cu == cm, (n, L)
        r, z = rho_u(cu)
        # 2. factorisation defect of p on two vertex-disjoint edges (the "pair potential" KP must absorb)
        E = edge_index(n); e1, e2, e3 = 1 << E[(0, 1)], 1 << E[(2, 3)], 1 << E[(0, 2)]
        d_far = float(p[e1 | e2] / (p[e1] * p[e2]) - 1)
        d_adj = float(p.get(e1 | e3, 0) / (p[e1] * p[e3]) - 1)
        # KP sum per vertex: |u| * sum_{e ni v} p(e)^2 * #(H-edges)... = |u| L^2/(n-1) at first order
        a1 = float(cm[1]) * 2 / n          # sum_{e ni v} p(e)^2 = 2 a_1 / n
        print(f'n={n} L={L}: identity OK; rho_u={r:.3f} (zero {z:.3f}), rho*L/n={r*L/n:.3f}, '
              f'rho*L^2/n={r*L*L/n:.3f}; per-vertex activity/|u|={a1:.4f} (L^2/(n-1)={L*L/(n-1):.4f}); '
              f'p-defect far={d_far:+.4f} adj={d_adj:+.4f}')
    # 3. L=1 closed form: f(1+u)=sum_k u^k m_k(K_n) [(n-2k-1)!!/(n-1)!!]^2  (PROVED, exact check)
    df = lambda m: math.prod(range(m, 0, -2)) if m > 0 else 1
    for n in (6, 8):
        cm, _ = mayer_coeffs(nu(n, 1))
        mk = lambda k: Fr(math.factorial(n), math.factorial(n - 2 * k) * 2 ** k * math.factorial(k))
        assert cm == [mk(k) * Fr(df(n - 2 * k - 1), df(n - 1)) ** 2 for k in range(n // 2 + 1)]
    print('L=1 closed form OK')
    # 4. L=1 zero radius for large n via closed form (NUMERICS)
    for n in (10, 20, 40, 80):  # n>=160: float roots unreliable
        c = [math.comb(n, 2 * k) * df(2 * k - 1) * (df(n - 2 * k - 1) / df(n - 1)) ** 2 for k in range(n // 2 + 1)]
        mx = max(c); r, z = rho_u([x / mx for x in c])
        print(f'L=1 n={n}: rho_u={r:.3f} rho/n={r/n:.4f} zero={z:.3f}')
    # 5. Barvinok ratio: for fixed H, R_e(u)=Z_H(u | e forced)/Z_H(u)... test the sector of the one-edge ratio
    #    f_H(1+u)/f_{H-e}(1+u) on |u|=eps n/L^2 (NUMERICS, small n)
    for n, L in [(8, 2), (8, 3)]:
        cnt = nu(n, L); keys = list(cnt); tot = sum(cnt.values()); random.seed(2)
        worst = 0
        for H in random.sample(keys, 20):
            bits = [i for i in range(H.bit_length()) if H >> i & 1]
            for i in bits:
                Hm = H & ~(1 << i)
                for th in np.linspace(0, 2 * np.pi, 49):
                    u = 0.5 * n / L ** 2 * np.exp(1j * th)
                    zf = sum(w * (1 + u) ** pc(H & k) for k, w in cnt.items()) / tot
                    zm = sum(w * (1 + u) ** pc(Hm & k) for k, w in cnt.items()) / tot
                    worst = max(worst, abs(np.angle(zf / zm)))
        print(f'Barvinok one-edge ratio n={n} L={L}, |u|=0.5n/L^2: max |arg ratio| = {worst:.3f} rad')

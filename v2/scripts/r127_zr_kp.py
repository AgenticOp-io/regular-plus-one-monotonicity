"""r127: (Z_R) via polymer gas from sigma-relabelling + Kotecky-Preiss. Run: python -I v2/scripts/r127_zr_kp.py
A. exact Fractions (n=6,8): E_sigma C(T,k) = sum_{S' in F,|S'|=k} inj(S',H)/(n)_v, inj<=n^c L^(v-c);
   vertex-disjoint components: inj(S') <= prod inj(gamma_i) (images must be disjoint) -> the global soft coupling.
B. absolute-value (majorant) KP threshold of the tree-polymer gas: z* = max_y y/Phi(y),
   Phi(y)=sum_c C(L-1,c)^2 c! y^c; z=|u|/n. Shows z* ~ 1/(e L^2), i.e. radius n/(eL^2), NOT n/L."""
import itertools, math
from fractions import Fraction as Fr
import mpmath as mp

def ff(x, k): return math.prod(range(x, x - k, -1))

def cycles(n, sizes):
    E, s = [], 0
    for c in sizes:
        E += [tuple(sorted((s + i, s + (i + 1) % c))) for i in range(c)]; s += c
    assert s == n
    return E

def comps(S):
    par = {}
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in S: par.setdefault(a, a); par.setdefault(b, b); par[f(a)] = f(b)
    cl = {}
    for x in par: cl.setdefault(f(x), []).append(x)
    return len(par), [set(v) for v in cl.values()]

def inj(S, Hset, n):  # injective maps V(S)->[n] sending S-edges to H-edges
    V = sorted({x for e in S for x in e}); idx = {v: i for i, v in enumerate(V)}
    adj = {x: [y for y in range(n) if tuple(sorted((x, y))) in Hset] for x in range(n)}
    cnt = 0
    def rec(i, img):
        nonlocal cnt
        if i == len(V): cnt += 1; return
        for x in range(n):
            if x in img: continue
            img.append(x)
            if all(tuple(sorted((img[idx[a]], img[idx[b]]))) in Hset for a, b in S
                   if idx[a] <= i and idx[b] <= i and max(idx[a], idx[b]) == i): rec(i + 1, img)
            img.pop()
    rec(0, []); return cnt

def partA():
    L = 2
    for n, Fs, Hs in [(6, [6], [6]), (8, [8], [4, 4]), (8, [4, 4], [8])]:
        F = cycles(n, Fs); Hset = set(cycles(n, Hs))
        law = {}
        for p in itertools.permutations(range(n)):
            t = sum(tuple(sorted((p[a], p[b]))) in Hset for a, b in F); law[t] = law.get(t, 0) + 1
        N = math.factorial(n)
        for k in range(0, 5):
            EC = Fr(sum(c * math.comb(t, k) for t, c in law.items()), N)
            tot = Fr(0)
            for S in itertools.combinations(F, k):
                if k == 0: tot += 1; continue
                v, cl = comps(S); I = inj(S, Hset, n)
                assert I <= n ** len(cl) * L ** (v - len(cl))
                tot += Fr(I, ff(n, v))
                if len(cl) > 1:  # global coupling: joint injective count <= product of component counts
                    prod = 1
                    for c in cl: prod *= inj([e for e in S if e[0] in c], Hset, n)
                    assert I <= prod
            assert tot == EC, (n, Fs, Hs, k)
        print(f'A: n={n} F={Fs} H={Hs}: E C(T,k)=sum inj/(n)_v exact, k<=4; inj <= n^c L^(v-c); joint <= product: OK')

def zstar(L):
    mp.mp.dps = 30
    Phi = lambda y: sum(mp.binomial(L - 1, c) ** 2 * mp.factorial(c) * y ** c for c in range(L))
    best = mp.mpf(0)
    for t in range(-400, 600):
        y = mp.mpf(10) ** (mp.mpf(t) / 100 - 3) / L ** 2 * 10
        best = max(best, y / Phi(y))
    return best

def partB():
    print('B: KP majorant threshold z*=|u|/n (tree gas), radius n z*; compare 1/(e L^2) and true ~0.4/L')
    for L in (2, 3, 4, 8, 16, 32, 64, 128):
        z = zstar(L)
        print(f'   L={L:4d}  z* L^2={float(z*L*L):.3f}  z* L={float(z*L):.4f}  (true rho L/n ~0.4)')
        if L >= 8: assert 0.3 < z * L * L < 0.6          # tends to a constant (~0.4)
    z1, z2 = zstar(32) * 32, zstar(128) * 128
    assert z2 < z1 / 3   # radius*L/n -> 0: majorant KP cannot give c n/L
    # exact Laguerre-type growth: majorant sum at |u|=c n/L is >= e^{~cL}
    c = mp.mpf(1) / 2
    for L in (16, 64, 256):
        Phi = sum(mp.binomial(L - 1, k) ** 2 * mp.factorial(k) * (c / L) ** k for k in range(L))
        print(f'   Phi(c/L), c=1/2, L={L}: log Phi / L = {float(mp.log(Phi)/L):.3f}'); assert mp.log(Phi) > 0.2 * L
    print('B: OK')

partA(); partB(); print('r127 PASS')

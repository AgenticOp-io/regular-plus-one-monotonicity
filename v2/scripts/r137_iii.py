"""r137: chi^2(nu_D|mu_D) at FIXED host edge count M (Lemma H of r135: edge-count factor cancels, so G(n,M) is the right host).
python -I r137_iii.py   (< 10 min).  nu_M(F) ∝ h_M(F) = E[1/N_D(F u R)], R uniform m-subset of the K=E-k edges off F, m=M-k.
1+chi2_M = E_mu h_M^2/(E_mu h_M)^2.  Then dTV <= sqrt(chi2)/2.
A. exact, all iso types (n=6,7,8; D=2,3), via zeta transform of the factor-indicator.
B. paired MC at n=10,12 (D=2,3): estimator Cov_F(a,a')/mean(a)^2 with a=1/N(F u R), a'=1/N(F u R') independent R,R' (unbiased numerator);
   control variate: none (see note).  Reports value +- se and whether it resolves 0."""
import math, random, sys, time
from fractions import Fraction as Fr
from itertools import combinations
import numpy as np
sys.path.insert(0, __file__.rsplit("r137", 1)[0])
import r117_config_split as R  # noqa: E402
from r135_ui import zeta  # noqa: E402


def hm_exact(Gr, F, facs, m):
    E = len(Gr.E)
    off = [i for i in range(E) if not F >> i & 1]
    K = len(off)
    idx = np.zeros(len(facs), dtype=np.int64)
    for j, i in enumerate(off):
        idx |= ((facs >> i) & 1) << j
    N = zeta(np.bincount(idx, minlength=1 << K).astype(np.int64), K)
    pc = np.array([bin(r).count("1") for r in range(1 << K)], dtype=np.int64)
    sel = N[pc == m]
    assert (sel >= 1).all()
    vals, cnt = np.unique(sel, return_counts=True)
    return sum(Fr(int(c), int(v)) for v, c in zip(vals, cnt)) / math.comb(K, m)


def part_a():
    rows = []
    for n, D in ((6, 2), (7, 2), (8, 2), (6, 3), (8, 3)):
        Gr = R.Graphs(n); E = len(Gr.E); k = D * n // 2
        full = (1 << E) - 1
        Fs = Gr.factors(full, D)
        R.OMEGA.setdefault(n, {}).setdefault(D, len(Fs)); assert R.OMEGA[n][D] == len(Fs)
        facs = np.array(Fs, dtype=np.int64)
        members = {}
        for f in Fs: members.setdefault(Gr.typ(f, D), []).append(f)
        mu = {t: Fr(len(v), len(Fs)) for t, v in members.items()}
        assert all(mu[t] == Gr.types[t][0] for t in mu)
        for frac in (Fr(1, 2), Fr(3, 4)):
            m = round(frac * (E - k))
            if E - k > 20 + 0: continue
            h = {}
            for t, fs in members.items():
                hs = {hm_exact(Gr, f, facs, m) for f in fs[:2]}
                assert len(hs) == 1; h[t] = hs.pop()
            Eh = sum(mu[t] * h[t] for t in mu)
            g = {t: h[t] / Eh for t in mu}
            c2 = sum(mu[t] * g[t] ** 2 for t in mu) - 1
            tv = sum(abs(g[t] - 1) * mu[t] for t in mu) / 2
            assert tv ** 2 <= c2 / 4   # TV <= sqrt(chi2)/2
            assert sum(mu[t] * g[t] for t in mu) == 1
            # Lemma H: 1+chi2 = |Omega| sum_F nu(F)^2
            assert sum(Fr(len(members[t])) * (mu[t] * g[t] / len(members[t])) ** 2 * len(Fs) for t in mu) == 1 + c2
            rows.append((n, D, m + k, len(mu), float(c2), float(tv)))
    print(" A exact: n D M types chi2_M TV")
    for r in rows: print("   %d %d %3d %4d %.3e %.3e" % r)
    return rows


def countN(adj, n, D):
    memo = {}
    def N(res):
        v = next((i for i in range(n) if res[i]), None)
        if v is None: return 1
        if res in memo: return memo[res]
        nb = [u for u in adj[v] if u > v and res[u] > 0]
        tot = 0
        if len(nb) >= res[v]:
            for S in combinations(nb, res[v]):
                r = list(res); r[v] = 0
                ok = True
                for u in S:
                    r[u] -= 1
                tot += N(tuple(r))
        memo[res] = tot; return tot
    return N(tuple([D] * n))


def sample_mu(n, D, rng):
    while True:
        pts = [v for v in range(n) for _ in range(D)]; rng.shuffle(pts)
        Es = set()
        for i in range(0, len(pts), 2):
            a, b = pts[i], pts[i + 1]; e = (min(a, b), max(a, b))
            if a == b or e in Es: break
            Es.add(e)
        else: return Es


def part_b(n, D, nF, seed, tmax):
    rng = random.Random(seed)
    E = [(i, j) for i in range(n) for j in range(i + 1, n)]
    k = D * n // 2; m = round(0.5 * (len(E) - k))
    t0 = time.time(); A = []; Bm = []
    while len(A) < nF and time.time() - t0 < tmax:
        F = sample_mu(n, D, rng); off = [e for e in E if e not in F]
        a = []
        for _ in range(2):
            adj = [[] for _ in range(n)]
            for x, y in list(F) + rng.sample(off, m): adj[x].append(y); adj[y].append(x)
            for l in adj: l.sort()
            a.append(1.0 / countN(adj, n, D))
        A.append(a)
    A = np.array(A); S = len(A)
    mean = A.mean(); cov = A[:, 0] * A[:, 1]
    est = (cov.mean() - mean ** 2) / mean ** 2
    # delta-method se via per-F influence
    infl = (cov - 2 * mean * A.mean(1)) / mean ** 2 + 2 * (cov.mean() * A.mean(1)) / mean ** 3
    se = infl.std(ddof=1) / math.sqrt(S)
    print(f" B n={n} D={D} M={m+k} S={S} chi2_M~{est:+.3e} +- {se:.1e}  (cv of a: {A.std()/mean:.2f})  [{time.time()-t0:.0f}s]")
    return est, se


if __name__ == "__main__":
    rows = part_a()
    for n, D, nF, tm in ((10, 2, 20000, 100), (10, 3, 20000, 150), (12, 2, 20000, 100), (12, 3, 20000, 150)):
        part_b(n, D, nF, 1, tm)
    print("PASS")

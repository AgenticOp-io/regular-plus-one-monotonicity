"""r163: checks for estimate (F) of r161 (host-averaged McKay main term flat over d-regular G).

Run: python -I v2/scripts/r163_F.py [quick]
Parts (see v2/notes/r163_F.md):
  1. exact (Fractions) vertex law under the g! weight: d-S is truncated Poisson; joint cumulants of c incident
     edge indicators vs the bound c^{c-2} rho^{c/2} d^{1-c/2}.
  2. exact integer check of the Ihara-Bass trace identity N_k = tr P_k(A) + (|E|-n)(1+(-1)^k).
  3. exact enumeration H_k(G) = sum_{Z subset G, |Z|=k} prod_v deg_Z(v)! on small d-regular G; does
     the one-loop statistic Lam_u(G) = -1/2 sum_{i>=2} log(1-u a_i+q u^2), u = rho, explain the spread of log H_k?
  4. MC over random d-regular G (n=200,400): Var Ntilde_k / (2k q^k) for k=3..8 (input (CV)), and the spread
     of Lam_u at r162's parameters vs the series prediction sqrt(sum_k (u^2 q)^k/(2k)).
"""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
import networkx as nx

QUICK = len(sys.argv) > 1 and sys.argv[1] == "quick"


def ff(a, j):
    r = 1
    for i in range(j):
        r *= (a - i)
    return r


# ---------- Part 1: vertex law ----------
def vertex_law(d, eta):
    """P(S=s) proportional to binom(d,s) s! eta^s = (d)_s eta^s (S = number of Z-edges at a vertex)."""
    w = [Fr(1)]
    for s in range(1, d + 1):
        w.append(w[-1] * (d - s + 1) * eta)
    Z = sum(w)
    return [x / Z for x in w]


def set_partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def joint_cumulant(M, c):
    kap = Fr(0)
    for p in set_partitions(list(range(c))):
        t = Fr((-1) ** (len(p) - 1) * math.factorial(len(p) - 1))
        for B in p:
            t *= M[len(B)]
        kap += t
    return kap


def part1():
    print("== Part 1: vertex law under g! (exact Fractions) ==")
    # untruncated Poisson: E[tau_1..tau_j] = beta^j/(d)_j, so kappa_c(tau) = pi^c * kt_c with kt_c the joint cumulant of
    # the 'moments' d^j/(d)_j; K_c(d) := d^{c-1} kt_c should converge (Mayer: connected structures cost d^{-(c-1)}).
    Ds = [50, 200] if QUICK else [50, 200, 800]
    K = {}
    for d in Ds:
        Mt = [Fr(d ** j, ff(d, j)) for j in range(7)]
        K[d] = {c: float(joint_cumulant(Mt, c) * d ** (c - 1)) for c in range(2, 7)}
        assert abs(K[d][2] - d / (d - 1)) < 1e-12
        print(f" untruncated d={d}: K_c = d^(c-1) kt_c, c=2..6: " + " ".join(f"{K[d][c]:.3f}" for c in range(2, 7)))
    print(" d   eps   m        rho=mu(2)  pi/((d-1)m) | c: [kappa_c/(m(1-m))^{c/2}] / [K_c rho^{c/2} d^{1-c/2}]")
    for d in Ds:
        for eps in (Fr(3, 10), Fr(1, 2)):
            beta = (1 - eps) * d               # mean of d-S (untruncated)
            P = vertex_law(d, 1 / beta)
            # exact Poisson structure: P(d-S=j+1)/P(d-S=j) = beta/(j+1)
            for j in range(0, 5):
                assert P[d - j - 1] / P[d - j] == beta / (j + 1)
            M = [sum(P[s] * ff(s, j) for s in range(d + 1)) / ff(d, j) for j in range(7)]  # E sigma_1..sigma_j
            m = M[1]
            v = m * (1 - m)
            rho = (M[2] - m * m) / v
            pi = 1 - m
            rho_f = pi / ((d - 1) * m)
            # untruncated Poisson gives rho = pi/((d-1)m) exactly; truncation at d-S <= d is the only deviation
            if float(eps) * math.sqrt(d) >= 4:  # truncation point >= 4 sd above the Poisson mean
                assert abs(float(rho / rho_f) - 1) < 1e-3, (d, eps, float(rho / rho_f))
            out = []
            for c in range(3, 7):
                ratio = float(abs(joint_cumulant(M, c))) / float(v) ** (c / 2)
                bound = K[d][c] * float(rho) ** (c / 2) * d ** (1 - c / 2)
                out.append(f"{c}:{ratio / bound:.3f}")
                if float(eps) * math.sqrt(d) >= 4:
                    # scaling check only: high cumulants feel the truncation tail of d-S, so allow a factor 1.5
                    assert 2 / 3 < ratio / bound < 1.5, (d, eps, c, ratio, bound)
            print(f" {d:<4}{float(eps):<6}{float(m):<9.4f}{float(rho):<11.5f}{float(rho_f):<13.5f}| " + " ".join(out))


# ---------- Part 2: Ihara-Bass ----------
def nb_traces(G, kmax):
    arcs = [(u, v) for u, v in G.edges()] + [(v, u) for u, v in G.edges()]
    idx = {a: i for i, a in enumerate(arcs)}
    B = np.zeros((len(arcs), len(arcs)), dtype=np.int64)
    for (u, v), i in idx.items():
        for w in G.neighbors(v):
            if w != u:
                B[i, idx[(v, w)]] = 1
    out, P = [], np.eye(len(arcs), dtype=np.int64)
    for _ in range(kmax):
        P = P @ B
        out.append(int(np.trace(P)))
    return out


def chebyshev_traces(G, kmax, q):
    """tr P_k(A), P_0=2, P_1=a, P_{k+1}=a P_k - q P_{k-1}; exact integers (int64; asserted no overflow risk below)."""
    A = nx.to_numpy_array(G, nodelist=sorted(G.nodes()), dtype=np.int64)
    n = A.shape[0]
    Pm, P = 2 * np.eye(n, dtype=np.int64), A.copy()
    out = []
    for _ in range(kmax):
        out.append(int(np.trace(P)))
        Pm, P = P, A @ P - q * Pm
    return out


def part2():
    print("== Part 2: Ihara-Bass trace identity (exact integers) ==")
    for (d, n, seed) in [(3, 10, 1), (4, 10, 2), (5, 12, 3), (6, 14, 4)]:
        G = nx.random_regular_graph(d, n, seed=seed)
        q, E = d - 1, G.number_of_edges()
        N = nb_traces(G, 8)
        T = chebyshev_traces(G, 8, q)
        for k in range(1, 9):
            assert N[k - 1] == T[k - 1] + (E - n) * (1 + (-1) ** k), (d, n, k)
        print(f" d={d} n={n}: N_1..N_8 = {N}  identity holds k=1..8")


# ---------- helpers ----------
def rho_for_sigma(d, sigma):
    """BP edge density m=sigma under the g! vertex weight; return rho = mu(2) (float)."""
    s = np.arange(d + 1)
    lff = np.array([math.lgamma(d + 1) - math.lgamma(d - x + 1) for x in s])
    lo, hi = -60.0, 60.0
    for _ in range(200):
        le = (lo + hi) / 2
        w = np.exp(lff + s * le - (lff + s * le).max())
        w /= w.sum()
        if (w * s).sum() / d < sigma:
            lo = le
        else:
            hi = le
    m = (w * s).sum() / d
    m2 = (w * s * (s - 1)).sum() / (d * (d - 1))
    return (m2 - m * m) / (m * (1 - m))


def lam_u(eigs_nontriv, u, q):
    t = 1 - u * eigs_nontriv + q * u * u
    assert (t > 0).all()
    return -0.5 * np.log(t).sum()


def nontriv_eigs(G):
    a = np.sort(np.linalg.eigvalsh(nx.to_numpy_array(G)))
    return a[:-1]  # drop the trivial eigenvalue d (graphs are connected; asserted by caller)


# ---------- Part 3: exact small graphs ----------
def logH_k(G, k):
    edges = list(G.edges())
    n = G.number_of_nodes()
    lf = np.array([math.lgamma(i + 1) for i in range(n + 1)])
    eu = np.array([e[0] for e in edges]); ev = np.array([e[1] for e in edges])
    combos = np.array(list(itertools.combinations(range(len(edges)), k)), dtype=np.int64)
    deg = np.zeros((combos.shape[0], n), dtype=np.int64)
    rows = np.repeat(np.arange(combos.shape[0]), k)
    np.add.at(deg, (rows, eu[combos].ravel()), 1)
    np.add.at(deg, (rows, ev[combos].ravel()), 1)
    x = lf[deg].sum(axis=1)
    mx = x.max()
    return mx + math.log(np.exp(x - mx).sum())


def part3():
    print("== Part 3: exact log H_k(G) over random d-regular G vs one-loop Lam_rho(G) ==")
    print(" n  d  k/|E|  rho    #G  sd(logH)  sd(Lam)  slope  R^2   sd(resid)")
    cfgs = [(12, 3, 9, 18), (10, 4, 10, 20), (10, 4, 12, 20), (8, 5, 12, 20)]
    if QUICK:
        cfgs = cfgs[:2]
    for (n, d, k, E) in cfgs:
        q = d - 1
        seen, X, Yv = set(), [], []
        rho = rho_for_sigma(d, k / E)
        for seed in range(400):
            G = nx.random_regular_graph(d, n, seed=seed)
            if not nx.is_connected(G):
                continue
            h = tuple(np.round(nontriv_eigs(G), 6))  # spectrum as a dedupe key (WL hashing cannot separate regular graphs)
            if h in seen:
                continue
            seen.add(h)
            Yv.append(logH_k(G, k))
            X.append(lam_u(nontriv_eigs(G), rho, q))
            if len(X) >= (12 if QUICK else 40):
                break
        X, Yv = np.array(X), np.array(Yv)
        b, a = np.polyfit(X, Yv, 1)
        res = Yv - (a + b * X)
        r2 = 1 - res.var() / Yv.var()
        print(f" {n:<3}{d:<3}{k / E:<7.2f}{rho:<7.3f}{len(X):<4}{Yv.std():<10.4f}{X.std():<9.4f}{b:<7.3f}{r2:<6.3f}{res.std():.4f}")


# ---------- Part 4: MC over random regular graphs ----------
def sample_graph(d, n, rng):
    G = nx.random_regular_graph(d, n, seed=int(rng.integers(2 ** 31)))
    nx.double_edge_swap(G, nswap=2 * G.number_of_edges(), max_tries=10 ** 7, seed=int(rng.integers(2 ** 31)))
    return G


def part4():
    print("== Part 4: MC, Var(Ntilde_k)/(2k q^k) [input (CV)] and sd(Lam_rho) vs prediction ==")
    rng = np.random.default_rng(163)
    NS = 60 if QUICK else 300
    cfgs = [(200, 8), (200, 16), (200, 32), (400, 16), (400, 40)]
    if QUICK:
        cfgs = cfgs[:2]
    for (n, d) in cfgs:
        q = d - 1
        assert n * q ** 8 * 4 < 2 ** 62  # int64 headroom for tr P_8(A)
        Nt, lam, lam2max = [], {0.3: [], 0.5: []}, 0.0
        for _ in range(NS):
            G = sample_graph(d, n, rng)
            assert all(x == d for _, x in G.degree())
            T = chebyshev_traces(G, 8, q)
            Nt.append([T[k - 1] - (q ** k + 1) for k in range(3, 9)])
            a = nontriv_eigs(G)
            lam2max = max(lam2max, np.abs(a).max() / (2 * math.sqrt(q)))
            for eps in lam:
                lam[eps].append(lam_u(a, rho_for_sigma(d, eps), q))
        Nt = np.array(Nt, dtype=float)
        ratios = [Nt[:, k - 3].var(ddof=1) / (2 * k * q ** k) for k in range(3, 9)]
        se = math.sqrt(2 / (NS - 1))
        print(f" n={n} d={d} NS={NS}  max|a_i|/2sqrt(q)={lam2max:.3f}  d^2/n={d * d / n:.2f}  d^5/n={d ** 5 / n:.3g}")
        print("   Var Ntilde_k/(2k q^k), k=3..8: " + " ".join(f"{r:.2f}" for r in ratios) + f"   (rel. SE ~{se:.2f})")
        for eps, L in lam.items():
            rho = rho_for_sigma(d, eps)
            pred = math.sqrt(sum((rho * rho * q) ** k / (2 * k) for k in range(3, 60)))
            print(f"   eps={eps}: eps^2 d={eps * eps * d:.1f} rho={rho:.4f} rho*sqrt(q)={rho * math.sqrt(q):.3f}"
                  f"  sd(Lam)={np.std(L, ddof=1):.5f}  pred={pred:.5f}  ratio={np.std(L, ddof=1) / pred:.2f}")


if __name__ == "__main__":
    part1()
    part2()
    part3()
    part4()
    print("ALL ASSERTS PASSED")

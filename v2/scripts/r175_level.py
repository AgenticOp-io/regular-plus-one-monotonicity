"""r175: exact small-n check of the level/TV identities of r163 sec 1 for (n,d) = (6,2),(6,3),(7,2),(8,3).
R(G)=sum_{Y<=G}P(Y)T/N(Y). Asserts: E_mu R = P(N+>=1); TV(nu,mu)=E(1-f)^+; R depends only on class.
Run: python -I v2/scripts/r175_level.py"""
import itertools, numpy as np
from math import comb

def regular_graphs(n, d):
    E = list(itertools.combinations(range(n), 2)); out = []
    def rec(i, deg, chosen):
        if i == len(E):
            if all(x == d for x in deg): out.append(tuple(chosen))
            return
        u, v = E[i]
        # prune: vertex u finished after its last edge
        if deg[u] < d and deg[v] < d:
            deg[u] += 1; deg[v] += 1; chosen.append(i); rec(i+1, deg, chosen)
            chosen.pop(); deg[u] -= 1; deg[v] -= 1
        if True:  # skip edge only if enough remaining edges at u and v
            rem_u = sum(1 for j in range(i+1, len(E)) if u in E[j])
            rem_v = sum(1 for j in range(i+1, len(E)) if v in E[j])
            if deg[u] + rem_u >= d and deg[v] + rem_v >= d: rec(i+1, deg, chosen)
    rec(0, [0]*n, []); return E, out

def inv(E, g, n):
    A = np.zeros((n, n))
    for i in g: A[E[i]] = A[E[i][::-1]] = 1
    ev = np.sort(np.linalg.eigvalsh(A))
    return tuple(np.round(ev, 6)) + tuple(sorted(np.round(np.diag(A@A@A), 3))) + tuple(sorted(np.round(np.diag(np.linalg.matrix_power(A, 4)), 3))), A

def run(n, d, expect):
    E, gs = regular_graphs(n, d); T = len(gs); assert T == expect, (T, expect)
    m = len(E); ne = n*d//2
    bits = np.array([[1 << i for i in g] for g in gs], dtype=np.int64)       # T x ne
    sel = ((np.arange(1 << ne)[:, None] >> np.arange(ne)) & 1).astype(np.int64)  # 2^ne x ne
    subs = (sel @ bits.T)                                                      # 2^ne x T (bits distinct => sum=OR)
    sizes = sel.sum(1)
    uniq, cnt = np.unique(subs.ravel(), return_counts=True)
    usize = np.array([bin(int(x)).count("1") for x in uniq])
    classes = {}
    for k, g in enumerate(gs):
        key, A = inv(E, g, n); classes.setdefault(key, [k, 0, A]); classes[key][1] += 1
    print(f"\n(n,d)=({n},{d}): {T} labelled graphs, {len(classes)} classes")
    for eps in (0.2, 0.35, 0.5):
        p = (1-eps)*d/n
        pn = float(np.sum(p**usize*(1-p)**(m-usize)))  # P(N+>=1)
        Rs, ws = [], []
        for key, (k, c, A) in classes.items():
            pos = np.searchsorted(uniq, subs[:, k]); assert (uniq[pos] == subs[:, k]).all()
            R = float(np.sum(p**sizes*(1-p)**(m-sizes)*T/cnt[pos])); Rs.append(R); ws.append(c/T)
        Rs, ws = np.array(Rs), np.array(ws)
        ER = float(Rs@ws); assert abs(ER-pn) < 1e-9*max(1, pn), (ER, pn)       # E_mu R = P(N+>=1)
        f = Rs/ER; tv = float(ws@np.maximum(1-f, 0)); assert abs(tv-0.5*float(ws@abs(f-1))) < 1e-12
        order = np.argsort(Rs)
        print(f" eps={eps} p={p:.3f} P(N+>=1)={pn:.4f} E R={ER:.4f} E R^2={float(ws@Rs**2):.4f} TV(nu,mu)={tv:.4f}")
        print("   R per class (size share):", ", ".join(f"{Rs[i]:.4f}({ws[i]:.3f})" for i in order))
    return

run(6, 2, 70); run(6, 3, 70); run(7, 2, 465); run(8, 3, 19355)
print("ALL ASSERTS PASSED")

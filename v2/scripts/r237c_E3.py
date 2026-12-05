# r237c: exact checks for Lemma E3 (P_d(simple) = e^{G0}(1 + h(s)/n) + O(n^-2)) and its use.
# Run: python -I v2/scripts/r237c_E3.py   (run from repo root; imports r56_dp by path)
# Parts A,B,D,E are exact (Fractions / sympy) and are the checks the proof cites.
# Part C (exact DP vs the expansion at n <= 60) is a sanity check only.
import itertools, math, sys, os
from fractions import Fraction as F
import sympy as sp

# ---------- A. defect-1 shapes: signed site-set counts by brute force ----------
# Points of vertex v are (v,i), i < deg[v]. Sites: loop site = one pair inside a vertex;
# double site = two point-disjoint pairs joining the same two distinct vertices.
# For a partial matching P, w(P) = sum over sets A of sites with union(A) = P of (-1)^|A|.
def weights(deg, maxpairs):
    pts = [(v, i) for v in range(len(deg)) for i in range(deg[v])]
    allpairs = [frozenset(p) for p in itertools.combinations(pts, 2)]
    out = {}
    def rec(start, used, P):
        if P:
            yield list(P)
        if len(P) == maxpairs:
            return
        for idx in range(start, len(allpairs)):
            a, b = tuple(allpairs[idx])
            if a in used or b in used:
                continue
            P.append(allpairs[idx]); used |= {a, b}
            yield from rec(idx + 1, used, P)
            P.pop(); used -= {a, b}
    for P in rec(0, set(), []):
        loops = [frozenset([p]) for p in P if len({q[0] for q in p}) == 1]
        cross = [p for p in P if len({q[0] for q in p}) == 2]
        doubles = [frozenset([p, q]) for p, q in itertools.combinations(cross, 2)
                   if {x[0] for x in p} == {x[0] for x in q}]
        sites = loops + doubles
        Pset = set(P); w = 0
        for r in range(1, len(sites) + 1):
            for A in itertools.combinations(sites, r):
                if set().union(*A) == Pset:
                    w += (-1) ** r
        if w == 0:
            continue
        V = {q[0] for p in P for q in p}
        # connectivity of the vertex multigraph
        comp = {v: v for v in V}
        def find(v):
            while comp[v] != v:
                v = comp[v]
            return v
        for p in P:
            a, b = [q[0] for q in p]
            comp[find(a)] = find(b)
        if len({find(v) for v in V}) != 1 or V != set(range(len(deg))):
            continue
        key = len(P) - len(V)          # excess of the connected spanning union
        out[key] = out.get(key, 0) + w
    return out

ff = lambda d, r: math.prod(range(d - r + 1, d + 1))
for a in range(0, 7):                       # one vertex: excess 0 = -loop sites, excess 1 = (a)_4/8
    w = weights([a], 2)
    assert w.get(0, 0) == -ff(a, 2) // 2 and w.get(1, 0) == F(ff(a, 4), 8), (a, w)
for a in range(0, 5):
    for b in range(0, 5):                   # two vertices
        w = weights([a, b], 3)
        assert w.get(0, 0) == -F(ff(a, 2) * ff(b, 2), 2), (a, b, w)
        ex1 = F(ff(a, 3) * ff(b, 3), 3) + F(ff(a, 4) * ff(b, 2), 4) + F(ff(b, 4) * ff(a, 2), 4)
        assert w.get(1, 0) == ex1, (a, b, w)
for deg in [(2, 4, 2), (4, 2, 3), (3, 4, 4), (4, 4, 4), (2, 2, 2), (3, 3, 3)]:  # three vertices
    w = weights(list(deg), 4)
    ex1 = sum(F(ff(deg[c], 4) * math.prod(ff(deg[o], 2) for o in range(3) if o != c), 4) for c in range(3))
    assert w.get(0, 0) == 0 and w.get(1, 0) == ex1, (deg, w)
for deg in [(2, 2, 2, 2), (3, 2, 2, 2), (3, 3, 2, 2)]:   # four vertices: no excess <= 1 connected union
    w = weights(list(deg), 5)
    assert w.get(0, 0) == 0 and w.get(1, 0) == 0, (deg, w)
print("A: defect-0/1 signed site-set counts verified by brute force (1-4 vertices)")

# ---------- B. the 1/n coefficient h(s) ----------
x, y, s1, s2, s3, s4 = sp.symbols('x y s1 s2 s3 s4', positive=True)
J = 14
# signed Poisson identities: sum_{j,k} (-x)^j (-y)^k/(j!k!) * P(j+2k) as power series, to degree J
def series_sum(P):
    return sp.expand(sum((-x) ** j * (-y) ** k / (sp.factorial(j) * sp.factorial(k)) * P(j + 2 * k)
                         for j in range(J) for k in range(J) if j + k < J))
def trunc(e):
    e = sp.expand(e); return sum(t for t in e.as_ordered_terms() if sp.Poly(t, x, y).total_degree() < J)
E0 = sp.exp(-x - y)
ser = lambda e: trunc(sp.series(sp.series(e, x, 0, J).removeO(), y, 0, J).removeO())
assert sp.expand(series_sum(lambda q: q**2) - ser(E0 * ((x + 2*y)**2 - x - 4*y))) == 0
assert sp.expand(series_sum(lambda q: sp.binomial(q, 2)) - ser(E0 * ((x + 2*y)**2 - 2*y) / 2)) == 0
X = s2 / (2 * s1); Y = X**2
h0 = (((x + 2*y)**2 - x - 4*y) / s1 - ((x + 2*y)**2 - 2*y) / 2 * (s4 + 4*s3 + 2*s2) / s2**2).subs({x: X, y: Y})
h1 = s4 / (8 * s1**2) + s3**2 / (6 * s1**3) + s2 * s4 / (4 * s1**3) + s2**2 * s4 / (8 * s1**4)
h = sp.simplify(h0 + h1)
# no s2 in a denominator: h*s1^4 is a polynomial
hnum, hden = sp.together(h).as_numer_denom()
assert hden.free_symbols <= {s1}, hden        # only s1 (>= 1) in the denominator: h is smooth on K
assert sp.Poly(hnum, s1, s2, s3, s4) is not None
print("B: h(s) =", sp.factor(sp.together(h)))
Dd = sp.symbols('D', positive=True)
reg = {s1: Dd, s2: Dd*(Dd-1), s3: Dd*(Dd-1)*(Dd-2), s4: Dd*(Dd-1)*(Dd-2)*(Dd-3)}
hD = sp.factor(sp.simplify(h.subs(reg)))
print("   h at D-regular:", hD, "=", sp.expand(hD))
assert sp.simplify(hD + (Dd - 1) * (Dd + 2) * (Dd**2 - Dd + 1) / (12 * Dd)) == 0  # leading -D^3/12: McKay-Wormald

# ---------- C. sanity (not proof): exact P_d(simple) vs e^{G0}(1+h/n) ----------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r56_dp import count
import mpmath as mp
mp.mp.dps = 40
hf = sp.lambdify((s1, s2, s3, s4), h, 'mpmath')
def Psimple(d):
    N = sum(d)
    return mp.mpf(count(d) * math.prod(math.factorial(t) for t in d)) / mp.mpf(math.prod(range(N - 1, 0, -2)))
def pred(d):
    n = len(d); s = [mp.mpf(sum(ff(t, r) for t in d)) / n for r in (1, 2, 3, 4)]
    G0 = -s[1] / (2 * s[0]) - s[1]**2 / (4 * s[0]**2)
    return mp.e**G0 * (1 + hf(*s) / n)
for D, ns in [(3, (12, 18, 24, 30, 36)), (4, (10, 14, 18, 22))]:
    for n in ns:
        for pert in (0, 1):
            d = [D] * n
            if pert:
                d[0] -= 2; d[1] += 1; d[2] += 1    # a few perturbed degrees
            if sum(d) % 2:
                continue
            P = Psimple(d); e = P - pred(d)
            print("   C: D=%d n=%d pert=%d  P=%s  n^2*(P - e^G0(1+h/n)) = %s" % (
                D, n, pert, mp.nstr(P, 10), mp.nstr(n * n * e, 6)), flush=True)

# ---------- D. cycle assembly (exact) ----------
k = sp.symbols('k', positive=True)
G0s = -s2 / (2 * s1) - s2**2 / (4 * s1**2)
g1 = sp.simplify(sp.diff(G0s, s1).subs(reg)); g2 = sp.simplify(sp.diff(G0s, s2).subs(reg))
assert sp.simplify(g1 - (Dd - 1) / 2) == 0 and sp.simplify(g2 + sp.Rational(1, 2)) == 0
nDG = sp.expand(g1 * (-2 * k) + g2 * k * ((Dd - 2) * (Dd - 3) - Dd * (Dd - 1)))
assert sp.simplify(nDG - k * (Dd - 2)) == 0
Rcoef = nDG - k * (Dd - 2)**2 / Dd
pre = -k * (k - 1) / 2 + k**2 / Dd
f1 = sp.simplify(pre + Rcoef)
assert sp.simplify(f1 - k * (Dd * (5 - k) + 2 * k - 8) / (2 * Dd)) == 0
# prefactor coefficient exactly, k = 3..9
u = sp.symbols('u')
for kk in range(3, 10):
    expr = sp.prod([(1 - i * u) / (1 - (2 * i + 1) * u / Dd) for i in range(kk)])
    assert sp.simplify(sp.diff(expr, u).subs(u, 0) - pre.subs(k, kk)) == 0   # expr(0) = 1
print("D: grad G0 = ((D-1)/2, -1/2), n*dG0 = k(D-2), f1 = k(D(5-k)+2k-8)/(2D): exact")

print("all exact checks pass (Ursell part: v2/scripts/r237c_ursell.py)")

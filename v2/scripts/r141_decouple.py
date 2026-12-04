"""r141: test the decoupling form omega(S)=H(|S|)*prod_C w(C) (one-variable mixture index = edge count k).
Run: python -I v2/scripts/r141_decouple.py  (~1 min). Exact Fractions, reuses r134 definitions.
Test: for vertex-disjoint pairs S=S1+S2, R=omega(S)/(omega(S1)omega(S2)) must depend only on (|S1|,|S2|)
(more precisely R=H(k1+k2)/(H(k1)H(k2))). Spread of R within a (k1,k2) class measures the failure."""
import itertools, math, sys, importlib.util, os
from fractions import Fraction as Fr
from collections import defaultdict
# r134 runs its report at import; copy the needed defs instead.
src = open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'r134_gpsi.py')).read().split('for n, L in [(6, 2)')[0]
exec(src)
res = {}
for n, L in [(6, 2), (8, 2), (6, 3)]:
    om = omegas(n, L); assert om[frozenset()] == 1
    verts = lambda S: {x for e in S for x in e}
    cls = defaultdict(list)
    conn = [S for S in om if S and len(comps(S)) == 1]
    for S in om:
        cs = comps(S)
        if len(cs) == 2:
            a, b = sorted(cs, key=lambda c: (len(c), sorted(c)))
            cls[(len(a), len(b))].append(om[S] / (om[a] * om[b]))
    print('n=%d L=%d  R=omega(S)/(omega(S1)omega(S2)) per (k1,k2): min..max, spread max/min' % (n, L))
    worst = 1
    for key in sorted(cls):
        lo, hi = min(cls[key]), max(cls[key]); worst = max(worst, float(hi / lo))
        print('  %s  %.4f .. %.4f  spread %.3f  (#%d)' % (key, float(lo), float(hi), float(hi / lo), len(cls[key])))
    # mean-field part: R vs matching ratio H(k1+k2)/H(k1)H(k2) with H(k)=omega(M_k)
    M = lambda k: frozenset((2 * i, 2 * i + 1) for i in range(k))
    print('  matching R(1,1)=%.4f' % float(om[M(2)] / om[M(1)] ** 2))
    res[(n, L)] = worst
# Honest conclusion encoded as asserts: exact decoupling by edge count alone fails (spread >> 1) for L>=2.
assert res[(6, 2)] == 1 and res[(8, 2)] > 1.2 and res[(6, 3)] > 1.15, res  # n=6,L=2 is degenerate (<=6 vertices)
print('worst spreads', {k: round(v, 3) for k, v in res.items()})
print('PASS: omega is NOT H(k)*prod_C w(C); edge-count mixture does not decouple exactly.')

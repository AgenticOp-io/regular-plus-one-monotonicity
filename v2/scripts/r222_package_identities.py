"""r222: per-package second differences in Q(a,lam) (G2) and the 50-class edge-limit table (G11).
Run: python -I v2/scripts/r222_package_identities.py   (~1 min, asserts only; writes v2/notes/r222_classes.txt)
Reuses r195 (everything above its `sd =` line) so there is one implementation of the contraction."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'r195_midfail_symbolic.py')).read().split('\nsd = {')[0]
src = src.replace("os.path.abspath(__file__)", repr(os.path.join(here, 'r195_midfail_symbolic.py')))
g = {'__name__': 'r195'}; exec(compile(src, 'r195', 'exec'), g)
sp, a, lam, d, PK, R = g['sp'], g['a'], g['lam'], g['d'], g['PK'], g['R']
half = sp.Rational(1, 2)
sd = {k: sp.cancel(d[3][k] + d[1][k] - 2 * d[2][k]) for k in PK}
# exact per-package formulas in (a,lam) (numerators over 8*a*lam^2*(lam-a) etc. as printed by r195)
D = a * lam**2 * (a - lam)
F = {'p6': -(12*a**2*lam**2 - 9*a**2*lam - 2*a**2 - 12*a*lam**3 + 9*a*lam**2 + 2*a*lam + lam**3 - lam**2) / (2*D),
     'p35': (90*a**2*lam**2 - 61*a**2*lam - 20*a**2 - 90*a*lam**3 + 61*a*lam**2 + 20*a*lam + 11*lam**3 - 11*lam**2) / (6*D),
     'p44': (61*a**2*lam**2 - 50*a**2*lam - 7*a**2 - 61*a*lam**3 + 50*a*lam**2 + 7*a*lam + 8*lam**3 - 8*lam**2) / (8*D),
     'p334': -(327*a**2*lam**2 - 230*a**2*lam - 67*a**2 - 327*a*lam**3 + 230*a*lam**2 + 67*a*lam + 52*lam**3 - 52*lam**2) / (12*D),
     'p3333': (85*a**2*lam**2 - 58*a**2*lam - 19*a**2 - 85*a*lam**3 + 58*a*lam**2 + 19*a*lam + 16*lam**3 - 16*lam**2) / (8*D)}
for k in PK: assert sp.cancel(sd[k] - F[k]) == 0, k
# the three lemmas at lam = 1/2, all a
assert sp.cancel(sd['p35'].subs(lam, half) - (224*a**2 - 112*a + 11) / (6*a*(1 - 2*a))) == 0
assert sp.cancel(sd['p334'].subs(lam, half) - (-802*a**2 + 401*a - 52) / (12*a*(1 - 2*a))) == 0
assert sp.cancel(sd['p3333'].subs(lam, half) - (214*a**2 - 107*a + 16) / (8*a*(1 - 2*a))) == 0
# residues for all lam: a*sd -> c*(1-lam)/lam
for k, c in {'p35': sp.Rational(11, 6), 'p334': -sp.Rational(13, 3), 'p3333': 2}.items():
    assert sp.cancel(sp.limit(a * sd[k], a, 0) - c * (1 - lam) / lam) == 0, k
# d_1 vanishes at lam = 1/2 for the three lemmas' packages
for k in ('p35', 'p334', 'p3333'): assert sp.cancel(d[1][k].subs(lam, half)) == 0, k
# 50-class table: for each weight -1 / -2 multiset, every Wick class M, its pairing count and edge limit w_M
rows = []
for ells in [(4,), (3, 3)] + list(PK.values()):
    for M, npair in R.wick_classes(tuple(sorted(ells, reverse=True))).items():
        rows.append((ells, M, npair, R.edge_weight_limit(tuple(sorted(ells, reverse=True)), M) if ells in PK.values() else R.edge_const_limit(tuple(sorted(ells, reverse=True)), M)))
assert len(rows) == 50, len(rows)
with open(os.path.join(here, '..', 'notes', 'r222_classes.txt'), 'w') as f:
    f.write('multiset | M (pair counts between groups, order (x<=y)) | #pairings | limit w_M\n')
    for r in rows: f.write(' | '.join(map(str, r)) + '\n')
print('all asserts passed; 50 classes')

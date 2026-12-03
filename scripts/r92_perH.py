"""r92: per-F1 zero radius of g_H(x)=E_{F2~nu_L} x^{|H cap F2|} vs averaged f. Run: python -I scripts/r92_perH.py"""
import sys, numpy as np
sys.path.insert(0, 'scripts')
import importlib.util
spec = importlib.util.spec_from_file_location('r90', 'scripts/r90_gap4.py')
src = open('scripts/r90_gap4.py').read().split('\nimport itertools, random')[0]   # defs only, skip the run section? keep funcs
ns = {}
# exec only the function defs (A-section runs would be slow): cut at first top-level script call
import re
defs = []
for blk in re.split(r'\n(?=def |K = )', src):
    if blk.startswith('def ') or blk.startswith('K ='): defs.append(blk)
exec('import math\nfrom fractions import Fraction as Fr\nimport numpy as np\nimport mpmath as mp\n' + '\n'.join(defs), ns)
pc = lambda x: bin(x).count('1')
def rho(coefs):  # nearest zero of sum c_t (1+u)^t -> in x
    r = np.roots(coefs[::-1]); return min(abs(r - 1))
for n, L in [(8, 2), (10, 2), (8, 1), (10, 1)]:
    cnt, idx = ns['nu'](n, L); keys = list(cnt); w = np.array([cnt[k] for k in keys], float); w /= w.sum()
    tm = n*L//2
    # sample H over distinct graphs (cap) and compute exact law of |H cap F|
    import random; random.seed(1); Hs = random.sample(keys, min(60, len(keys)))
    rs = []; fav = np.zeros(tm+1)
    for H in Hs:
        law = np.zeros(tm+1)
        for k, wk in zip(keys, w): law[pc(H & k)] += wk
        rs.append(rho(law)); 
    print(n, L, 'per-H rho: min %.3f med %.3f max %.3f' % (min(rs), np.median(rs), max(rs)), ' n/L=%g' % (n/L))

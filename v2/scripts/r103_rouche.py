# r103: does Rouche (f vs f_CM) work on |u| <= c n/L?  Exact f vs configuration-model main part f_CM, small (n,L).
import ast, os, itertools, numpy as np
from fractions import Fraction as Fr
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts', 'r98_stability.py')).read(); tree = ast.parse(src)
keep = [x for x in tree.body if isinstance(x, (ast.Import, ast.ImportFrom, ast.FunctionDef))]
g = {}; exec(compile(ast.Module(keep, []), 'r98', 'exec'), g)
fcm, exact = g['fcm'], g['exact_f_u']
th = np.linspace(0, 2*np.pi, 721)
def ev(c, u): return sum(float(a)*u**k for k, a in enumerate(c))
for n, L in [(6,2),(8,2),(6,3),(8,3)]:
    f, h = exact(n, L), fcm(n, L)
    # mean-field normalisation: f(1+u)=1+kappa1 u+... ; compare to e^{kappa1 u}-free check: min over circle of |f-h|/|h|
    out = []
    for c in (0.1, 0.2, 0.3, 0.4):
        u = c*n/L*np.exp(1j*th)
        out.append((c, max(abs(ev(f,x)-ev(h,x))/abs(ev(h,x)) for x in u)))
    print((n, L), ' '.join(f'c={c}: max|f-fCM|/|fCM|={r:.2f}' for c, r in out))
    print('   rouche holds (ratio<1) at c =', [c for c, r in out if r < 1])
    # Rouche only transfers zero-freeness if f_CM itself is zero-free on the disc: report min |zero| / (n/L)
    zf = np.roots([float(a) for a in f][::-1]); zh = np.roots([float(a) for a in h][::-1])
    print(f'   min|zero f|/(n/L)={min(abs(zf))/(n/L):.3f}  min|zero f_CM|/(n/L)={min(abs(zh))/(n/L):.3f}')

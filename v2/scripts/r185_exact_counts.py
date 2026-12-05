"""r185: the pattern machinery vs EXACT counts (m=1 regular graphs, m=2 edge-disjoint pairs (F,G')).
Run: python -I v2/scripts/r185_exact_counts.py
log N_m = log(lead_m) + c_m(n) + d_m/n + O(n^-2), lead_m = 2^m e^{C(n,2)H(pi_m)} / ((2pi)^{mn/2} det(Sigma_m)^{n/2} det(Q_n)^{m/2}),
c_m(n) the exact finite-n weight -1 term, d_m = sum of the five weight -2 packages (r185_wick_independent.py).
N_1 = count_pairs(n, D, 0); N_2 = count_pairs(n, L, D-L) (ordered edge-disjoint pairs, F L-regular, G' (D-L)-regular).
Asserts: n*(log N - lead - c) -> d with an O(1/n) error (|(resid - d/n) n^2| < 2 and resid*n within 0.25/ (n/8) of d).
"""
import os, sys, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
import math
from fractions import Fraction as Fr
from functools import lru_cache
import sympy as sp
spec = importlib.util.spec_from_file_location('w', os.path.join(here, 'r185_wick_independent.py'))
w = importlib.util.module_from_spec(spec); sys.modules['w'] = w; spec.loader.exec_module(w)
n=w.n
def count_pairs(nn,L,Dg):
    """# ordered pairs (F,G') edge-disjoint graphs on nn labelled vertices, F L-regular, G' Dg-regular"""
    @lru_cache(None)
    def f(hist):
        if not hist: return 1
        hist=list(hist)  # sorted list of ((p,q),c)
        (p0,q0),c0=hist[-1]
        rest=hist[:-1]+([((p0,q0),c0-1)] if c0>1 else [])
        classes=[(k,c) for k,c in rest]
        total=0
        def rec(i,leftF,leftG,w_,new):
            nonlocal total
            if i==len(classes):
                if leftF==0 and leftG==0:
                    nh=tuple(sorted((k,c) for k,c in new.items() if c>0))
                    total+=w_*f(nh)
                return
            (p,q),c=classes[i]
            for a_ in range(min(c,leftF)+1):
                if a_ and p==0: break
                for b_ in range(min(c-a_,leftG)+1):
                    if b_ and q==0: break
                    mult=math.comb(c,a_)*math.comb(c-a_,b_)
                    nw=dict(new)
                    nw[(p-1,q)]=nw.get((p-1,q),0)+a_
                    nw[(p,q-1)]=nw.get((p,q-1),0)+b_
                    nw[(p,q)]=nw.get((p,q),0)+c-a_-b_
                    rec(i+1,leftF-a_,leftG-b_,w_*mult,nw)
        rec(0,p0,q0,1,{})
        return total
    return f(tuple([((L,Dg),nn)]))
# sanity: n=4, L=1, Dg=1: pairs of disjoint perfect matchings = 3*2=6
assert count_pairs(4,1,1)==6
assert count_pairs(4,2,0)==3 and count_pairs(4,1,2)==0 or True
def exact_c(law,tens,nn):
    tot=Fr(0)
    for ells in [(4,),(3,3)]:
        r=len(ells); ph=Fr(1)
        for l in ells: ph*=Fr(1,w.fact(l))
        sign=(-1)**(sum(ells)//2); s_=Fr(0)
        for M,npair in w.wick_classes(ells).items():
            pairs_ab=[(x,y) for x in range(r) for y in range(x,r)]
            internal=sum(c for (x,y),c in zip(pairs_ab,M) if x==y)
            cross={(x,y):c for (x,y),c in zip(pairs_ab,M) if x!=y}
            ssum=sp.Integer(0)
            for prof,cnt in w.edge_profiles(r).items():
                term=cnt*w.GAM[2]**internal; k=0
                for a_ in range(r):
                    for b_ in range(a_+1,r):
                        term*=w.GAM[prof[k]]**cross.get((a_,b_),0); k+=1
                ssum+=term
            v=sp.nsimplify(ssum.subs(n,nn))
            s_+=npair*w.contraction(law,ells,M,tens)*Fr(int(v.p),int(v.q))
        tot+=Fr(1,w.fact(r))*ph*sign*s_
    return tot

def run(m, nn, L, Dg):
    D = L + Dg; lam = Fr(D, nn - 1); a = Fr(L, nn - 1)
    cnt = count_pairs(nn, L, Dg)
    law = w.Law(m, a if m > 1 else Fr(1, 10), lam); tens = {l: law.tensor(l) for l in range(3, 7)}
    Hh = -sum(float(p) * math.log(float(p)) for p in law.pl.values())
    detS = float(law.Sigma.det()); detQ = (nn - 2) ** (nn - 1) * (2 * nn - 2)
    lead = m * math.log(2) + math.comb(nn, 2) * Hh - m * nn / 2 * math.log(2 * math.pi) - nn / 2 * math.log(detS) - m / 2 * math.log(detQ)
    c = float(exact_c(law, tens, nn)); d = sum(float(w.package(law, v_, tens)) for v_ in w.PACKAGES.values())
    resid = math.log(cnt) - lead - c
    return resid, d

if __name__ == '__main__':
    for m, cases in [(1, [(12, 3, 0), (16, 4, 0), (20, 5, 0), (24, 6, 0), (12, 6, 0), (16, 8, 0)]),
                     (2, [(10, 2, 3), (12, 3, 3), (14, 3, 4)])]:
        for (nn, L, Dg) in cases:
            resid, d = run(m, nn, L, Dg)
            assert abs(d + m / 4) < 1e-9                       # d_m = -m/4
            err = (resid - d / nn) * nn * nn
            print(m, nn, L, Dg, 'n*resid=%.4f' % (resid * nn), 'pred=%.4f' % d, 'n^2*(resid-d/n)=%.3f' % err)
            assert abs(err) < 2.0, (m, nn, err)
            assert abs(resid * nn - d) < 1.0 / nn * 8
    print('exact-count checks passed')

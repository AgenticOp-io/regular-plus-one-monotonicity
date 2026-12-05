# r237c: 4th Ursell functions u_T of edge indicators for connected 4-edge T, symbolic in D, exact series in 1/n.
# Host probabilities from the counting identities of r23a (v2/scripts/r23a_counts.py: formulas), with
# E t = (D-1)^3/6 (1 + r_t/n), E q = (D-1)^4/8 (1 + f1/n + r_q/n^2); r_t, r_q bounded symbols.
# Claim: u_C4 = (f1-2)/n + O(n^-2); u_P5, u_paw, u_chair = O(n^-2).   Run: python -I v2/scripts/r237c_ursell.py
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp, networkx as nx
from r23a_counts import formulas, HOSTS, AUT
n, D, rt, rq, f1, t = sp.symbols('n D r_t r_q f1 t', positive=True)
Et = (D - 1)**3 / 6 * (1 + rt / n); Eq = (D - 1)**4 / 8 * (1 + f1 / n + rq / n**2)
Fm = formulas(n, D, Et, Eq)
names = {}
for k, h in HOSTS.items():
    names[(nx.weisfeiler_lehman_graph_hash(nx.Graph(h), iterations=4), len(h))] = k
def P(S):
    k = names[(nx.weisfeiler_lehman_graph_hash(nx.Graph(list(S)), iterations=4), len(S))]
    v = nx.Graph(HOSTS[k]).number_of_nodes()
    return Fm[k] / (sp.prod([n - i for i in range(v)]) / AUT[k])
def u(T):
    return sum((-1)**(4 - r) * sp.log(P(S)) for r in range(1, 5) for S in itertools.combinations(T, r))
for name in ['C4', 'P5', 'paw', 'chair']:
    s = sp.series(u(HOSTS[name]).subs(n, 1 / t), t, 0, 2).removeO()
    c0, c1 = sp.simplify(sp.expand_log(sp.factor_terms(s.coeff(t, 0)).subs(D, D + 1), force=True)), sp.simplify(s.coeff(t, 1))
    want = f1 - 2 if name == 'C4' else 0
    assert c0 == 0 and sp.simplify(c1 - want) == 0, (name, c0, c1)
    print(name, ": u = (%s)/n + O(n^-2)" % want)
print("all Ursell checks pass (symbolic D)")

# r172: (CV) in the long-cycle window - outcome: PARTIAL, no new theorem (2026-12-04)

Honest summary: I did not prove (LV), (QL) or non-bipartite (PI), and I extend the proved range of r167/r167b by nothing.
What follows is what I could establish about why the obvious routes stall, so the next round does not repeat them.

## 1. Deterministic bounds on (S) (from r167b Thm 1 + sup bound; a consequence, not a closure)
Corollary of r167b: sd(N_k) <= sd(R_k)/lam_k + sqrt(E Delta_k^2/(2 lam_k)). On (S), Theorem 1 and the sup bound |At_l(u,v)| <= 2l(kappa sqrt q)^l
give |Delta_k| <= C^k q^{(k-1)/2}, so the Delta part contributes sqrt(nd/(8k)) C^k q^{(k-1)/2} = sqrt(n) q^{k/2} C^k (d/q)^{1/2}:
a factor ~sqrt(n) above the target q^{k/2}, versus n for the plain spectral bound. The R_k part (sd(R_k)/lam_k <= nd sup|R_k|/4k) is
only n/q-lossy with sup|R_k| <= C^k q^{(k-2)/2}. Neither is (CV). (Sketch from r167b's bounds; constants not tracked, no script.)

## 2. Why termwise (trace-method) counting cannot close the window
Two k-cycles sharing an s-edge path form a theta graph with v = 2k-s-1, e = 2k-s, excess 1 (checked by construction, k=4..8,
`scripts/r172_window_scaling.py`). Its expected count in a d-regular host is ~ d^{2k-s}/n, i.e. d^{k-s}/n times q^k. For s=1 this is
q^{k-1}/n >> 1 exactly in the window. Such overlap terms must cancel against E N_k * E N_k-type products (in G(n,p) they do not, and
Var N_k is far above Poisson; regularity is what removes them - the same cancellation Ihara-Bass centring does algebraically in r167b Thm 1).
Consequently (LV) at an edge, E sum_{a~b} At_l(a,b)^2, needs the pair-of-paths-plus-edge count to relative precision 1/m,
m = d q^{l-1}/n (the mean walk count), which is exponentially small in l. Subgraph probabilities P(H in G) with |H| ~ 2l edges are
only known (McKay, Gao) to relative errors polynomial in |H|^2 d/n, so they cannot be used. I see no route to (LV) by direct counting.
A proof of (LV) must therefore go through a recursion that carries the cancellation (reverse switch, r167b section 5), losing C^l per step.

## 3. Status of the window
Proved: k=3 (r167b Thm 3, r167 via Gao). Expected but unwritten: Var N_k <= C_k q^k for d <= n^{2/(k+2)} (q^{k-1} <~ n regime).
Open: all k with q^{k-1} >> n up to 2 log n/loglog n, e.g. n=1e6, d=30: k in [3.7+, ...] computed in the script; no sub-window c>1 obtained.
Recommendation: only the reverse-switch recursion for (LV) is a bounded task; it still needs (PI)/(QL) afterwards, so do not schedule alone.

## Not checked
Section 1 constants; the claim that no counting route works is an assessment, not a theorem.

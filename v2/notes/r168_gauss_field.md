# r168: a new route to (F)/(L_d): Gamma decoupling and an exact Gaussian integral (2026-12-04)

Outcome: **PARTIAL.** Two exact identities are proved and machine-checked. They turn estimate (F) of r161/r163 from a
loop expansion into a finite-dimensional Laplace integral. The Laplace analysis itself, the transfer from the pairing
model to simple graphs, and McKay's lower-order factors are not done. Nothing here touches the upper half (U_k).

Brief: find mathematics not used so far in this repo. Not used here: McKay-type expansions beyond the quoted main
term, cluster/Kotecky-Preiss expansions, switching, cycle-count moments, Stein, stable polynomials, the BIM25 process.
Used: only the main term of r163 sec 2 as the starting object.

## 0. Starting object (from r163 sec 2, not re-derived)
With Z = G \ Y and g_v = deg_Z(v), the main term of 1/N^+(Y) is prod_v g_v! times a factor depending on |Z| only, so
  R(G) = sum_M a_M Z_M(G) (1+o(1)),   Z_M(G) := sum_{Z subset G, |Z|=M} prod_v deg_Z(v)!,
ignoring exp(lambda+lambda^2+mu_Y) (r163's M4). (F) is flatness of R(G) over G ~ mu_d.

## 1. Identity A: Gamma decoupling (exact, any graph G)
Since k! = int_0^inf t^k e^{-t} dt,
  sum_{Z subset G} lam^{|Z|} prod_v deg_Z(v)!  =  E_t prod_{uv in G} (1 + lam t_u t_v),   t_v i.i.d. Exp(1).
Proof: expand the product over edges; the monomial of Z is lam^{|Z|} prod_v t_v^{deg_Z(v)}, and E t^k = k!. QED.
So Z_M(G) = [lam^M] of the partition function of a *vertex* model on G: continuous spins t_v, pair weight 1 + lam t_u t_v.
Given t, the removed set Z is plain independent edge percolation with odds lam t_u t_v. The non-Gaussian g! factors,
which r161 (a) and r163 M1 treat by cumulant expansion, are gone exactly.

## 2. Identity B: the host average is a Gaussian integral (exact, pairing model)
The pair weight is a rank-2 positive kernel: 1 + lam t s = <phi(t), phi(s)>, phi(t) = (1, sqrt(lam) t). By Isserlis/Wick,
for stubs with vectors phi_i,  sum_{pairings} prod_{pairs} <phi_i, phi_j> = E_xi prod_i <xi, phi_i>,  xi ~ N(0, I_2). Hence
  sum_{pairings P of n x d stubs} sum_{Z subset P} lam^{|Z|} prod_v deg_Z(v)!  =  E_xi [ psi(xi)^n ],
  psi(xi) = E_t (xi_0 + sqrt(lam) xi_1 t)^d = sum_k C(d,k) k! xi_0^{d-k} (sqrt(lam) xi_1)^k.
Second moment (two subsets Z, Z' of the same pairing): the kernel (1+lam t s)(1+lam' t' s') has rank 4, so
  sum_P Z(P; lam) Z(P; lam')  =  E_xi [ Psi(xi)^n ],   xi ~ N(0, I_4),
  Psi(xi) = E_{t,t'} (xi_0 + a xi_1 t + a' xi_2 t' + a a' xi_3 t t')^d,   a = sqrt(lam), a' = sqrt(lam').
Fixed |Z| = M is coefficient extraction in lam (both sides are polynomials).
**Checked exactly** (`v2/scripts/r168_gauss_identity.py`, integers, brute force over all pairings and subsets): first moment
at (n,d) = (2,3), (4,2), (4,3); second moment at (2,3), (4,2). All coefficients agree. PASS.

Consequence: under the pairing model, Var(Z_M)/E(Z_M)^2 is a ratio of a 4-dimensional to the square of a 2-dimensional
Gaussian integral of an n-th power, for every n, d, M with no error term. No cycle counts, no growing-length moment
problem (r161 (b), r163 M2), no cluster expansion (r163 M1).

## 3. Why the earlier expansions stalled, in these variables (heuristic, not proved)
Write t_v = T(1+s_v), T ~ eps d, x = lam T^2 = eps/(1-eps). The quadratic form of log prod(1 + lam t_u t_v) in s is
  d eps^2 |s|^2 - eps(1-eps) <s, A s>,   A = adjacency of G.
- Constant mode: eigenvalue d eps (2 eps - 1) < 0. Unstable; it is the |Z| mode and is removed by fixing M.
- Other modes: positive iff lambda_2(A) < eps d/(1-eps). With lambda_2 <= 2 sqrt(d) this is **eps > 2/sqrt(d)**.
- Relative coupling in operator norm: about 2/(eps sqrt d) = 2/(C sqrt(log n)) -> 0. In l1 (row sum) it is 1/eps -> infinity.
So the model is deep in the high-temperature phase in spectral norm and far outside it in the Dobrushin/Kotecky-Preiss
norm. That is why polymer expansions do not converge here and why only the one-loop (Ihara-Bass) term was reachable.
The one-loop term is log det(I - uA)^{-1/2} with u = (1-eps)/(eps d), the same u as r163. The Chernoff scale shows up
as the spectral threshold eps ~ d^{-1/2}; the log n comes only from needing every g_v > 0.

## 4. What is missing, as short tasks
- **(G1) Laplace analysis of sec 2.** Asymptotics of [lam^M lam'^M] E_xi Psi^n against ([lam^M] E_xi psi^n)^2 for d -> infinity,
  M = eps d n/2. Expected value of the ratio: 1 + sum_{k>=1} theta^k/(2k)-type terms with theta ~ 1/(eps^2 d). Finite-dimensional
  saddle point; one worker round. Not started. Until it is done, nothing about (F) is proved.
- **(G2) Pairing model to simple graphs.** P(simple) = exp(-Theta(d^2)), so a pairing-model second moment does not transfer for
  growing d. Needed: the same integral with loops and double edges excluded (the k = 1, 2 terms), or a tilted pairing model.
  I have no formula for this yet. This is the main risk.
- **(G3) McKay's factors** exp(lambda + lambda^2 + mu_Y). lambda is a function of the degrees g and fits Identity A with a modified
  single-site law. mu_Y is a sum over Y-edges, not Z-edges, and needs a second kernel. Not done.
- **(G4) Range.** The McKay main term still restricts to d = o(n^{2/5}(log n)^{-1/5}) (r161). Unchanged.
- **(G5) Level / no-escape (r163 M3).** A second moment gives concentration under mu_d only; that is what (L_d) needs in the form
  E_mu |R/E R - 1| -> 0, so M3 should not be needed in this formulation. Not checked against r163 sec 1.
- **Upper half (U_k).** No analogue: there is no product formula for 1/N_k(G u R). Still no route.

## 5. Ideas tried in this round and dropped
- Stability (Wagner / Heilmann-Lieb) of the edge polynomial: the vertex key polynomial is sum_k d!/(d-k)! x^k, a truncated
  exponential, not real-rooted. Dead, consistent with r119.
- Poincare inequality for the switch chain with a local gradient bound: the crude sup bound on one switch is ~1/(eps d), far above
  the needed 1/sqrt(nd); the refined bound is a 4-point correlation, i.e. (F) again in local form. Also the sharp Poincare constant
  I know of is for bipartite regular graphs (Tikhomirov-Youssef, from memory, not read). Not pursued.
- Degree-conditioned planting for the upper half: the second moment is dominated by pairs overlapping in a (1-eps) fraction, which is
  the exact-degree host second moment (H1) again.

## Not checked
r163's reduction to Z_M (taken as given). All of sec 3 (a formal expansion, no proof). Whether a_M is such that the M-sum
needs anything beyond termwise flatness. No numerics beyond the exact identity check.

# r129a: the input r120's Stein pair is missing, stated exactly -- NOTE ONLY (nothing proved)

Notation as r120: T=|F1 cap F2|, pair (A,B)->(A,B') heat-bath on F2, D=T'-T, f(x)=E x^T, kappa_k = k![u^k] log f(1+u).
Heat-bath step i: H_i = F2 minus M_i (the other L-1 matchings), B' has M_i' uniform in PM(K_n - H_i), t_i=|M_i cap F1|, sum_i t_i = T.
pi_i(e) := P(e in M_i' | H_i) for e in F1 minus H_i (0 on F1 cap H_i).

## 1. Exact regression (algebra, not checked numerically)
E[D | A,B] = (1/L) sum_i [ sum_{e in F1\H_i} pi_i(e) - t_i ].
K_n - H_i is (n-L)-regular, so the vertex-averaged marginal is 1/(n-L); write pi_i(e) = (1+eps_i(e))/(n-L). Using |F1 cap H_i| = T - t_i:
E[D | A,B] = -lam_0 (T - mu_0) + R,  lam_0 = (n-1)/(L(n-L)),  mu_0 = nL^2/(2(n-1)),
R(A,B) := (1/(L(n-L))) sum_i sum_{e in F1\H_i} eps_i(e)   (+ the O(1/n) mean shift if mu_0 is not exactly ET; fix mu_0 := ET).
Everything linear in T is the Poisson-like part (lam_0 ~ 1/L). R is the whole non-Poisson input: eps_i(e) is the edge-marginal deviation of a uniform
PM of the (n-L)-regular graph K_n-H_i, which depends on the local structure of H_i around e (e.g. 4-cycle/path counts through e), order L/n.

## 2. The missing input (one inequality)
With phi_j(T) = C(T,j) (or (T)_j), the exchangeable-pair identity E[D(phi(T)+phi(T'))]=0 gives, to first order in D,
 lam_0 E[(T-ET) phi_j] = E[R phi_j] + (1/2) E[D^2 phi_j'] + (1/4) E[D^3 phi_j''] + ... .
Poisson closure is exact for the linear part; the factorial cumulant kappa_{j+1} sits in the defect. Required, for j=2 (kappa_3) and j=3 (kappa_4):

 (I_j)  | E[ R(A,B) * phi_j(T) ] - (its value forced by kappa_2..kappa_j and the E[D^m phi^(m-1)] terms) | <= C L^{j+1}/n^j,

i.e. absolute size L^3/n^2 (j=2), L^4/n^3 (j=3), valid uniformly for 1 <= L <= sqrt(n)/3, n >= n_0. The same statement for the generating function:
 |E[x^T R]| <= C (L^3/n^2) |f(x)| on |x-1| <= c, and on |x-1| <= cn/L for the full (Z_R)-type claim.
Compare the size of the trivial quantities: E[phi_2(T)] ~ L^4/8 and |R| ~ L/n per summand, so (I_2) needs a gain of 1/(L n^2)*... relative to the crude bound E|R| E phi_2: it is a
correlation estimate, Cov(R, phi_j(T)) to precision (L/n)^{j-1} relative to the crude product. This is what r120 meant by "same information as (Z_R)":
x^T-weighted correlations of the local structure counts that make up R with T itself.

## 3. Can r63 supply it? Partly (heuristic, not checked)
- r63 gives, for ONE host of max degree Lam <= sqrt n, |ln Z - F2| <= K(omega) Lam^3/n^2, K = 125 omega^3 + 50 omega^2 e^{2 omega^2}, n >= 6e4 omega^2, omega Lam <= n/245.
  Cauchy on |u|=omega (fixed constant) turns a log-error E on the circle into a coefficient error E/omega^3, so per factor the u^3 coefficient is O(L^3/n^2);
  summed over the L recursion factors: |kappa_3| <= C L^4/n^2. That is exactly the target for k=3, so r63 IS the right strength for kappa_3 -- IF the recursion identity
  ln f = sum of per-factor ln Z holds with error O(L^4/n^2) uniformly on |u|<=omega. That is the open item r63 itself lists ("r36 consumes this per-factor statement",
  gaps 1,3 of r36: ln E vs E ln over hosts, conditional law of the sequential model). So r63 reduces (I_2) to that open transfer; it does not remove it.
- For kappa_4 the target L^5/n^3 is below r63's per-factor-summed error L^4/n^2 by a factor L/n. It would need r63's expansion carried one order further
  (Phi_3 q3 term and kappa_3 of the tilted Gamma, whose O(n^-5) sharp lemma is already there) with error Lam^4/n^3 per factor. Plausible but new; no evidence yet.
- r63's range omega <= sqrt(n/(6e4)) is far from omega ~ n/L, so r63 cannot give (Z_R) itself, only Taylor data at u=0 (kappa_3, kappa_4).
- A second-order switching identity (r62-type: exchange two edges between matchings, E over two simultaneous heat-bath steps) would give E[x^T D^2] and E[x^T D R]
  exactly, but R itself is a first-order object; a second-order identity only helps if it expresses E[x^T R] through lower-order quantities. Plausible: sum over i of
  the switching identity telescopes the H_i-structure counts into E[x^T * (counts of 2-paths F1,F2)], which are polynomial in T-type statistics. Unverified.

## 4. Proposed exact test for r129b (n <= 10)
Enumerate (F1,F2) for (n,L) in {(6,1),(6,2),(6,3),(8,1),(8,2),(8,3),(10,1),(10,2)} (n=10,L=2 may need the vectorised popcount code of r120). Compute exactly (Fractions):
1. R(A,B) from the definition in section 1 (via pi_i(e) by exact PM counts of K_n-H_i); check E[D|A,B] = -lam_0(T-mu_0)+R pointwise, and E R=0.
2. Q_j := E[R * phi_j(T)] for j=1,2,3, and the defect of (I_j): Q_j minus the value forced by kappa_2..kappa_j (exact, from r120 data) and the D-moment terms.
   Report Q_j / (L^{j+1}/n^j); r120's kappa data suggest this ratio is O(1-30); the test is whether it is bounded and not growing with L at fixed n.
3. Q(x) = E[x^T R] / f(x) at x = 2, 3, -1/2, and the nearest-zero ratio, to see whether the (Z_R)-scale claim |E[x^T R]| <= C(L^3/n^2)|f| fails near the zero.
4. Falsifier: if Q_2 ~ L^4/n (not L^3/n^2) in the available n, or the ratio grows with n at fixed L (n=6,8,10), the stated (I_2) is false and the Stein route is dead.
Caveat: n<=10 cannot show the n-scaling, as r120 already noted; only L-dependence at fixed n and the L=1 case (where T' is independent of B and R should vanish identically: check eps=0 behaviour) are informative.

# r167b: the cycle-variance condition (CV) of r163, switching route (2026-12-04)

Written in parallel with `r167_CV.md` (same task, another session); this note keeps the parts that one does not have. r167 reaches
the same wall by a sketch of the same exchangeable pair, cites Gao (EJC 2024) Thm 9 for k = 3 with the sharp constant, and proves
one-loop (F1) at polynomial slack. New here: the switch formula and the eigen-relation as exact identities (Theorems 1-2, which turn
r167 sec 4's "leading drift" sketch into an equality with an explicit remainder), a self-contained proof at k = 3 (Theorem 3, constant
not sharp), and Monte Carlo of the variance identity and of the edge-local moments r167 names as the missing input.

Verdict: **PARTIAL.** (CV) is not refuted and not proved in the range r163 needs.

- **Proved, k = 3:** Var_mu N_3 <= C (d^3 + d^8/n^2) for 3 <= d <= n/4 - 11, with an absolute constant C. So (CV) holds at k = 3 with
  A = O(1) for every d <= n^{2/5}. The proof is self-contained (switchings only, no citation). Theorem 3.
- **Proved, all k:** an exact formula for the change of every N_k under one switch (Theorem 1), and an exact eigen-relation: the
  linear part of that change, averaged over switches, is -(4k/(nd)) (N_k - q^k + (-1)^k) with no mixing between different k
  (Theorem 2). Both are checked in exact arithmetic. They give the exact identity (4k/(nd)) Var N_k = E Delta_k^2 / 2 + Cov(N_k, R_k).
- **Not proved, k >= 4 with q^{k-1} >> n:** two estimates are missing, named (LV) and (QL) in section 5. The deterministic spectral
  bounds that replace them lose a factor n/q. This is the range r163 needs (k up to 4 log n / log log n, d >> log n).
- Monte Carlo (section 6): Var N_k <= 2k q^k for k = 3..8 again, and the switch identity predicts the measured variance to within
  noise, including the deficit below the Poisson value.

Script: `v2/scripts/r167b_CV_switch.py` (`python -I v2/scripts/r167b_CV_switch.py`; `... quick` for a smoke test). All asserts pass.

Notation as in r163: G is d-regular simple on [n], q = d-1, mu uniform, B the non-backtracking matrix, N_k = tr B^k,
Ntilde_k = N_k - q^k - 1 - (|E|-n)(1+(-1)^k), so Var Ntilde_k = Var N_k. A_l is the matrix of non-backtracking walk counts of
length l (A_0 = I, A_1 = A, A_2 = A^2 - dI, A_{l+1} = A A_l - q A_{l-1}); sum_l u^l A_l = (1-u^2)(I - uA + qu^2)^{-1}.

## 1. What r163 actually needs

Lemma 4.3 of r163 uses (CV) only through sum_{k=3}^{j0} u^k sd(Ntilde_k)/(2k) -> 0 with u sqrt q ~ 1/(C sqrt(log n)). So
sd(Ntilde_k) <= (A q)^{k/2} with any fixed A is enough, and so is any A = o(log n). Constants of the form C^k are free. A factor
polynomial in n is not, at any k below about log n / log log n.

## 2. Theorem 1: exact switch formula (proved; exact check, Part A)

A switch takes edges ab, cd of G with a, b, c, d distinct and ad, cb not in G, and gives G' = G - ab - cd + ad + cb.
Put x = e_a - e_c, y = e_d - e_b, and as formal power series in u
- eta_xy = sum_l u^l x^T A_l y + 2u,  eta_xx = sum_l u^l x^T A_l x - 2,  eta_yy = sum_l u^l y^T A_l y - 2,
- Xi = [ 2u(1+u^2) eta_xy + 2u^2 (eta_xx + eta_yy) - u^2 (eta_xy^2 - eta_xx eta_yy) ] / (1-u^2)^2.

**Theorem 1.** N_k(G') - N_k(G) = k [u^k] ( -log(1 - Xi) ) for every k >= 1. On a valid switch Xi = O(u^3).

Proof. By Ihara-Bass, F(u) := sum_k N_k u^k / k = -(|E|-n) log(1-u^2) - log det Q with Q = (1+qu^2) I - uA. The switch changes A
by E = x y^T + y x^T, so Q' = Q - uE, and by the matrix determinant lemma, with R = Q^{-1} and g_st = s^T R t,
det Q'/det Q = (1 - u g_xy)^2 - u^2 g_xx g_yy. Since (1-u^2) R = sum_l u^l A_l, g_st = h_st/(1-u^2) with h_st = sum_l u^l s^T A_l t.
Substituting h_xy = eta_xy - 2u, h_xx = eta_xx + 2, h_yy = eta_yy + 2:
(1 - u^2 - u h_xy)^2 - u^2 h_xx h_yy = (1-u^2)^2 (1 - Xi). On a valid switch x^T y = 0 and x^T A y = -2, so eta_xy = O(u^2), and
|x|^2 = 2, so eta_xx = O(u). QED.

The -2u, +2 shifts remove the tree-level parts (the edges ab, cd themselves and the empty walk). Since x and y are orthogonal to the
all-ones vector, only the eigenvalues alpha_i, i >= 2, enter eta: the degree-driven "global" part of every walk count cancels
algebraically. This is the cancellation that a term-by-term second-moment count cannot see.

Check: for 24 valid switches on random 3-, 4-, 5-regular graphs, k [u^k](-log(1-Xi)) computed with Fractions equals
tr B'^k - tr B^k computed from the two non-backtracking matrices, k = 1..11.

## 3. Theorem 2: exact eigen-relation (proved; exact check, Part B)

Take the eta's as defined above for an arbitrary ordered pair of directed edges ((a->b), (c->d)), valid or not, and let
Xi_lin = [2u(1+u^2) eta_xy + 2u^2 (eta_xx + eta_yy)]/(1-u^2)^2 be the part of Xi linear in the eta's.

**Theorem 2.** For every d-regular simple G, averaging over all (nd)^2 ordered pairs of directed edges,
  E_pairs[Xi_lin] = -(4/(nd)) sum_{k>=1} N_k u^k + 4u / (n (1+u)(1-qu)),
that is, k [u^k] E_pairs[Xi_lin] = -(4k/(nd)) (N_k - q^k + (-1)^k) for every k >= 1.

Proof. a and d are independent uniform vertices, and (a,b) is a uniform directed edge. With T = tr R and g = (1+u)/(1-qu) (the row
sum of sum_l u^l A_l): E eta_xy = (2/n) g + 2u - (2(1-u^2)/(nd)) tr(AR), E eta_xx = E eta_yy = (2(1-u^2)/n) T - (2/n) g - 2, and
tr(AR) = ((1+qu^2) T - n)/u. The coefficient of T in the numerator of Xi_lin is (4(1-u^2)/(nd)) (-(1+u^2)(1+qu^2) + 2du^2) =
-(4/(nd)) (1-u^2)^2 (1-qu^2). Differentiating log det Q gives (1-qu^2) T = n + sum_k N_k u^k - 2u^2(|E|-n)/(1-u^2). The remaining
terms are free of G and add up to 4u/(n(1+u)(1-qu)). QED.

Check: brute-force average over all ordered pairs on 3-, 4-, 5-regular graphs, k = 1..10, exact equality.

**Corollary (exact variance identity).** Let P be the switch chain: pick an ordered pair of directed edges uniformly, switch if
valid, else stay. P is symmetric, so (G, G') is exchangeable under mu. Put Delta_k = N_k(G') - N_k(G), lam_k = 4k/(nd) and
R_k(G) = E[Delta_k | G] + lam_k (N_k - q^k + (-1)^k). Then
  **lam_k Var N_k = (1/2) E Delta_k^2 + Cov(N_k, R_k),  hence  sd(N_k) <= sd(R_k)/lam_k + sqrt(E Delta_k^2 / (2 lam_k)).**
Proof: E[N_k(G) Delta_k] = -(1/2) E Delta_k^2 by exchangeability, and E E[Delta_k|G] = 0. QED.
By Theorem 2, R_k is the switch-average of the nonlinear part of -log(1-Xi) on valid pairs, minus the linear part on invalid pairs.

Leading order (heuristic, not proved): Delta_k ~ 2k [At(a,d) + At(c,b) - At(a,b) - At(c,d)] with At = A_{k-1} minus its mean
d q^{k-2}/n. If the four terms are uncorrelated with second moment d q^{k-2}/n (Kesten-McKay: (1/n) sum_i a_{k-1}(alpha_i)^2 =
d q^{k-2}), then E Delta_k^2 = 16 k^2 d q^{k-2}/n and Var N_k = 2k q^k (d/q)^2. That is the Poisson / GOE value, A = 1.

## 4. Theorem 3: (CV) at k = 3 (proved)

**Lemma E.** If d <= n/4 - 11 and H is a graph on [n] with at most 10 edges, then P_mu(H in G) <= (2d/n)^{e(H)}.
Proof. Let H' have at most 9 edges and uv not in H'. For G containing H' + uv choose a directed edge (x->y) of G with
x, y not in {u,v}, xy not in H', x not adjacent to u, y not adjacent to v; there are at least nd - 2d^2 - 4d - 18 choices. Replacing
uv, xy by ux, vy gives a d-regular simple graph containing H' and not uv. Each such graph arises from at most d^2 pairs (G, (x->y)).
So P(uv in G | H' in G) <= d^2/(nd - 2d^2 - 4d - 18) <= 2d/n. Chain rule. QED.

**Theorem 3.** There is an absolute constant C with Var_mu N_3 <= C (d^3 + d^8/n^2) for 3 <= d <= n/4 - 11. In particular
Var N_3 <= 2C d^3, i.e. Var(#triangles) <= C d^3/18, for all d <= n^{2/5}.

Proof. Write cn(u,v) = (A^2)_{uv}. For a valid switch, directly (or from Theorem 1 at k = 3):
Delta_3 = 6 f, f = cn(a,d) + cn(c,b) - cn(a,b) - cn(c,d) - 2 A_ac - 2 A_bd.
Summing f over valid pairs (all pairs minus coincidences minus pairs with a~d or c~b; exact check, Part B3):
  sum_valid f = const - 2 (nd - q(q+4)) N_3 - 2 N_5 - 2 N_4 - 6 N_dia,   N_dia = sum_{a~b} cn(a,b)(cn(a,b)-1).
So E[Delta_3 | G] = const - lam' N_3 - beta W with lam' = 12 (nd - q(q+4))/(nd)^2 >= 6/(nd), beta = 12/(nd)^2,
W = N_5 + N_4 + 3 N_dia. As in the Corollary, lam' Var N_3 = (1/2) E Delta_3^2 - beta Cov(N_3, W), so
  sd(N_3) <= (beta/lam') sd(W) + sqrt(E Delta_3^2/(2 lam')) <= (2/(nd)) sd(W) + sqrt(nd E Delta_3^2 / 12).
Moments, by Lemma E. For k <= 5 closed non-backtracking walks are cycles. The union of two cycles of lengths k, l has v vertices and
e >= v edges, e <= k+l, so E[N_k N_l] <= c sum n^v (2d/n)^e <= c' d^{k+l}; likewise E N_k <= c d^k. For two rooted diamonds: disjoint
gives d^10/n^2, equal as graphs gives d^5/n, and overlapping but different gives e - v >= 2. So E N_dia^2 <= c (d^10/n^2 + d^5/n),
E N_dia <= 32 d^5/n, and sd(W) <= c d^5.
For E Delta_3^2 drop the validity condition (all terms below are nonnegative): f^2 <= 6 (sum of squares), and
E[cn(a,d)^2 | G] = tr A^4/n^2 = (N_4 + nd(2d-1))/n^2, E[cn(a,b)^2 | G] = (N_3 + N_dia)/(nd), E[A_ac | G] = d/n.
So E Delta_3^2 <= c (d^4/n^2 + d^2/n). Together: sd(N_3) <= c (d^4/n + d^{3/2} + d^{5/2}/sqrt n). QED.

Remarks.
- lam'/lam_3 = 1 - q(q+4)/(nd): pairs with a~d or c~b are not switched, and that lowers the rate at which N_3 relaxes by about
  1 - d/n. Section 6 sees this factor for every k.
- For n^{2/5} < d the term d^8/n^2 comes from bounding sd(N_5) by d^5. With a spectral bound holding with probability
  1 - O(d^{-5}) one has sd(Ntilde_5) <= c n q^{5/2}, and the same proof gives Var N_3 <= C d^3 up to d <= sqrt n. Not written out.
- Literature (search results only, not read): Gao, "Triangles and subgraph probabilities in random regular graphs" (EJC 2024,
  arXiv:2012.01492) is reported to prove asymptotic normality of the triangle count for d = O(sqrt n). If so the k = 3 statement is
  known, and Theorem 3 is a second, short proof.

## 5. Why k >= 4 in the dense-walk range is not closed

The proof of Theorem 3 uses uncentred counts: E[cn^2] is of the order of E[cn] because d^2 <= n. For general k the same argument
needs q^{k-1} <~ n (walk counts between two vertices are mostly 0 or 1) and q^{k/2+1} <~ n (for the N_{k+2} term in R_k). I expect it
to give Var N_k <= C_k q^k for d <= n^{2/(k+2)}; that is not written out and not claimed. It cannot reach the r163 range: there
d >> log n and k runs to 4 log n/log log n, so q^{k-1} >> n for all but the first few k, and the spectral bound only takes over
at k > 2 log n/log log n.

When q^{k-1} >> n every entry of A_{k-1} is large and only the centred entries At_l = A_l - d q^{l-1}/n are small. Theorem 1 is
already written in centred quantities. On the spectral event (S) (max_{i>=2} |alpha_i| <= K sqrt q) there are two deterministic bounds:
- sup: every entry satisfies |At_l(u,v)| <= 2 l (kappa sqrt q)^l (operator norm; kappa as in r163 Lemma 4.2);
- uniform pairs: n^{-2} sum_{u,v} At_l(u,v)^2 <= 4 l^2 (kappa^2 q)^l / n (Hilbert-Schmidt norm). This has the right order.

In a switch, (a,d) and (c,b) are exactly uniform pairs. But Delta_k also contains the entries at the removed edges, At_{k-1}(a,b) and
At_{k-1}(c,d), and through eta_xx, eta_yy the diagonal entries At_l(a,a). For these there is no spectral bound better than
- edges: (nd)^{-1} sum_{a~b} At_l(a,b)^2 <= 4 l^2 (kappa^2 q)^l / d, a factor n/d too large;
- diagonal: At_l(a,a)^2 <= 4 l^2 (kappa^2 q)^l, a factor n too large.

**Missing estimate (LV), local variance.** For 2 <= l <= j0: E_mu (nd)^{-1} sum_{a~b} At_l(a,b)^2 <= C^l q^l/n and
E_mu n^{-1} sum_a (At_l(a,a) - mean)^2 <= C^l q^l/n. In words: the number of cycles through a given edge, or through a given
vertex, fluctuates no more than a constant times the number of paths between two typical vertices. Monte Carlo, section 6: the
ratio to the uniform-pair value is 0.8-1.4 at edges, and about 1 on the diagonal when d^2 <= n.
A route (outline only, not proved): by the reverse switch, an edge ab of G is a uniform pair of G', and the rank-two update of
Theorem 1 writes At^G(a,b) as At^{G'}(a,b) plus u times edge and diagonal entries of G' of lower order plus products; the diagonal
entry is a sum of d edge entries. With Cauchy-Schwarz this gives a recursion that loses a constant factor per step, which
section 1 allows.

(LV) bounds E Delta_k^2 by C^k q^{k-1}/n. That is still not a variance bound: one of the following is needed too.
- **(PI)** A Poincare inequality Var f <= C_P nd E(f(G')-f(G))^2 for the switch chain on d-regular graphs. Then
  Var N_k <= C_P k^2 C^k q^k at once. Reported proved for *bipartite* d-regular graphs with d <= n^c, c a small constant
  (Tikhomirov-Youssef, PTRF 2023, arXiv:2007.02729; abstract only, not read); the authors leave the non-bipartite case open.
- **(QL)** Control of Cov(N_k, R_k). This paragraph is my accounting of the leading terms of R_k, not a derivation for general k.
  The part of R_k from uniform pairs is a spectral statistic divided by n^2, bounded on (S) by C^k q^{(k-2)/2}/n, which is
  acceptable. The part from invalid pairs involves N_{k+1}, N_{k+2} with coefficient (nd)^{-2} (exact at k = 3, Theorem 3; assumed
  similar for k >= 4), also acceptable on (S). The part from edge and diagonal entries is a switch-average of products such as
  (nd)^{-1} sum_{a~b} At_i(a,b) At_j(a,b), i + j = k-2. Its fluctuation over G has to be at most about k C^k q^{k/2}/(nd).
  With (LV) and the sup bound I get C^k q^{(k-2)/2}/sqrt(nd) for the edge terms, too large by sqrt(n/d), and worse (sqrt n) for
  the diagonal terms. What is missing is a high-probability (not just expected) bound on the quenched local second moments,
  i.e. a fourth-moment version of (LV).

So (CV) for k >= 4 in the r163 range follows from (S) + (LV) + (PI), or from (S) + (LV) + (QL). None of (LV), (QL), non-bipartite
(PI) is proved here. Nothing found suggests (CV) is false.

Other literature (search results only, not read): Johnson, "Exchangeable pairs, switchings, and random regular graphs" (EJC 2015,
arXiv:1112.0704) uses the same exchangeable pair for Poisson approximation of cycle counts in the uniform model, in a range where
(d-1)^{O(k)} = o(n), which does not reach d >= n^{1/5} even for k = 3. I did not find Theorems 1-2 stated in the search results;
that is not a literature review.

## 6. Monte Carlo (Part C)

200 hosts per row (networkx + 2|E| double-edge swaps, as r163), 20000 random ordered pairs of directed edges per host, Delta_k from
Theorem 1 in floating point. Vmc = Var N_k/(2k q^k) over hosts (relative SE 0.10). slope = regression slope of the per-host mean of
Delta_k on N_k, in units of -4k/(nd). Vsw = E Delta_k^2 / (2 lam_k) / (2k q^k). pred = Vsw/slope is the variance the identity
predicts if the rest of R_k is uncorrelated with N_k. edge, diag = second moments of At_{k-1} at edges, and on the diagonal divided
by 2, relative to uniform pairs.

```
 n=200 d=8   d^5/n=164     valid .921      n=200 d=16  d^5/n=5.2e3   valid .846      n=200 d=32  d^5/n=1.7e5   valid .705
 k  Vmc   slope Vsw   pred  edge diag      k  Vmc   slope Vsw   pred  edge diag      k  Vmc   slope Vsw   pred  edge diag
 3  .828  .954  .894  .937  .81  (.15)     3  .686  .912  .752  .824  .91  (.69)     3  .581  .825  .520  .630  .94  (3.34)
 4  .788  .947  .860  .908  .88  .91       4  .882  .899  .698  .776  1.14 .95       4  .526  .823  .446  .541  1.44 .89
 5  .958  .945  .840  .888  1.14 .98       5  .718  .866  .675  .780  1.06 1.36      5  .711  .743  .477  .642  .99  2.34
 6  .943  .949  .822  .866  1.19 .98       6  .795  .859  .656  .764  1.19 .97       6  .564  .700  .473  .676  1.16 .96
 7  .832  .936  .814  .870  1.17 1.03      7  .719  .847  .658  .777  1.06 1.20      7  .713  .686  .500  .729  1.02 1.27
 8  .905  .932  .812  .870  1.20 1.00      8  .839  .850  .655  .771  1.13 .98       8  .717  .709  .507  .715  1.04 .98

 n=400 d=16  d^5/n=2.6e3   valid .921      n=400 d=40  d^5/n=2.6e5   valid .809
 k  Vmc   slope Vsw   pred  edge diag      k  Vmc   slope Vsw   pred  edge diag
 3  1.099 .963  .870  .903  .89  (.32)     3  .714  .887  .672  .758  .96  (2.36)
 4  .927  .943  .843  .893  1.01 .96       4  .652  .871  .608  .698  1.31 .97
 5  .802  .942  .819  .869  1.08 1.17      5  .806  .876  .600  .684  1.01 2.49
 6  .777  .916  .802  .875  1.16 .99       6  .688  .864  .584  .676  1.21 .97
 7  .776  .922  .796  .864  1.11 1.14      7  .811  .780  .599  .768  .95  1.71
 8  .775  .930  .790  .849  1.10 1.00      8  .767  .767  .604  .788  1.03 .98
```
- **The identity predicts the variance.** pred/Vmc lies in 0.82-1.20 over all 30 cells, mean 1.03, against a 10% sampling error on
  Vmc. So Cov(N_k, R_k) beyond the slope correction is not visible. pred has much smaller noise than Vmc and is the better
  estimate of Var N_k/(2k q^k): 0.54-0.94, always below 1.
- **(CV) with A <= 1** again for k = 3..8, including d^5/n up to 2.6e5.
- **The sub-Poisson deficit of r163 is explained.** Vsw falls with the fraction of valid switches (pairs with a~d or c~b do not
  move), and the relaxation rate falls with it too (slope ~ 1 - d/n at k = 3, as Theorem 3 computes); the net effect is
  pred ~ 0.9 at d/n = .04 down to ~ 0.65 at d/n = .16.
- **(LV) at edges:** the edge second moment is 0.81-1.44 times the uniform-pair value in every cell.
- **(LV) on the diagonal:** about 1 (0.89-1.20) for odd l = k-1. For even l it reaches 1.4-2.5 in the rows with d^2/n > 1
  (d = 16, 32 at n = 200; d = 40 at n = 400). That is expected (4-cycles through a vertex are driven by common-neighbour counts,
  which are no longer 0/1), it is a factor of order 1 + d^2/n, and those rows are outside d <= n^{2/5}. The k = 3 entries in
  brackets are not fluctuations: A_2 has zero diagonal, so the entry is the constant (dq/n)^2.

## 7. What is proved, what is not

Proved: Theorem 1 (switch formula), Theorem 2 and its Corollary (eigen-relation, variance identity), Lemma E, Theorem 3 ((CV) at
k = 3, d <= n^{2/5}, constant A). The two deterministic bounds of section 5 on (S).
Not proved: (CV) for any k >= 4; (LV); (QL); (PI) for non-bipartite graphs; the extension of Theorem 3 to d <= sqrt n; the
expected range d <= n^{2/(k+2)} for fixed k.
Consequence for r163: (M2) is closed at k = 3 only. One-loop (F1) still needs (CV) for 4 <= k <= 4 log n/log log n. (M1), (M3), (M4)
are untouched.
Worth another round? (LV) by the reverse-switch recursion is a definite, bounded task. Without non-bipartite (PI) or (QL) it does
not finish (CV), and (M3) remains the real obstacle to (L_d). I would not schedule (LV) alone.

## Not checked
The constant C in Theorem 3 is not computed. Tikhomirov-Youssef, Johnson, Gao: abstracts and search summaries only. (S) is still
cited from memory (r163 M5). Monte Carlo sampling is the r163 sampler, not certified uniform.

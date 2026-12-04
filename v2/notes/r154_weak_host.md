# r154: the weakest host-closeness hypothesis that reaches Q, with no sandwich rate (2026-12-04)

Outcome: PARTIAL (a reduction plus a literature check, nothing proved). Inputs: r143, r145, r146, r150, r151 and main.tex
(conj:Q, conj:config-split). New sources read from the PDF text (pdftotext; theorem statements, plus the proofs where noted):
GIM = Gao-Isaev-McKay, "Kim-Vu's sandwich conjecture is true for d >> log^4 n", arXiv:2011.09449v5 (Thm 1.2, 1.6-1.8, 2.2, 2.6, 2.14,
Lemma 2.1, the proof of Thm 2.6, Sec 2.5); GIP = Gao-Isaev-Perez-Gimenez arXiv:2510.21472v1 (statements of Thm 1.5-1.12 only).
Not read: Kim-Vu 2004 itself, DFRS (arXiv:1508.06677; GIM's description of it is used), GIM 1906.02886, KRRS.

## Verdict
1. **Config-split is not the hypothesis to aim at.** Its only output that matters for Q is "F ~ mu_D inside the binomial host". With the
   host moved to Chernoff density, that is the upper half of Q at degree D. But the one-stage statement (U_D) below gives the same thing
   and is weaker in what it asks (one uniform factor, no peel, no G-marginal, no m-factor stage). Config-split gives nothing for the lower half.
2. **The weakest natural hypothesis** is a pair of host-averaged TV statements at Chernoff density, (U_k) and (L_d), stated in section 1.
   They are strictly weaker than the "planted" (host-concentration) forms that every repo reduction (H1, N1, Lemma S/T) has bounded.
   Those planted forms are false here, by a degree-variance mechanism (section 2).
3. **What the literature gives** (section 3). The lower half holds at rate (log n/d)^{1/3}, not at the Chernoff rate, for all log n << d = o(n)
   (GIM Thm 2.2). The upper half holds with an unquantified (1+o(1)) for d >> log^4 n (GIM Thm 2.6), and at fixed eps for d >= C log n
   (BIM25 Thm 1.1). **No published result gives (U_k) or (L_d), or Q's rate, for any growing range of d.** The sequential-process
   architecture used by Kim-Vu, DFRS, GIM and BIM25 tops out at exponent 1/3 even with perfect edge-probability estimates (section 3c).
4. **Open range:** for d <= n^sigma, everything at the Chernoff rate is open. The lower half (L_d) has a plausible route for
   log n << d = o(n^{2/5}(log n)^{-1/5}): McKay's enumeration (as used in GIM Lemma 2.1 and Gao21 Thm 14) plus a cycle-expansion
   flatness step. That step is unproved. The upper half has no enumeration tool at Chernoff scale for any d = o(n), because the residual
   degree sequence there has range comparable to its mean, and GIM Thm 1.8 needs range o(mean/log n).
5. **Worth pursuing?** Config-split: no. Stop counting it toward Q, as r145 already recommended. The lower half (L_d) for d << n^{2/5}: worth
   one bounded round. It would be a new result, a lower sandwich at the Chernoff rate where the best published rate is 1/3. It is half of Q,
   not Q. The upper half: no route. Do not plan rounds on it without a new counting idea; GIM themselves say the ratio restriction in their
   Thm 1.8 is the fundamental obstacle.

## 1. The reduction

Notation: eps = C sqrt(log n/k) (the Chernoff scale of conj:Q), p+ = (1+eps)k/n, p- = (1-eps)d/n, Omega_k(X) = k-factors of X, N_k = |Omega_k|.

**Upper hypothesis (U_k).** Let X ~ G(n,p+) and, on {N_k(X) >= 1}, draw G uniformly from Omega_k(X). Call the law of G nu_k^+. Then
  P(N_k(X) >= 1) -> 1  and  dTV(nu_k^+, mu_k) -> 0.
Equivalently, h(G) := E_R[1/N_k(G u R)] (R binomial on the pairs outside G) is L1(mu_k)-flat: E_mu |h/E_mu h - 1| -> 0.

**Lower hypothesis (L_d).** Let Y ~ G(n,p-) and draw G uniformly from the d-regular graphs containing Y (N^+(Y) of them). Call the law of G
nu_d^-. Then P(N^+(Y) >= 1) -> 1 and dTV(nu_d^-, mu_d) -> 0.

**Claim.** (U_d) and (L_d) give conj:Q at degree d (rate eps, failure o(1)).
Proof. (U_d): sample (X,G); couple G with G' ~ mu_d maximally; given G' draw (G,X) from the joint conditional. Then X ~ G(n,p+) exactly,
G' ~ mu_d, and P(G' not in X) <= dTV + P(N=0). (L_d) works the same way. Glue the two couplings conditionally independently given G' ~ mu_d.
That is the stitching step of GIM Sec 2.5. QED. (Trivial; recorded so the hypotheses are exact.)

**Where config-split sits.** The canonical peel draws G uniformly from Omega_d^+(X), so its G-marginal is nu_d^+ restricted to the event
{N_m(X\G) >= 1}. With the host at Chernoff density that event has probability 1-o(1) if C is large compared with the constant in m,
so TV(lambda, mu_d) -> 0 (r145's untracked input) *is* (U_d). And F = G u H is inside X, so host-averaged config-split *at a Chernoff
host* is the upper half of Q at degree D (relative surplus eps - m/d, which is still Chernoff for C > c). r145's "type mismatch" applies at
degree d only. At degree D the obstruction is the host rate alone, and that disappears once the host is put at Chernoff density.
But config-split at that density is no easier than (U_D): it is (U_D) plus TV(L, nu_D) -> 0 (thm:selection-reduces (iv)), at a surplus
s ~ eps D that is now comparable to the degree spread sqrt(D). That is the hardest case for r146 2(c). So config-split is never the weakest route.
"No sandwich rate assumed" costs nothing here: the hypotheses use the binomial host directly and never need G*_0 or v1's 1/3 rate.

**Is (U_k) the weakest?** The weakest statement of all is the upper half of Q itself (some kernel X -> G works). (U_k) is the uniform-kernel
instance: the maximum-entropy choice, and the only one with a computable density (h above). I know no weaker hypothesis that is still
a closeness statement and not Q in disguise.

## 2. Why the planted forms are the wrong target (heuristic, not proved)

Planted form of (U_k): X^pl = G u R with G ~ mu_k, R binomial off G. It has law Bin(X) N_k(X)/E N_k. Its posterior given X is uniform on Omega_k(X),
the same kernel as in (U_k). Hence (exact)
  dTV(nu_k^+, mu_k) <= dTV(X^pl, X) = (1/2) E|N_k/E N_k - 1|.
So the planted form implies (U_k), and the planted form is host concentration (r140's H1/N1 family, Gao13-type).
It fails at Chernoff density even in G(n,M), where the edge count is fixed. With surplus s_v = deg_X(v) - k ~ eps k +- sqrt(k), log N_k contains
roughly sum_v (s_v - s_bar)^2/(2 eps k) (the curvature of log binom(deg,k) at slack eps k). Its sd is about sqrt(2n) k/(eps k) = sqrt(2n)/eps,
which tends to infinity. In (U_k) this term cancels: the degree sequence of G u R is k + deg R, and its law depends on G only through the
forbidden pairs. What is left is G's cycle structure. By the transfer-matrix count of r146 2(a), with per-edge correlation about
1/(eps k) at slack eps k, the cycle tilt has chi^2 about sum_{j>=3} (eps^2 k)^{-j}/(2j) = O((C^2 log n)^{-3}). That tends to 0, but only
polylogarithmically, which matches r146's prediction. The same cancellation holds for (L_d): Y given Y in G is a percolation of G, and the
degree-variance tilt 1/N^+(Y) is the same for every d-regular G up to cycle terms.
So: (U_k) and (L_d) are plausibly TRUE. Their planted strengthenings are FALSE. Any proof must use the sampled (averaged) form, as r146 item 5 said.

## 3. What known results give, with hypotheses

(a) **Lower half, published.**
- Kim-Vu 2004 (Adv. Math.), as described in GIM p.2: lower half for log n << d << n^{1/3}/log^2 n (their Thm 2, with the upper half
  replaced by a bound on Delta(G \ G^*)). Rate not checked at source.
- DFRS (JCTB 2017; GIM p.2): the same scheme, extended to d = o(n).
- **GIM Thm 2.2:** d near-regular, d = o(n), xi = o(1), rng(d) <= xi d, and **xi n >= d >> xi^{-3} log n**. Then G(n,p_*) is inside G(n,d) with
  p_* = (1+O(xi))d/n and failure e^{-omega(log n)}. So the lower rate is **any xi >> max{(log n/d)^{1/3}, d/n}**. The d/n term binds for
  d >~ n^{3/4}(log n)^{1/4}. Not the Chernoff rate; the gap is a factor (d/log n)^{1/6}.
(b) **Upper half, published.**
- **GIM Thm 2.6:** same hypotheses plus xi << 1/log n. Then G(n,d) is inside G(n,p^*) with p^* = (1+o(1))d/n. The rate is NOT quantified.
  From the proof (p.12-14), p^* = (1+O(xi))d/n + p_hat_zeta with p_hat_zeta ~ xi_hat = (xi log n)^{1/3} d/n, so the relative gap is at least
  (xi log n)^{1/3} >> (log n)^{4/9} d^{-1/9}. On top of that comes the unquantified o(1) of GIM Thm 1.8 (via Claim 2.8). This needs d >> log^4 n.
- GIM Sec 2.5 / Thm 2.14 (= their [8, Thm 8]): the top side for d = Omega(n log log n/log n) by complementation, rate O(xi') with xi' n << d.
- BIM25 Thm 1.1: fixed eps, d >= C(eps) log n (r147). GIP Thm 1.5(b): d = O(log^4 n), constant-factor upper (8+o(1))d/n.
- So at d <= n^sigma, the best quantified upper rate in print is roughly d^{-1/9} polylog from GIM's proof (my extraction, not their statement).
  Nothing is near sqrt(log n/d).
(c) **Why none of these reach the Chernoff rate: the architecture caps at 1/3.** All four papers thin a sequential process against the maximum
  conditional edge probability. Near the end of the process the residual factor has mean degree xi d and degree range about sqrt(xi d log n),
  and the true conditional edge probability is proportional to t_j t_k (GIM Lemma 2.1). So the min/max ratio is 1 - Theta(sqrt(log n/(xi d))),
  even with *exact* probabilities. The thinning loss zeta must exceed that, and zeta <= xi gives xi^3 d >= log n: the 1/3. This is r150 S1's
  exponent calculus with a = 1/2, and it explains GIM's xi^{-3} hypothesis. It is a limit of the method, not of the truth (prop:chernoff floor
  is sqrt(log n/d)). **Hence Q needs a global statement like (U)/(L), not better edge-probability estimates.**
(d) **Enumeration tools for (L_d) and (U_k) at the Chernoff rate.**
- (L_d): N^+(Y) = number of graphs with degree sequence g = d - deg_Y that avoid Y. McKay85 Thm 4.6, as stated in Gao21 Thm 14 (r147: verified
  via Gao only), needs Delta_hat = Delta(g)^2 + Delta(g) Delta(Y) = o(m). Error O(Delta_hat^2/m). Here Delta(g) ~ C' sqrt(d log n), Delta(Y) <= d,
  m = eps d n/2 ~ n sqrt(d log n). Hypothesis: d = o(n). Error: d^{5/2} (log n)^{1/2}/n, which is o(1) iff **d = o(n^{2/5}(log n)^{-1/5})**.
  In that range nu_d^-(G)/mu_d(G) is an explicit expectation over percolations of G (the factor prod g_i! and exp(-lambda-lambda^2-mu_Y) of Thm 14).
  What remains is to show it is L1-flat in G (the cycle expansion of section 2). This is unproved and is the only real step.
  GIM Lemma 2.1 is the edge-probability form of the same enumeration and has the same range condition.
- (U_k): the residual k-factor complement is an r-factor of X with r = deg_X - k, mean eps k and range of the same order sqrt(k log n).
  GIM Thm 1.8 needs rng(t) = o(Delta(t)/log n) and Delta(t)/Delta(S) << 1/log n. The second condition holds (eps << 1/log n once k >> log^3 n);
  the first fails by a factor log n. GIM say (p.5) the ratio restriction is "the fundamental reason" for their range; the range restriction is
  worse here. McKay85 by complementation needs Delta(g) Delta(K_n \ X) = o(m) with Delta(K_n \ X) ~ n: it fails. IM25 needs degree >= tau n
  (r147). So **no tool counts these factors for any k = o(n)**. Linear k: IM25's beta-model allows ||d - lambda g||_inf = O(n^{3/4}) on dense
  hosts, which covers a sqrt(n log n) spread, so (U_k) might be within reach there. Not checked, and Q at linear k is not the interesting range.

## 4. Open range (d <= n^sigma)
| half | proved rate | Chernoff-rate status |
|---|---|---|
| lower | (log n/d)^{1/3}, log n << d = o(n) (GIM Thm 2.2; xi >= d/n too) | open; plausible route via McKay85 for d = o(n^{2/5}(log n)^{-1/5}); no route above that |
| upper | unquantified, d >> log^4 n (GIM Thm 2.6), about d^{-1/9} polylog from its proof; fixed eps from C log n (BIM25) | open for all d = o(n); no counting tool |
So for d <= n^sigma, Q is open everywhere. The best realistic target is the lower half alone for log n << d << n^{2/5}.

## 5. Recommendation
- Retire config-split as a route to Q. Its Q content is (U_D), which is easier to state and no harder to prove. Record (U_k) and (L_d) in
  main.tex's open-problems paragraph in place of "config-split does not imply Q, no link known": the link is (U_D).
- If one more round is spent: (L_d) for d << n^{2/5}. First a cheap feasibility check of the cycle-expansion step: with McKay's main term,
  compute E over percolations of G of the explicit weight for random d-regular G at moderate n, d (MC), and see whether the relative spread
  over G falls like (eps^2 d)^{-3/2}. If it does, the proof is a loop expansion of a vertex-edge model on G. If it does not, stop.
- The upper half: no round until there is a counting idea for factors with range ~ mean in sparse hosts. Do not reopen the process architecture: it caps at 1/3.

## Not checked
Kim-Vu 2004 and DFRS at source (rates taken from GIM's description); GIM 1906.02886 and KRRS. GIM Thm 3.1's error term (the o(1) in Thm 1.8),
so the upper-rate extraction in 3(b) is a lower bound on what their proof gives, not a theorem. McK85 itself (via Gao21 Thm 14 only).
The heuristics of section 2 (degree-variance sd, cycle-tilt chi^2) were not computed numerically.

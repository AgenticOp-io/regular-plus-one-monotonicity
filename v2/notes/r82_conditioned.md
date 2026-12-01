# r82: conditioned bounds P(K>=m | A), the law Q, and the base hypotheses, from first principles
Script: `v2/scripts/r82_conditioned.py` (run `python -I`; exact Fractions/integers, asserts, prints `r82 PASS`).
Setting: the r68 proof of thm:kcycle-r68. Regime R: k>=3, 3<=D<=n/(10k), n>=100k^2+1000k. b=1.2D/n<=1/25, lam=nb^2=1.44D^2/n, K=codeg(v,w)+1{vw}, A={uv in, uw out}, w in W.
Labels: [P] proved here; [C] exact brute-force check at n=8 (identities/counting only; the large-n inequalities are vacuous there).

## 0. Summary
- [P] The three base hypotheses M>=nD-2k, d_s>=D-2, |F_s|<=2 are **derived**, not assumed: conditioning a uniform D-regular graph on a path H is exactly the uniform law on the base (D-deg_H, F=H). They hold for every chain base beta_j and for every chain law Q_j.
- **Gap found and closed:** the first run r68 (f) also applies the one-step lemma to the auxiliary marginals p_us. For an interior path vertex s, its Q has |F_s|=3 and d_s=D-3, so r68 Lemma L's hypothesis "|F_s|<=2 after adding uv" is **false** there. Lemma A'_gen (sec 2) needs only max degree<=D, deficit<=4k and |F_x|,|F_y|<=3, and gives the same b. So every Q-side input of (f) holds as used.
- [P] The law Q: G -> G-uv maps law(G|A) exactly onto Q(. | uw not in G'), and K(G)=K(G') on A. Hence for every g>=0, **E[g(K)|A] <= (25/24) E_Q g(K)**.
- [P] Conditioned moment bound: **E[(K)_m|A] <= (25/24)(1+m/(1.2D)) lam^m** and **P(K>=m|A) <= (275/144) lam^m/m! <= 1.91 lam^m/m!** for every m>=0. The z-term satisfies **z <= (11/6) b lam^{d_v}/d_v!**.
- **Slip in r78 found (repeated in r81, which landed concurrently; its "smallest valid 69.12/138.24" should read 97.92/195.84):** E_Q[(K)_2] <= lam^2 drops the 1{vw} term. The correct bound is lam^2(1+5/(3D)). The constants 466 and 932 still hold: corrected 362.88 and 725.76 with the text's crude ratio, and true sups 97.92 and 195.84 at D=4, d_v=2. The text's literal 2.08 lam^2 is r80's 2 lam^2 times 1.04.
- Largest conditioning set actually used: **2D** (z-term), within r76's 2D+2.

## 1. Base hypotheses [P], [C]
**Lemma B (conditioning = base).** Let H be an edge set with P(H in G)>0, G uniform D-regular on [n]. Then the law of G-H given H in G is uniform on beta(H): the simple graphs with degrees d_s=D-deg_H(s) that avoid F=H.
Proof. G -> G-H is a bijection from {G D-regular: H in G} onto beta(H). Its inverse G' -> G'+H is well defined because G' avoids H, so G'+H is simple and has degree D everywhere. A bijection between finite sets maps the uniform law to the uniform law. The same holds with any base in place of "D-regular": if uv is not in F, then G -> G-uv maps {G in beta: uv in G} onto beta' = (d-e_u-e_v, F+uv). QED
**Chain.** P(C_k in G) = prod_j P(c_j | c_1..c_{j-1}), with c_j = v_{j-1}v_j (indices mod k). By Lemma B, factor j is an edge marginal in beta_j := beta(H_{j-1}), where H_{j-1} is the path v_0..v_{j-1} with j-1 edges.
- Every vertex has deg_H <= 2 (H is a path), so d_s in {D-2,D-1,D} and |F_s| = deg_H(s) <= 2.
- Deficit nD-M = 2|H| = 2(j-1) <= 2k-2. Vertices in W=V\S have degree D and no forbidden pair, so every permutation of W is an automorphism of the base (exchangeability).
- Chain step (u,v)=(v_{j-1},v_j). uv is not in F: for j<k, v_j is fresh; for j=k, v_{k-1}v_0 is not a path edge since k>=3. Q_j = beta(H_j), where H_j is a path (j<k) or the k-cycle (j=k), so it has max degree 2. Hence **Q_j has deficit 2j<=2k, d>=D-2, |F_s|<=2**: r68 Lemma L's hypotheses hold for the chain step. The degree d_v>=2 holds because v=v_j is fresh (d=D) or v_0 (d=D-1).
- First run (f): p_us for s in S\u with us not in F, in beta_j. Its Q is beta(H_{j-1}+us), and H_{j-1}+us has max degree <= 3. So **deficit 2j<=2k, d>=D-3, |F_s|<=3**, attained at an interior s. The role with degree >= 2 can always be taken to be u = v_{j-1}, since deg_H(u)<=1 gives d_u>=D-1>=2 (r68 sec 6 confirmed).
- [C] Script part 1: for (n,D,k) in {(8,3,4),(8,4,4),(8,3,5),(8,4,3)} and every j, the set {G-H : H in G, G D-regular} equals the enumerated beta(H_{j-1}), and {G-uv : uv in G in beta} equals the enumerated Q. Part 5 checks the bookkeeping symbolically for all k<=40, all j and all first-run pairs.

## 2. Lemma A'_gen [P], [C]
**Hypotheses.** A base on [n] has max degree <= D, M = sum d >= nD-4k, and forbidden set F. Take xy not in H0 and not in F, with |H0| = h <= 2D+2 and |F_x|, |F_y| <= 3.
**Claim.** P(xy | H0) <= d_x d_y / (M - 2D(D+1) - D(|F_x|+|F_y|) - 2h).
Proof (the r80 switching; only the exclusion count is generalised). Let S1 = {G : H0+xy in G} and S0 = {G : H0 in G, xy not in G}. Then P(xy|H0) <= |S1|/|S0|.
Forward step: for G in S1 and an oriented edge (a,b) of G, set G' = G-xy-ab+xa+yb. The step is valid unless one of the following holds:
- a in N[x] (at most (D+1)D oriented edges);
- b in N[y] (at most (D+1)D);
- a in F_x (at most |F_x|D);
- b in F_y (at most |F_y|D);
- ab in H0 (2h).
Excluding a in N[x] and b in N[y] also rules out a=y and b=x, so xa and yb are distinct new edges. G' is simple, has the same degrees, contains H0, avoids F and avoids xy, so G' is in S0.
Backward: (G',(a,b)) with a in N_{G'}(x) and b in N_{G'}(y) determines G, so the map is injective, and each G' has at most d_x d_y images. So |S1|(M-excl) <= |S0| d_x d_y. QED
**Regime.** excl <= 2D^2+2D+6D+4D+4. So den/(nD) >= 1 - 2D/n - 12/n - (4+4k)/(nD) >= L(k) := 1 - 1/15 - 12/(1000k) - (4+4k)/(3000k). L is increasing in k and L(3) >= 0.9 (exact). Hence P(xy|H0) <= D^2/(0.9nD) < b. By the chain rule, **P(H|H0) <= b^{|H|} whenever |H0|+|H|-1 <= 2D+2**.
This covers every base above (deficit <= 2k <= 4k, |F| <= 3). Note d_s >= D-2 is **not** needed by the lemma. It enters only through the deficit and through the identity side (d_v, a_v, f, Phi_v in beta_j, where it holds by sec 1).
[C] Part 3: forward counts >= M-excl, valid images, injectivity, and total <= |S0| d_x d_y on the first-run Q with |F_x|=3, d_x=D-3 (n=8, D=4), five (x,y,H0) cases. Part 4: the denominator arithmetic on a grid, plus L(3) and monotonicity exactly.

## 3. The law Q [P], [C]
**Lemma Q.** Let uv not be in F, P(A)>0, and Q = uniform law on beta' = (d-e_u-e_v, F+uv). Then:
(i) law(G-uv | uv in G) = Q, and law(G-uv | A) = Q( . | uw not in G').
(ii) On A, K(G) = K(G-uv) <= d_v-1.
Proof. (i) Lemma B applied to beta; since w != v, the event {uw not in G} equals {uw not in G-uv}. (ii) Deleting uv changes only the neighbourhoods of u and v. u is a common neighbour of v and w only if uw is in G, which is false on A, so codeg(v,w) is unchanged. The pair vw is not uv. On A, u is a neighbour of v that is neither w nor a common neighbour, so K <= d_v-1. QED
**Corollary.** For g >= 0: E[g(K)|A] = E_Q[g(K) 1{uw out}]/Q(uw out) <= E_Q g(K)/(1-b) <= (25/24) E_Q g(K). Here Q(uw) <= b by Lemma A'_gen on Q (h=0), and b <= 1/25.
The same computation gives r77's P(.|A) <= P_Q(.)/(1-b) for every event of G' (r77 secs 1-3 use exactly this).
[C] Part 2: for every j, w and m <= D, P(K>=m|A) = Q(K>=m | uw out) exactly, and K is preserved on every G in A.

## 4. Conditioned moment bound [P]
On Q, K = c + tau, where c counts common neighbours x not in {v,w} and tau = 1{vw}. By Pascal, (K)_m = (c)_m + m tau (c)_{m-1}.
- E_Q(c)_m is a sum over ordered distinct tuples of Q(vx_i, wx_i for all i). The 2m edges are distinct, and Lemma A'_gen applies with conditioning sets <= 2m-1 <= 2D-3. Tuples containing x_i=u contribute 0 because vu is in F'. Hence E_Q(c)_m <= n^m b^{2m} = lam^m.
- m E_Q[tau (c)_{m-1}] <= m n^{m-1} b^{2m-1} = lam^m m/(1.2D).
So **E[(K)_m|A] <= (25/24)(1+m/(1.2D)) lam^m** for 1 <= m <= D-1. For m >= d_v the bound is trivial: K <= d_v-1 on A, so (K)_m = 0.
Then P(K>=m|A) <= E[(K)_m|A]/m! <= (25/24)(11/6) lam^m/m! = **(275/144) lam^m/m! <= 1.91 lam^m/m!**, for all m >= 0. This is below the 2(25/24) = 2.083 that r77/r78 assumed, so the tail terms 37.5, 4.2T and 75T are covered.
[C] Part 2 checks E_Q(K)_m = (tuple sum) + m (vw sum) exactly for m <= 2, Q(vu) = 0, and P(K>=m|A) <= Q(K>=m)/(1-q) <= E_Q(K)_m/(m!(1-q)).
**z-term (r68 (b)).** z = P(B, K=d_v) <= E[1_uw 1_{uv out} (K)_{d_v}]/d_v!. Any tuple with x_i=u needs uv in G, so it contributes 0. Each remaining term is P of <= 2d_v+1 <= 2D+1 distinct edges, conditioning <= 2D. Hence **z <= (11/6) b lam^{d_v}/d_v! <= 2 b lam^{d_v}/d_v!**, which is r68's bound, now derived. [C] in part 2.

## 5. Correction to r78 (sec 4(d)) [P], [C]
r78 wrote E_Q[(K)_2] <= n^2 b^4 = lam^2. That is the c-part only; the 1{vw} part 2 E_Q[tau c] <= 2nb^3 was dropped.
Correct: E_Q(K)_2 <= lam^2(1+5/(3D)), with factor <= 14/9 at D=3.
Small part of a_v R2: 2(25/24)(2.0736)(1+5/(3D)) D^3/(d_v^2(d_v-1)) D/n^2.
- With the text's crude ratio <= 54: **362.88 <= 466**, and a_v x **725.76 <= 932**.
- True sup over D < 3000, d_v in [max(2,D-2), D]: 97.92 at D=4, d_v=2, so a_v x = 195.84.
Both r68 constants stand. r78's "466.56 > 466 for the literal line" is right as arithmetic. Its reading of 2.08 = 2 x 1.04 as an "undeclared factor 2" is wrong: the 2 is the moment bound's E(K)_2 <= 2 lam^2. With the sharper 1+5/(3D) <= 14/9 < 2 the chain closes with 25/24. [C] Part 7.

## 6. Still NOT proved / not covered
- r77's other (f) steps were not re-audited here beyond their Q-side inputs: tau, zeta, the B-term 25.5/n, and the identity side.
- The two-switch identity with the f-term (r67c, r68 sec 3: a bijection proof plus a brute-force check on 1266 triples) was not re-audited in this round.
- Unchanged: sec 4(e),(g) bookkeeping (r76/r77), the T/Zs values (r74/r79), and the product sec 5. The whole chain is still unrefereed outside these notes.

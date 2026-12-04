# r147: external citation audit of v2/paper/main.tex

Method: statements read from the arXiv PDFs (pdftotext + page images) for Gao20, McK11, Gao21, BIM25 and Gao's arXiv:1105.5913 (for the Gao13 title); IM25 via arXiv HTML through a fetch agent (first ~80k of 158k chars verbatim; Assumptions 1.1, Thm 1.2-1.5, 2.4-2.7 are in the verbatim part, Appendix A was NOT read). Not reachable: McK85 (no online copy), Gao13 RSA text (Wiley 403), KSVW01. "unverified" = not checked against source text. No text from this repository was sent to any service.

## 1. Sources vs. use

### Gao20 (arXiv:2012.01492 v3), Theorem 6 -- VERIFIED
Source: d=(d_1..d_n), M=sum d_i even, Delta^2=o(M). H_1,H_2 disjoint, d^{H_1} <= d, Delta(H_2)=O(Delta). d~=d-d^{H_1}, M~=M(d~), M~_j=sum (d~_i)_j (falling factorial). Assume M~=Omega(M), uv notin H_1 u H_2. Then
P(uv in G(n,d) | H_1+, H_2-) = (1+O(Delta^5 n/M^3)) * d~_u d~_v/M~ * (1 - M~_2^2/M~^3 - M~_2/M~^2 - sum_{(x,y) in W} d~_x d~_y/M~^2) * (1 - phibar(uv)/M~),
phibar = -2(d~_u+d~_v)+2 - sum_{x in N(u)} d~_x - sum_{y in N(v)} d~_y - (d~_u+d~_v-2) M~_2/M~ + d~_u d~_v; W = {(x,y): xy in H_1uH_2, xu,yv notin H_1uH_2, {x,y} cap {u,v} empty}.
No size bound on H_1 beyond d^{H_1}<=d and M~=Omega(M). Hypotheses are asymptotic (o, Omega, O), O-constant not given. Gao20 Remarks 7-8: meant for large H (perfect matchings, d up to n^{1/2}).
main.tex use (hyp:gao6 l.6462; also l.4931, 4970, 5054, 5161, 5222, 8694, 8711): d=D*1, H_2=empty, M=Dn gives Delta^5 n/M^3 = D^2/n^2 (correct). phibar, A, B in hyp:gao6 match the source term by term. M~=Dn-2|H_1| >= cM from |H_1|<=(1-c)Dn/2 (correct).
Mismatches / caveats:
 (a) hyp:gao6 is a QUANTIFIED form ("for every c there are C_G(c), eps_0(c) with D<=eps_0 n"). The source states only asymptotics. Uniformity over H_1 and D is NOT stated in the source; it is added by main.tex (l.6485 "which is how the theorem is stated" overstates). It is the natural reading, since the error depends only on (Delta,n,M), but a referee can call it an assumption. That is presumably why main.tex "assumes" rather than cites; main.tex never says so (my inference). I found no flaw in the source statement itself.
 (b) l.8694 "Assume Thm 6 for g with Delta(g)=o(n^{1/2})": allowed (general d, Delta^2=o(M)); constants uniform over the epsilon_n window are again added.
 (c) Chaining ~Ln conditional edges into a containment probability of a union of matchings (l.8711, 4970) is main.tex's own step; each step needs M~=Omega(M) with the growing H_1.
 (d) Source error is relative D^2/n^2 per edge; l.5054 consistent.
Theorem in source: yes (Theorem 6).

### IM25 (arXiv:2508.18731) -- Thm 1.2, 1.3, (1.3), 2.4, 2.5, 2.6, Lemma 2.7 exist; A.1(a) unverified
Abstract: "Let G be a dense graph with good expansion properties and not too close to being bipartite"; counts d-factors of G; average degree any power of n.
Assumptions 1.1: (a) d_j<=g_j; (b) |beta_j-beta_k|<=C; (c) Lambda>=B n^{sigma-1}; (d) Cheeger h(G)>=Lambda^{-1}log^2 n and signless-Laplacian least eigenvalue q(G)>=tau_Q n (so min degree >= tau_Q n: DENSE host required; no separate bipartite clause); (e) ||delta||_inf=O(Lambda^{1/2}n^{1/2-sigma/2}), ||delta||_1=O(n^{1+eps}).
Thm 1.2: N(G,d)=2M/((2 pi Lambda n)^{n/2}|A|^{1/2}) exp(sum_{r<=r0} kappa_r(R_l0(Y))/r! + O(n^{-p})), l0=2ceil((1+p)/sigma), r0=l0-2; relative error; implied constants depend only on p,B,C,sigma,tau_Q,eps (host-uniformity IS in the source given these).
Thm 1.3 / (1.3): beta_j=(1/2)log(lambda/(1-lambda))+gamma_j, gamma=Lambda^{-1}Q^{-1}(d-lambda g); if ||d-lambda g||_inf=O(Lambda^{3/4}n^{3/4-sigma/4}) and ||.||_2=O(Lambda^{1/2}n^{1+eps/2}) then (b),(e) hold, ||delta||_inf=O(Lambda^{-1}n^{-1})||d-lambda g||_inf^2 and the l1 analogue.
Thm 2.4: kappa_r(Y)=O(n^{r+1}) max C_l1...C_lr. Thm 2.5: if permutation-averaged covariance differences <=mu (shared vertex) / mu/n (else) and coefficient l1-differences <= mu_l n^2 C_l, then |kappa_r(Y)-kappa_r(Y~)|=O(n^{r+1}) max prod C (mu + sum mu_l). Thm 2.6 and Lemma 2.7: main.tex l.3525-3745 restate them in matching form (alpha<=1/100, e^{3 alpha t/2}, 2^u, |K|<=e^{(100 alpha)^{s+1}}-1; ||T||_inf^{t-1}||T||_1 z^t/(t-1)!). Thm 2.6 and Lemma 2.7 are themselves quoted by IM25 from earlier papers.
main.tex use:
 - prop:im-containment (l.2326): host K_n-X, X max degree <=n^{1/2}, min(D,n-1-D)>=cn. LINEAR degree only. Checks (a),(c),(d) with sigma=1/2, tau_Q=1/2 plus Thm 1.3 hypotheses: the arithmetic agrees with the assumptions as I read them (q(K_n-X)>=n-2-2n^{1/2}). Whether IM25's "Cheeger constant" is the edge-boundary version used at l.2354: unverified (definition not read). l0=2ceil(2/1)=4, r0=2 at sigma=1, p=1 matches l.2505.
 - "beta-model": real (lambda_jk(beta) logistic, Thm 1.3). "subgraphs of degree <= n^{1/2}" is main.tex's application, NOT an IM25 hypothesis (n^{1/2}, n^{1/6} in IM25's intro refer to earlier work on K_n-G).
 - main.tex hosts (regular graphs with degree >= cn, <= sqrt(n)/3 matchings removed) satisfy dense + expansion + non-bipartite as checked. IM25 does NOT reach D=o(n): Assumption (d) forces degree >= tau n. Any use of IM25 for sparser D is outside its hypotheses.
 - Thm 2.5 averaging convention (l.2620, l.2905): matches my paraphrase; exact wording unverified.
 - Thm A.1(a) (||Q^{-1}||_inf=O(1/n), l.2535): UNVERIFIED.

### BIM25 (arXiv:2510.20765 v2) -- PARTLY: BIM25 contains no rate
Thm 1.1: for each eps>0 there is C: for d>=C log n, p_*,p^* in [(1-eps)d/n,(1+eps)d/n] and a coupling with P(G_*<G<G^*)=1-o(1). eps FIXED; no formula for C(eps). Conj 1.3 = process conjecture, only a conjecture ("seems to fundamentally require additional ideas"). Conj 1.2 (GIM monotone coupling) also only a conjecture. Thm 2.4: edge-count ratio in F(n,d,m) within 1+C_0 max{mu/log n,(n log n/m)^{1/8}}; the 1/8 is in m, not an epsilon rate. Lemma 8.1: path counts (1 +- eta)^k d^k/n with eta=C_0 mu/log n, mu a free small constant, d>=n^eps.
main.tex (v2): l.889, 897, 8566 use Conj 1.3 only under "Assume": correct. eps_0=C_3(log n/d)^{1/3} (l.277, 8769 and v2 intro) comes from v1 (thm:quant-third-global, v1 l.1046), whose abstract says "Reading the error budget ... with absolute switching constants yields ... 1/9, 1/5, 1/3". So the 1/3 rate is a CLAIM OF THE v1 MANUSCRIPT, obtained by re-reading BIM25's proof, not a theorem of BIM25. v1 l.127 ("for d>=n^sigma the same rate 1/3 was already available from [Lemma 8.1]"): Lemma 8.1 as stated gives eta=C_0 mu/log n with mu constant; no (log n/d)^{1/3} appears. v1 l.1041-1043 ("exponent 1/3 optimal for the deletion-process / B2 architecture of [§3]") is an optimality claim BIM25 does not make. I did not re-derive v1's rate (separate proof, outside a citation audit): UNVERIFIED.

### McK11 (arXiv:1002.3018 v2) -- VERIFIED
Thm 3: a,b>0, a+b<1/2; there is eps(a,b)>0: d_j-d, x_j=O(n^{1/2+eps}) uniformly, |X|=O(n^{1+2eps}), min{d,n-d-1}>=n/(3a log n) for large n. Cor 5 (regular d): P(X subset G)=lambda^{|X|} hit, hit=exp((1-lambda)|X|/(lambda n) - (1-lambda)X_2/(2 lambda n) - (1-lambda^2)X_3/(6 lambda^2 n^2) + (1-lambda)|X|^2/(lambda n^2) - (1-lambda)H/(lambda n^2) + O(n^{-b})). Identical to eq:mckay-hit in main.tex l.1905-1921. Cor 6: hit=exp(-(1-lambda)x(x-2)/(4 lambda) - xR/(2 lambda^2 n^2) - K/(2An^2)+O(n^{-b})); at x=1, R=K=0: (1-lambda)/(4 lambda), matches l.1925.
Caveats: (i) DENSE only (d>=n/(3a log n)). (ii) "error uniform over all d and X with fixed constants" (l.1923): the source's O(n^{-b}) is "as n->infinity" under the hypotheses; uniformity is the standard reading but not stated. (iii) l.1895 remark about "polynomially small degree" not checkable.
Thm 1 (sparse; Delta=d_max(d_max+x_max)=o(E), error O(Delta^2/E)): matches l.2095-2110; source attributes it to McK85 without theorem number, so "restates McK85" is right.
Journal data (CPC 2011, doi 10.1017/S0963548311000034): unverified.

### McK85 "Theorem 4.6" -- NOT VERIFIED AT SOURCE (secondary only)
Gao21 says "For large subgraphs, we apply the following enumeration result of McKay [18, Theorem 4.6]" and states it as Theorem 14; Gao20 Remark 8 also cites "McKay [16, Theorem 4.6]". Two independent papers cite the number; I could not open McK85.
Gao21 Thm 14 (read): g>=0 integers, m=||g||_1/2, X simple graph with degree sequence x, Delta(g)>=1, Delta^(g)=Delta(g)^2+Delta(g)Delta(x)=o(m): N(g,X)=((2m)!/(m!2^m prod g_i!)) exp(-lambda-lambda^2-mu+O(Delta^(g)^2/m)), lambda=sum g_i(g_i-1)/(4m), mu=sum_{ij in X} g_i g_j/(2m). main.tex l.6196-6205 restates this correctly (as pairing probability, same hypothesis and error). Uses l.277, 565, 8210, 8769, 8800, 8833, 8862: the check delta(d+delta)^2/n=o(1) is Delta^^2/M with Delta^=delta(delta+d), M=delta n/2: correct. l.8862 prefactor (gn-1)!!/g!^n consistent. Any use needing McK85's exact hypotheses relies on Gao's transcription.

### Gao21 (arXiv:2104.11850 v2) -- VERIFIED for what was checked
Thm 14, Cor 15 (d>=3, d=o(n), H = k isolated edges + disjoint cycles on the rest, error O(d^3/n)), Lemma 18 (d=o(n^{1/3}), d>=3, E Y^2) exist. Eq (8) and Lemma 17: main.tex l.6266-6268 ("E_4+(D^2-1)/4 is phi(D,beta) of eq (8)", "Lemma 17") UNVERIFIED (display garbled in extraction, Lemma 17 not read). Cor 15 at overlap 0 (l.9026) not checked in detail.

### Gao13 (RSA 2013, doi 10.1002/rsa.20418) -- title confirmed, theorem numbers UNVERIFIED
Title "Distribution of the number of spanning regular subgraphs in random graphs" (from Gao's own bibliography in arXiv:1105.5913; Wiley blocked). 1105.5913 cites "[2, Theorems 2.3 and 2.4]" for the d-factor distribution, so a Theorem 2.4 exists. main.tex l.5769-5778 (Thm 2.1: exp(L^2(1-p)/(2p)) variance ratio in G(n,p); Thm 2.4: X/EX->1 in G(n,m)): unverified. The L^3=o(n) restriction explanation (l.5778) is main.tex's reading of the switching error.

### FJS19 (arXiv:1803.10360)
Ferber-Jain-Sudakov, "Number of 1-factorizations of regular high-degree graphs", Combinatorica 40 (2020). Main theorem is Theorem 1.2 (d>=(1/2+n^{-1/C})n gives >= ((1-n^{-1/C})d/e^2)^{dn/2} 1-factorizations). I did not locate a numbered FJS19 citation in main.tex: unverified.

### Others (not asked)
RW94 Thm 1, CFR02 Thm 1(b), KSVW01 Thm 2.4 (author list in bib is Krivelevich-Sudakov-Vu-Wormald, which is right; the task text's "Kim" was a slip), Wormald99 Thm 4.1 / 2.19: unverified.

## 3. Internal consistency (grep \cite[)
Gao20 is always Theorem 6 (H_2=empty throughout except the general-degree use at l.8694): consistent. McK85 is always Theorem 4.6 and is identified with Gao21 Thm 14 (l.6196, 6717, 6772). McK11: Thm 1 (sparse), Thm 3, Cor 5, Cor 6 (dense): each exists, used consistently. IM25: Thm 1.2, 1.3, A.1(a), (1.3), 2.4, 2.5, 2.6, Lemma 2.7 all exist with the content claimed except A.1(a), unverified. BIM25: Conj 1.3 only (Lemma 8.1 only through v1). Gao21: Thm 14, Cor 15, Lemma 17/18, eq (8). `\cite[Proposition~...]{PlusOneV1}` are companion (v1) references, not external. No number is used for two different statements.

## 4. Verdict
| Citation | Statement exists | Matches use | main.tex results at risk |
|---|---|---|---|
| Gao20 Thm 6 | Y | partly: source asymptotic; quantified/uniform hyp:gao6 is main.tex's addition | all "Assume Thm 6" results (plus-one, growing-degree, residual-factor; l.181, 199-201, 4931, 5161, 5222, 8694) |
| IM25 Thm 1.2/1.3/(1.3) | Y | Y for linear-degree dense hosts; NOT applicable to D=o(n) | prop:im-containment, thm:peel-second-moment-third/sqrt (linear D only) |
| IM25 Thm 2.4/2.5/2.6, Lem 2.7 | Y | Y (2.5 averaging wording from a paraphrase) | cumulant comparison l.2604-2630, 2905, 3525-3745 |
| IM25 Thm A.1(a) | unverified | unverified | l.2535 |
| BIM25 Thm 1.1 | Y | Y (fixed eps only) | none directly |
| BIM25 Conj 1.3 | Y (conjecture) | Y: used only under "Assume" | l.889-897, 8566 (conditional) |
| BIM25 "rate 1/3" | N (no rate; Lemma 8.1 error C_0 mu/log n; Thm 2.4 exponent 1/8 is in m) | N: v1's own derivation; "optimal for BIM25 architecture" is v1's claim | everything using eps_0=C_3(log n/d)^{1/3}: l.277, 8769, v2 intro, v1 quant-third/-global |
| McK11 Thm 3/Cor 5/Cor 6 | Y | Y (formula identical); dense only; uniformity not stated | eq:mckay-hit users l.1895-1925 |
| McK11 Thm 1 | Y | Y | l.2095 |
| McK85 Thm 4.6 | unverified at source (cited as 4.6 by Gao20 and Gao21) | Y via Gao21 Thm 14 | l.277, 565, 8210, 8769-8862; Thm 14 uses l.6196-6772 |
| Gao21 Thm 14, Cor 15, Lem 18 | Y | Y for Thm 14; eq (8), Lem 17, Cor 15 overlap 0 unverified | l.6057-6290, 9026-9032 |
| Gao13 Thm 2.1, 2.4 | unverified (title Y) | unverified | l.5769-5778 (a remark) |
| FJS19 | Y (Thm 1.2) | numbered cite not located | unverified |

Mismatches to fix or flag: (1) hyp:gao6 uniformity is main.tex's, and l.6485 "which is how the theorem is stated" is inaccurate; (2) the "rate 1/3 from BIM25" and "optimal for BIM25's architecture" are not in BIM25: v1's unverified extraction; (3) IM25 is dense-host only, so IM25-based containment is linear-degree only; (4) McK11 "uniform over d and X" is not stated; (5) unverified: Gao21 eq (8), IM25 A.1(a), McK85 4.6, Gao13 2.1/2.4.

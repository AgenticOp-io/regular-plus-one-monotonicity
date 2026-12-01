# r80: proof of the moment bound P(K >= m) <= 2 lambda^m/m!, and Lemma A' counting for all n
Script: `scripts/r80_moment_bound.py` (python -I, exact; PASS). Same setting as r68 sec 2: regime R (k>=3, 3<=D<=n/(10k), n>=100k^2+1000k), base beta (n vertices, degrees d_s<=D, M=sum d >= nD-2k, forbidden sets |F_s|<=2), uniform simple graph G avoiding F. K = codeg(v,w) + 1{vw}, b = 1.2D/n <= 0.04, lambda = n b^2 = 1.44 D^2/n.

## A. Lemma A' (counting) for all n [P]
Claim: for edge sets H0 (h=|H0|), xy not in H0, P(xy | H0) <= d_x d_y/(M - 2D^2 - 6D - 2h) whenever the denominator is positive.
Proof. S1 = {G : H0 + xy in G}, S0 = {G : H0 in G, xy not in G}. P(xy|H0) = |S1|/(|S1|+|S0|) <= |S1|/|S0|.
Forward: for G in S1 and an oriented edge (a,b) of G (ab in G), set G' = G - xy - ab + xa + yb. G' is simple, degree-preserving, contains H0 and avoids xy provided: ab not in H0; a not in N[x]; b not in N[y]; a not in F_x; b not in F_y (then xa, yb are absent from G, allowed, and distinct, since x,y adjacent excludes a=y,b=x). Oriented edges violating a condition: a in N[x]: <= (D+1)D; b in N[y]: <= (D+1)D; a in F_x, b in F_y: <= 2D each; ab in H0: 2h. So at least M - (2D^2+6D+2h) valid (a,b) per G.
Backward: G' in S0 and (a,b) with a in N_{G'}(x), b in N_{G'}(y) recovers G = G' - xa - yb + xy + ab. The map (G,(a,b)) -> (G',(a,b)) is injective, so |S1|(M-excl) <= |S0| d_x d_y. QED.
This argument is uniform in n; nothing in it uses n<=9. The script checks it on ALL labelled regular graphs for (n,D) = (6,2),(6,3),(8,3),(8,4), several H0, F (actual forward counts >= M-excl, total forward <= total backward). The numeric final inequality (den >= 0.9nD, b<=0.04) is r76; r80 re-checks it exactly with |H0| = 2D-1 (the largest conditioning set used below) for k=3..199.
So Lemma A' is **proved for all n** (it was only brute-forced before).

## B. Moment bound [P]
Chain rule: for an edge set H, |H| <= 2D, P(H) = prod_i P(e_i | e_1..e_{i-1}); conditioning sets have size <= 2D-1 <= 2D+2, so by A and r76 each factor is <= b: **P(H) <= b^{|H|}** (if P of a conditioning event is 0 then P(H)=0).
Write K = c + tau, c = #{x != v,w : vx, wx in G}, tau = 1{vw in G}. Pascal: (c+tau)_m = (c)_m + m tau (c)_{m-1} (tau in {0,1}).
- E(c)_m = sum over ordered tuples of distinct x_1..x_m of P(vx_i, wx_i all in G). The 2m edges are distinct, 2m<=2D, so each term <= b^{2m}; there are <= n^m tuples: E(c)_m <= n^m b^{2m} = lambda^m.
- E[tau (c)_{m-1}]: edges vw, vx_i, wx_i (i<m), 2m-1 distinct: <= n^{m-1} b^{2m-1}. Times m: m n^{m-1} b^{2m-1} = lambda^m m/(nb) = lambda^m m/(1.2D).
Hence E(K)_m <= lambda^m (1 + m/(1.2D)) for 1<=m<=D. With m<=D: <= (11/6) lambda^m <= 2 lambda^m.
Tail: (K)_m >= 0 always and >= m! when K>=m, so P(K>=m) <= E(K)_m/m! <= 2 lambda^m/m! for 1<=m<=D. For m>D: K <= d_v <= D (codeg <= d_v, and if vw in G then codeg <= d_v-1), so P(K>=m)=0. m=0 is trivial. So the bound holds **for every integer m >= 0** (constant 11/6 for m>=1). QED

## Status / what is NOT covered
- Proved: the bound for the law of the base beta (unconditioned), every m, every n in R, with Lemma A' proved for all n.
- Not covered: the conditioned versions used in sec 4 (P(K>=m | A), A = {uv in, uw out}): they use r77's P(.|A) <= P(.)/(1-b) (1.042) and the law Q (base with F+uv, deficit 4k), covered by r76 step 3 and r77 but not re-derived here.
- Hypotheses carried over from r76 (not re-derived): M >= nD-2k, d_s >= D-2, |F_s| <= 2 in every base to which the bound is applied.
- main.tex sec 4(d) constants (932, 466, 37.5) and T/Zs are untouched.

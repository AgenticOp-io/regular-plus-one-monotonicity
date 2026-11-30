# r68: referee report on r67c + final statement and proof with explicit constants
Scripts re-run: `r67c_brute.py` (identity verified on 1266 triples, f-term needed in 444: PASS), `r67c_exact.py 3 3,4,5 16 24 32` (reproduces r67c sec 5 numbers, e.g. k=3 D=3 n=32: 3.957), new `r68_constants.py` (tail suprema).
main.tex / STATUS.md untouched. Labels: [P] proved here by hand, [N] a numeric scan of an explicit function, [Q] quoted/standard.

## 0. Verdict
No error found in r67c. The identity, the bracket algebra, the product and f1 all check independently. Gaps found (all fixed below):
 G1. Lemma A' (forbidden-pair edge bound) was asserted; now written with constants (sec 2).
 G2. r67c needed d_v >= 3 for the z and tail bounds, which is why D=3,4 were delegated to the fixed-D Proposition. It is enough that d_v >= 2,
     and the chain can always be oriented so that this holds for every D>=3 (sec 6). So D=3,4 are covered by the same proof; no separate case.
 G3. "O(k/n)" in the first-run p_us bound hid a +O(1) term (it is (3.7k+150)/n); harmless but now explicit.
 G4. The theorem was stated for D<=cn with c unspecified. The proof needs kD <= n/10 (so sigma_u small), i.e. c = 1/(10k). Stated now.
 G5. Constants are crude (the D-coefficient is ~1.4e4). The tail suprema T, Zs are certified by a finite scan [N], not a closed-form proof.
Not gaps (checked): pairing of B/K/f preservation, forward/backward counts, z-term, t_u exact by exchangeability, the cancellation of the
k, kD terms (computed B_j by hand for j=2,3,k and k=3: b = D, 2D, 2D+2j-5, 3D+2k-9, sum k(2D+k-4); f1 algebra).

## 1. Theorem
Fix k>=3. Regime R: 3 <= D <= n/(10k), n >= 100k^2 + 1000k. For a uniform D-regular simple graph on n vertices,
  E C_k = (D-1)^k/(2k) * (1 + f1/n + eps),  f1 = k(D(5-k)+2k-8)/(2D),
  |eps| <= (0.36 k^4 + 9.6 k^3 + 365 k^2 + 1.4e4 * k D) / n^2.      (constants crude; [P] + [N] for T, Zs)
Dependencies: only the exact switching identity (sec 3) and the elementary bounds of sec 2, 4; no (M), no H/H0.

## 2. Edge bound with forbidden pairs [P]
Base beta: n vertices, S (|S|=k) with degrees d_s in {D-2,D-1,D}, others degree D, forbidden set F in S (|F_s|<=2), uniform on simple graphs avoiding F.
Lemma A'. Let xy not in H0 an edge set, |H0|=h. Then P(xy | H0) <= D^2/(M - 2D^2 - 6D - 2h), M = sum d >= nD - 2k.
Proof. S1 = {G: H0 + xy in G}, S0 = {H0 in G, xy not}. Forward: oriented edges (a,b) of G, ab not in H0, excluding a in N[x], b in N[y], a in F_x, b in F_y
(the new edges xa, yb must be absent and allowed). Excluded oriented edges <= (D+1)D + (D+1)D + 2D + 2D + 2h = 2D^2+6D+2h. (a,b not in {x,y}
is implied since y in N(x), x in N(y).) Result xa,yb in, xy,ab out lies in S0. Backward from S0: <= d_x d_y <= D^2 pairs (a in N(x), b in N(y)). QED
In R: D <= n/30, n>=1000k, so for h <= 2D+2 the denominator is >= 0.9 nD (2D^2 <= nD/15, (10D+4+4k)/(nD)<=0.03).
Hence **P(H | H0) <= b^{|H|}, b := 1.2 D/n <= 0.04**, for |H|+|H0| <= 2D+2.
K = codeg(v,w) + 1{vw}, lambda := n b^2 = 1.44 D^2/n. Using (c+tau)_m = (c)_m + m tau (c)_{m-1} and counting 2m (or 2m-1) distinct edges:
 E(K)_m <= lambda^m (1+m/(1.2D)) <= 2 lambda^m (m<=D),   P(K>=m) <= 2 lambda^m/m!.
Witness x=u/s never occurs where the vx edge is forbidden (x in F_v), so the edge sets in sec 4 are distinct.
Notation: x := D/n <= 1/30; dv >= D/3 whenever dv >= max(2,D-2).

## 3. Identity [P, brute-force checked]
Exactly as r67c sec 2. u,v in S, uv not in F, w in W, A={uv in, uw out}, B={uw in, uv out}, f=|N(w) cap F_v|. G -> G-uv-wx+uw+vx, x in N(w)\(N[v] u F_v),
is a bijection onto (B minus {K=d_v}) restricted to the matching K, f classes, with forward count D-K-f and backward count d_v-K. So
  P(B) - z = P(A) rho, z = P(B,K=d_v), rho = 1+delta, delta = E[(a_v-f)/(d_v-K) | A].
With q = P(uw|uv), t = P(uw), r = q p (p = p_uv): **p = (t - z)/(1 + delta(1-q))** (exact; r67c's display solved for p).
Expansion (d_v>=2): 1/(a-K) = 1/a + K/(a(a-1)) + (K)_2/(a(a-1)(a-K)) gives
  delta = a_v/d_v + a_v E[K|A]/(d_v(d_v-1)) + a_v R2 - J2,  R2 = E[(K)_2/(d_v(d_v-1)(d_v-K)) | A],  J2 = E[f/(d_v-K)|A].

## 4. One-step lemma with constants [P]+[N]
Lemma L. In R, u,v in S, uv not in F, d_v >= 2, |F_s| <= 2 for the base AND after adding uv, W-exchangeable. Then
  p_uv = d_u d_v/(nD) * (1 + B/(nD)) (1+theta),  B = D + A - a_u - a_v - a_u a_v + Phi_u + Phi_v,
  |theta| <= [7.1 k^2 + 327 k + c_D D]/n^2,  c_D = 1270 + 8.6 Zs + 84 T = 1.27e4 (T=129.6, Zs=66.4 from r68_constants.py [N]).
Proof (all O's below with explicit constants; Q = law of G-uv, i.e. base beta' = (d-e_u-e_v, F+uv); law of G|A = Q(.|uw not in G')).
(a) t exact: t=(d_u-sigma_u)/(n-k), sigma_u=sum_{s in S\u, us not in F} p_us <= kb (exchangeability of W + degree sum). Same for Q: q=(d_u-1-sigma'_u)/(n-k).
    Lower bound t >= (D-2.12)/n.
(b) z <= P(uw, K>=d_v) <= 2 b lambda^{d_v}/d_v! (edges uw,vx_i,wx_i distinct: u is not a witness since uv not in G on B), and b/t <= 4.1, so
    z/t <= 8.2 lambda^{d_v}/d_v! <= 8.2 Zs D/n^2.
(c) E_Q K: by exchangeability E c_vw = (1/(n-k)) E sum_{y in W} codeg(v,y), and sum_{y!=v} codeg(v,y) = sum_{x in N(v)} (deg x - 1) = (d_v-1)(D-1) - sum_{x in N(v) cap S} a'_x;
    the S-part sum_{y in S\v} codeg <= (k-1) lambda in expectation, E|N(v) cap S| <= kb, Q(vw)=(d_v-1-sigma'_v)/(n-k). Result
    |E_Q K - D(d_v-1)/n| <= 1.01kD^2/n^2 + (3kb+k lambda)/(n-k) <= 3.74 k D^2/n^2 (D>=3).
    Removing the conditioning uw not in G': |E[K|A]-E_Q K| <= 1.05(kappa b + lambda b + b^2) <= 4.7 D^3/n^2 (kappa=E_Q K <= lambda+b; witnesses x,u: edges uw,vx,wx distinct).
    Hence |E[K|A] - D(d_v-1)/n| <= (3.74kD^2 + 4.7D^3)/n^2; divided by d_v(d_v-1) >= D^2/18 and times a_v<=2: <= (135k+170D)/n^2.
(d) R2: K<=d_v/2 part <= (2/d_v)(2.08 lambda^2)/(d_v(d_v-1)) <= 466 D/n^2; K>d_v/2 part <= 18*P(K>=m|A) <= 37.5 lambda^m/m! (m=floor(d_v/2)+1) <= 37.5 T D/n^2
    [P(.|A) <= 1.04 P(.) since Q(uw)<=b]. So a_v R2 <= (932+75T) D/n^2.
(e) J2: E f/d_v = Phi_v/(n d_v) + error: E[f|A]=sum_{s in F_v} Q(ws|uw out), Q(ws)=(d_s-sigma'_s)/(n-k), |Q(ws|uw out)-Q(ws)|<=2.1b^2; error <= (13.8k+18D)/n^2.
    E[fK/(d_v(d_v-K))|A] <= (2/d_v^2)*2.1 b(lambda+b)*... <= 85 D/n^2 + 4.2 T D/n^2 (tail).
(f) first run: the same computation with all O(1/n) terms put in the error gives p_us = d_u d_s/(nD)(1+eps_us), |eps_us| <= (3.7k+150)/n
    (|t n/d_u-1| <= 3.7k/n, |delta - a_v/d_v| <= 100/n, z/t <= 20/n); oriented so d_v>=2. Then sigma_u/d_u = S_u/(nD) + R_sigma, S_u = sum_{s in S\u, us not in F} d_s,
    |R_sigma| <= k(3.7k+150)/n^2.
(g) assembly: t n/d_u = 1 + k/n - S_u/(nD) + R_t with |R_t| <= (7k^2+153k)/n^2 + 8.5 Zs D/n^2; 1+delta(1-q) = (D/d_v)(1 + X/n + e3),
    X = [a_v D - Phi_v - a_v(d_u-1)]/D, |X|<=2, |e3| <= (153k + 1260D + 82.4 T D... )/n^2 (collect (c)-(e), q=(d_u-1)/n + O(2.21kD/n^2)).
    (1+l1)/(1+l2) = 1+l1-l2 + O(4.5(k+1)/n^2), and k - S_u/D - X = B/D by the identity S_u = kD - A - d_u - Phi_u (checked above for all roles).
    Sum of the error terms gives the stated theta (|B|/(nD) <= 0.01 so the (1+B/nD) factor costs <=1.011). QED
The coefficient bookkeeping is by hand, crude, and I did not re-derive it twice; treat the numbers as upper bounds that could be off by a small factor in either direction of rounding, though no step uses cancellation.

## 5. Product [P]
b_j (j=1..k) = D, 2D, 2D+2j-5 (3<=j<=k-1), 3D+2k-9; sum k(2D+k-4); prefactors prod = (D-1)^k/n^k exactly. Verified by hand for k=3 (b=D,2D,3D-3) and general j.
With beta_j=b_j/(nD) >= 0, Sigma = sum beta_j <= (2k+k^2/3)/n <= 0.02:  1+Sigma <= prod(1+beta_j) <= 1+Sigma+0.52 Sigma^2.
prod(1+theta_j) = 1+Theta, |Theta| <= 1.01 k theta_max. (n)_k/n^k = 1 - k(k-1)/(2n) + r', 0<=r'<=k^2(k-1)^2/(8n^2).
Multiplying out: |eps| <= [k^4/8 + 0.52k^2(2+k/3)^2 + 0.52k^3(2+k/3) + 1.1k(7.1k^2+327k+c_D D)]/n^2 <= (0.36k^4+9.6k^3+365k^2+1.4e4 kD)/n^2. And
k(2D+k-4)/D - k(k-1)/2 = f1. QED Theorem.

## 6. D=3,4 and the choice of roles [P]
Chain edges c_j=v_{j-1}v_j, orient (u,v)=(v_{j-1},v_j) for j<=k: v has d_v=D (fresh). For j=k: u=v_{k-1}, v=v_0 both degree D-1 >= 2. In the auxiliary p_us of (f), if d_u < 2 swap roles
(the other has d>=2: only u itself (d>=D-1>=2) appears in sigma_u). So d_v>=2 always for D>=3. For d_v=2 the tail K>d_v/2 is empty on A (K<=d_v-1=1) and z<=P(uw)P(K>=2|uw) = O(D^4/n^2): the case D<5 needs no separate Proposition.
Exact data (r67c_exact, sec 5 of r67c; re-run for k=3, D=3..5, n=16,24,32 here): n^2 eps stays 3.9..7.6, far below the bound above.

## 7. Still not rigorous / honest list
 - [N] T and Zs: SUPERSEDED, proved analytically in r74_tail_constants.md (same values). Original note: finite scan (n in {3000..10^6}, all D<=n/30), not a closed form. They are monotone decreasing in n for D>=5 and constant for D=3,4 by inspection, but I did not write that proof.
 - Constants in sec 4 are hand arithmetic; a sign or factor slip changes C only, not the O(kD/n^2) form, because every term is bounded by an explicit absolute value, but I did not have an independent check beyond the numerics (n^2 eps ~ 4..8 vs bound ~10^5).
 - Regime: D <= n/(10k) (not D = cn for fixed c independent of k). The final conclusion eps = O_k(D/n^2) holds for all D=o(n); for D>n/(10k) nothing is claimed.
 - Lemma A' proof is one paragraph; the combinatorial exclusion count is standard and I checked it by hand, no brute-force test of A' itself.
 - Quoted: nothing else (the fixed-D Proposition is no longer used).

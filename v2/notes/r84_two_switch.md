# r84: the corrected two-switch identity P(B)=P(A)rho+z, proved for ALL n (exact, no regime needed)
Script: `scripts/r84_two_switch.py` (python -I, Fractions, asserts, prints `r84 PASS`). main.tex untouched.
Labels: [P] proved here by a bijection; [C] exact brute force; [O] open / not covered.

## 1. Statement (the form used in sec 4(f) of thm:kcycle-r68) [P]
Base beta = (degrees d, forbidden set F): uniform law on simple graphs G with degrees d that avoid F. Let u,v,w be distinct, with
uv not in F and uw not in F. Write F_s = {y : sy in F}, N[v] = N(v) u {v}, and for G in beta
  K = |N(v) cap N(w)| + 1{vw in G},  f = |N(w) cap F_v|,  g = |N(v) cap F_w|,
  A = {uv in G, uw not in G},  B = {uw in G, uv not in G}.
**Identity.**  P(B) = P(A) rho + z,  with  rho = E[(d_w-K-f)/(d_v-K-g) | A]  (P(A)rho := 0 if P(A)=0),  z = P(B, K+g = d_v).
Used form: w in W (generic vertex, F_w = empty, so g = 0, d_w = D): rho = E[(D-K-f)/(d_v-K) | A] = 1 + E[(a_v-f)/(d_v-K)|A] with
a_v = D-d_v, and z = P(B, K=d_v). With F empty, d_w=D, d_v=D-1 it is r65's (D-K)/(D-1-K), plus the term z that r65 omitted.
The identity is an exact count identity on beta. It needs NO exchangeability, no regularity, no bound on D, n or k, and no d_v>=2;
the regime k>=3, 3<=D<=n/(10k), n>=100k^2+1000k only enters when the terms are bounded (r82). In the chain, u,v in S, uv not in F,
w in W (r82 sec 1), so the hypotheses hold at every use.

## 2. Proof [P]
Let X_A = {(G,x): G in A, x in N(w) \ (N[v] u F_v)} and X_B = {(G',x): G' in B, x in N(v) \ (N[w] u F_w)}.
**Map** phi(G,x) = (G',x), G' = G - uv - wx + uw + vx.
(i) Well defined. x is not v (v in N[v]) and not u (u in N(v)), and x is not w, so u,v,w,x are distinct. Removed edges uv, wx are in G.
Added edges: uw is absent (G in A), vx is absent (x not in N(v)). Neither is in F: uw not in F by hypothesis, vx not in F as x not in F_v.
Degrees are unchanged (each of u,v,w,x loses one edge and gains one). So G' is in beta, uw in G', uv not in G': G' in B.
x in N_{G'}(v). x not in N_{G'}[w] because wx was removed and x not equal w. x not in F_w because wx in G and G avoids F. So (G',x) in X_B.
(ii) Inverse. For (G',x) in X_B put G = G' + uv + wx - uw - vx. Here uv is absent in G' (B) and not in F; wx is absent in G'
(x not in N_{G'}[w]) and not in F (x not in F_w); uw, vx are present in G'. Degrees are unchanged, G avoids F (vx removed, additions allowed), uv in G,
uw not in G: G in A. x in N_G(w), x not in N_G[v] (vx removed; x not v, x not u since uv is absent in G'), x not in F_v (vx in G' avoids F).
So (G,x) in X_A and the two maps are mutually inverse: phi is a bijection X_A -> X_B.
(iii) phi preserves (K,f,g) of the first coordinate. N_{G'}(v) = N(v) - u + x, N_{G'}(w) = N(w) - x + u. Take y outside {u,x}: membership of y in N(v), N(w)
is unchanged. u is a common neighbour in neither graph (G: uw absent; G': uv absent). x is a common neighbour in neither (G: vx absent; G': wx absent).
1{vw} is unchanged since the changed pairs are uv, wx, uw, vx and none is vw. So |N(v) cap N(w)| and K are equal. f = |N(w) cap F_v|: the swap
x -> u in N(w) does not change it since neither u (uv not in F) nor x (not in F_v) is in F_v. Likewise g = |N(v) cap F_w|: u not in F_w (uw not in F), x not in F_w.
(iv) Fibre sizes. For G in A: |N(w) cap N[v]| = K, and N(w) cap F_v is disjoint from N[v] (v not in F_v; F_v cap N(v) is empty because G avoids F). So the number
of x with (G,x) in X_A is d_w - K - f. For G' in B: N(v) cap N[w] has size K and N(v) cap F_w has size g, disjoint. So the number of y is d_v - K - g.
Also on A, u in N(v) is not in N[w] and not in F_w, hence K+g <= d_v-1 and the denominator is >= 1.
(v) Count. phi maps the pairs over A with (K,f,g) = (k,j,l) bijectively onto the pairs over B with the same (k,j,l). Hence for every (k,j,l):
  #A_{kjl} (d_w-k-j) = #B_{kjl} (d_v-k-l).
For k+l < d_v divide: P(B_{kjl}) = P(A_{kjl}) (d_w-k-j)/(d_v-k-l). For k+l = d_v, P(A_{kjl}) = 0 by (iv). Summing over all (k,j,l):
  P(B, K+g < d_v) = P(A) rho,  and  P(B) = P(B, K+g<d_v) + P(B, K+g=d_v) = P(A) rho + z.  QED
(The case K+g = d_v on B is exactly the one with no preimage: that is z. r65 argued K <= D-2 only on A.)
Both sides count graphs, so one may use any normalisation: the identity is about the uniform law on beta.

## 3. Conditioned laws [P]
- law(G|A). rho is already a conditional expectation under law(G|A); the identity is an identity on beta, and r82 sec 4 bounds E[.|A]
  through Q. Nothing about A needs to be re-proved. No boundary term other than z appears.
- Q = uniform on beta' = (d-e_u-e_v, F+uv) (r82 Lemma B). The identity holds on beta' for any triple u',v',w' with u'v', u'w' not in F+uv, because
  beta' is a base. In particular it holds with the same F-hypothesis w in W (F_w still empty). If uv in F' is relevant for the triple (u' = u or
  v' = v), the hypothesis uv' not in F' fails and the identity is not claimed. r68 does not apply it there (it applies it on beta only).
- law(G|A) as a base: G-uv for G in A is uniform on (d-e_u-e_v, F+uv+uw) (Lemma B twice), so the identity holds there for triples with u'v',u'w' not in F.
  Here F_w is not empty (it contains u): this is why the general form with g is stated. The (K,f,g) form was checked on exactly these bases.
[C] script: identity, bijection and fibre counts on bases beta, Q = (d-e_u-e_v, F+uv) and (d-e_u-e_v, F+uv+uw).

## 4. Brute-force [C]
`scripts/r84_two_switch.py` (about 8 s): 8 degree sequences, n=6,7,8 (regular D=2,3,4; near-regular; non-regular [3,3,2,2,4,3,1,2], [3,3,3,3,2,2,2]),
F empty, plus two random forbidden sets each for n<=7, plus the bases Q=(d-e_u-e_v,F+uv) and (d-e_u-e_v,F+uv+uw) for the 3-/4-regular n=6 bases.
n<=7 is exhaustive over triples; n=8 uses 3 random triples per base. 30313 (base,triple) checks pass. Each one builds phi explicitly and asserts: phi lands
in B, preserves (K,f,g), is injective, its image is exactly X_B, both fibre counts, and |B| = sum_A (d_w-K-f)/(d_v-K-g) + z in exact Fractions.
It also asserts that z>0, f>0 and "identity without z fails" each occur (8792 / 8382 / 8792 times). Not run: all n=8 triples and n=7 conditioned bases;
longer versions of this script were silently killed after ~10 s by the environment (no traceback, exit 1), so the script was shortened. The proof of sec 2 does not rely on these.

## 5. Verdict
- PROVED for all n, all bases (d,F), all u,v,w as above: P(B) = P(A) rho + z, z = P(B, K+g=d_v) (g=0 for generic w). No boundary term beyond z, none needed on Q / law(G|A).
- r65's P(B)=P(A)rho is false exactly by z; the sec 4(f) form P(B)-z = P(A)rho with the f-term (r67c/r68 sec 3) is correct as stated.
- NOT done here [O]: the bounds on z, E[K|A], R2, J2 (r82 sec 4 for z and moments; r77 for the rest) and the later sec 4(f) algebra (r85).

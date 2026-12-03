# r92: (Z_R) -- NOT proved; reduced to the disjointness conditioning

Scripts: `scripts/r90b_zeros.py` (fixed, all asserts pass), `scripts/r92_perH.py`. main.tex untouched.
Labels: PROVED / NUMERICS / OPEN. (Z_R) itself is OPEN.

## 1. r90b_zeros.py checked
The interrupted script failed only on a float overflow/underflow in `closes(m)` (2.0**(1-m), exp(m/4) for m>~1000). Rewritten in
logs; now passes: q_k identity exact (m<30), e_m zero-free on |z|<=m/4, zeros of R_H(w)=sum nu_k(H)w^k/(m)_k have
|w|d/m >= 0.394 on 60 random H (claim 1/16), closing inequality for all m in [5,20000]. These are NUMERICS for the
"Theorem A" idea; no written proof existed, so I did NOT verify the proof (Szego composition with e_m, then averaging over
S~Beta in q_k=E(2S)^{-k}/(m)_k). Status of Theorem A: unrefereed sketch + checks.
What Theorem A would give if right: for ONE uniform PM M and ANY graph H of max degree d, E_M (1+u)^{|H cap M|} has no zero
for |u| <~ c m/d. It covers L=1 and F2 = single PM against a fixed L-regular F1. For F2 = union of L INDEPENDENT PMs (no
disjointness) and fixed F1=H it gives g_H(x)^L zero-free on |x-1|<=c n/L, uniformly in H.

## 2. Why this does not give (Z_R) (the real barriers) -- precise
(a) Disjointness conditioning. nu_L = independent M_1..M_L conditioned on D = {pairwise disjoint} = prod_{i<j} 0^{|M_i cap M_j|}.
So f(x) = E_indep[ x^{T} prod_{same side} 0^{|M_a cap M_b|} ] / P(D)^2: a multivariable overlap polynomial Z(y_ab) at
y_cross = x, y_same = 0. y_same = 0 is at distance 1 from the base point y=1, so no perturbation/Asano-contraction argument
around y=1 reaches it; the same-side weights 0^{...} are exactly the non-small part. P(D)=e^{-Theta(L^2)}.
(b) Averaging over F1. Even if every g_H(x) (F2~nu_L, H fixed) were zero-free on |x-1|<=R, f = E_H g_H is not: g_H(1+u) has phase
~ u kappa_1 with kappa_1 ~ L/2 independent of H but H-dependent corrections from kappa_2(H) u^2 etc.; a sector bound uniform in H
at |u| ~ eps n/L needs the H-dependence of log g_H controlled to o(1), i.e. the cumulant bounds one wants to prove (circular).
(c) The L=1 mechanism (Gaussian trick E(g^2+w)^m) has no analogue: p(S) for S in H is not a product of per-edge factors for
L>=2 (r9w2 sec 4); r47/r49/r51 dead ends (different polynomial P_H) not retried.

## 3. NUMERICS (new)
- L=2 exact for n<=36 (closed-form EGF, r90b part B, kappa1/kappa2 cross-checked): nearest zero of f(1+u):
  rho/n = .223,.219,.200,.198,.193,.193,.189,.190,.188,.188,.187,.187,.186,.186,.186 (n=6..36), zero is on/near the negative real
  axis (arg ~ +-pi). So rho L/n ~ 0.37 and still decreasing slowly, flattening ~0.185 n: consistent with rho = Theta(n/L), no O(L) barrier at L=2.
- Per-F1 radius (route 3), exact nu_L, 60 random distinct H: (n,L)=(8,2): min rho_H = 1.441, median 1.818 (averaged f: 1.754);
  (10,2): min 1.780, median 2.323 (avg 2.004); L=1: single value (2.753; 3.219) = averaged. So per-H zero radius is
  not smaller than the averaged one by more than ~20% on these tiny cases: supports "route 3 is true", not a proof.
- Kappa3 for L=2 decays ~ 1/n^2 (0.0102 at n=36), matching 5L^4/n^2 scale only asymptotically.

## 4. Sharpest open statement
(Z_R) follows from either of:
 (S1) [conditioning] For each fixed 2-regular-or-L-regular H, G_H(x)=E_{M_1..M_L indep} x^{sum|H cap M_i|} prod_{i<j}0^{|M_i cap M_j|}
      has no zero in |x-1|<=R=omega(L+(L^2 log n)^{1/3}) AND arg G_H(1+u)-L kappa_1 Im u varies by <pi/2 over H (sector bound); or
 (S2) the same for G(x)=E_H G_H(x) directly, via a representation as Z(y) with y_same=0 and a zero-free polydisc argument
      (Barvinok-type) that must tolerate the weight 0 on same-side pairs -- the missing idea.
Independent-matchings model (drop D): Theorem A would give zero-freeness of g_H^L at radius c n/L, but f=E_H g_H^L still needs (b).

## 5. r92b: Kotecky-Preiss and Barvinok routes (script `scripts/r92b_kp.py`, ~10 min; all asserts pass)

**PROVED (Mayer representation).** Since F,H are independent, expanding (1+u)^{|F cap H|} = prod_{e}(1+u 1[e in F]1[e in H]) gives
  f(1+u) = sum_{S subset E(K_n)} u^{|S|} p(S)^2,   p(S) = P_{nu_L}(S subset F).
Same-side disjointness is now inside p(S) (p(S)=0 unless S has max degree <= L), so the weight 0 is absorbed, not perturbed.
Checked exactly (Fractions) against direct enumeration at (n,L) = (6,1),(6,2),(8,1),(8,2),(8,3).
For L=1: p(S) = (n-2k-1)!!/(n-1)!! for a matching S, so f(1+u) = sum_k u^k m_k(K_n) [(n-2k-1)!!/(n-1)!!]^2 (asserted n=6,8).

**PROVED (the KP scale is n/L^2, not n/L).** p(e) = L/(n-1) exactly, so the single-edge activity summed over the edges at a
vertex is |u| L^2/(n-1) (script confirms exactly). Any KP/Dobrushin condition therefore needs |u| <= eps n/L^2.
The proposed "|u|L/n per shared edge" is per edge of a fixed H. There are L such edges per vertex, which gives L^2/n again.
Radius eps n/L^2 is still sufficient iff n/L^2 >> L + (L^2 log n)^{1/3}, i.e. **only for L = o(n^{1/3})**.
Exact zeros (NUMERICS): rho_u L/n ~ 0.43-0.45 for L=2,3 at n<=8, and rho_u L^2/n grows with L (0.88, 1.28). So the true
radius looks like n/L and KP loses a factor L. For L=1 (closed form), rho_u/n = 0.322, 0.302, 0.290, 0.284 at n=10,20,40,80.

**OPEN (why KP does not close).** p(S) is not a product over the components of S. Two vertex-disjoint edges already
interact: p(e,f)/(p(e)p(f)) - 1 = +0.40, +0.17, +0.089 at n=8, L=1,2,3 (L=1: exactly 2/(n-3)). This is a soft pair
interaction between ALL pairs of polymers, not a hard-core one, plus genuine k-body terms (L=1: log prod_j n/(n-1-2j)).
Plain KP does not apply. A soft-core/many-body cluster expansion (Fernandez-Procacci type) would close at |u| <= eps n/L^2,
given the following:
  (Lemma K, OPEN) for |S| = k <= k0 with max degree <= L, log[p(S)/prod_e p(e)] = sum_{T subset S, |T|>=2} Phi_T, where
  Phi_T = 0 unless T is "touching or short-range", and |Phi_T| <= (C L/n)^{|T|-1} after summation over T containing a given edge.
Pair activity check: sum over all edges of |u| p(e)^2 * C/n = O(|u| L^2/n). This is the same order as the hard-core
part, so Lemma K at that strength suffices. For L=1 Lemma K holds (explicit product), so **f is zero-free for |u| <= eps n
when L=1** follows from the closed form. I have not written the soft-core expansion in full, so this stays a sketch.
For L>=2, Lemma K is a statement about P(S subset F) for FIXED finite S under nu_L. That is local, unlike (S1)/(S2), and should be
reachable by r62/r67c-style switching (edge marginals conditioned on forced edges, relative error O(kL/n)). That is the
recommended next step.

**Barvinok (NUMERICS + OPEN).** The one-edge ratio f_H(1+u)/f_{H-e}(1+u) at |u| = 0.5 n/L^2 has |arg| <= 0.30 rad (n=8,L=2)
and <= 0.19 rad (n=8,L=3) over 20 H, all edges, and 49 angles. Small n only. The induction step needs
P(e in F | S subset F, T cap F = empty)/P(e in F) in 1 + O(L/n) uniformly in forced/forbidden sets of size <= k0. That is the
2-body form of Lemma K, so both routes reduce to the same lemma.

**Verdict.** Neither (S1) nor (S2) is proved. Both routes reduce (Z_R) to Lemma K, a local correlation-decay statement for
nu_L, at radius eps n/L^2. That radius is a full win only for L = o(n^{1/3}). For larger L a different idea is needed: the numerics
say the true radius is ~ n/L.

## 6. r92c: (Z_R) PROVED for L = o((log n)^{1/4}); L=1 at radius n/10; Lemma K corrected; how to recover the factor L
Script: `scripts/r92c_sigma.py` (`python -I`, all asserts pass, ~10 s). main.tex untouched.
Notation: m = nL/2, κ1 = E T = m²/C(n,2) = nL²/(2(n−1)) ∈ [L²/2, L²], Q_k = κ1^k/k!, y = L/n, (n)_v falling factorial.

### 6.1 σ-relabelling (PROVED, one line)
ν_L is S_n-invariant, so for σ uniform and independent of (F,H) ~ ν_L⊗ν_L, (σF, H) has the law of (F, H). Hence
  T =d |σF ∩ H|,   E[C(T,k) | F,H] = Σ_{S'⊂F, |S'|=k} P(σS' ⊂ H) = Σ_{S'⊂F,|S'|=k} inj(S',H)/(n)_{v(S')},
where inj(S',H) counts injective maps V(S') → [n] sending S'-edges to H-edges. **Everything below holds for every fixed
pair of L-regular graphs (F,H); ν_L enters only through the averaging and through r90 Lemma P (tail k > K).** So the
same-side disjointness conditioning (r92 §2(a)) and the averaging over F1 (§2(b)) both disappear. Since the bounds do not
depend on (F,H), no sector or phase control is needed.

### 6.2 Two-sided factorial-moment bounds, uniform in (F,H) (PROVED)
**Lemma M.** Let F,H be L-regular on [n], σ uniform, T_σ = |σF∩H|. If 8k ≤ n and θ_k := eL²(1+2k/L²)^{L/2}/n ≤ 1/2, then
  Q_k e^{−8k²/n} ≤ E_σ C(T_σ,k) ≤ Q_k e^{η_k},   η_k := 4k²/n + 2e²L⁴(1+2k/L²)^{3L/2}/n.
*Lower.* Keep only matchings S': E_σC ≥ M_k := m_k(F)m_k(H)2^k k!/(n)_{2k}. Each chosen edge blocks ≤ 2L−1 edges, so
k! m_k(G) ≥ Π_{j<k}(m − j(2L−1)). Thus M_k/Q_k ≥ Π_j(1 − j(2L−1)/m)² · Π_j n(n−1)/((n−2j)(n−2j−1)) ≥ exp(−4k(k−1)(2L−1)/(nL))
≥ e^{−8k²/n}, using log(1−x) ≥ −2x (x ≤ 1/2, which needs 4k/n ≤ 1/2).
*Upper.* (i) inj(S',H) ≤ n^c L^{v−c} (c components, v vertices: root of a spanning tree of each component ≤ n choices,
every later vertex ≤ L choices). (ii) (n)_v ≥ n^v e^{−v²/n} ≥ n^v e^{−4k²/n} (v ≤ 2k ≤ n/2). So P(σS'⊂H) ≤ e^{4k²/n} y^{rank(S')},
rank = v − c. (iii) Split S' = A ∪ B, where A is the a single-edge components and B the rest (b = k−a edges, all components ≥ 2 edges).
Dropping the disjointness of A from B: E_σC ≤ e^{4k²/n} Σ_b C(m,k−b) y^{k−b} β_b, β_b := Σ_{B⊂F,|B|=b, comps ≥2 edges} y^{rank B}.
With C(m,a)y^a ≤ (my)^a/a!, my = L²/2 ≤ κ1 and k!/(k−b)! ≤ k^b: E_σC/Q_k ≤ e^{4k²/n} Σ_b β_b x^b at x = 2k/L².
(iv) Σ_b β_b x^b ≤ exp Γ(x) coefficientwise, Γ(x) := Σ_{C⊂F connected, |C|≥2} x^{|C|} y^{v(C)−1}. Count C through its vertex set U
(connected, |U| = v ≥ 3; at most n(eL)^{v−1} such U) and an edge subset of F[U] (≤ Lv/2 edges):
Γ(x) ≤ Σ_{v≥3} n(eLy)^{v−1}(1+x)^{Lv/2} = n(1+x)^{L/2} Σ_{v≥3} θ^{v−1} ≤ 2e²L⁴(1+x)^{3L/2}/n when θ ≤ 1/2.   ∎
Checked exactly (n=8, L=2,3, 3 random (F,H) from ν_L, all 8! permutations): M_k ≤ E_σC ≤ Σ_{S'} n^c L^{v−c}/(n)_v for every k,
and the closed-form lower product. Lemma M has no relative error O(L/n) per edge. All relative errors are O(k²/n) and
O(L⁴(k/L²)^{3L/2}/n), uniform in (F,H).

### 6.3 Theorem Z_log: (Z_R) with R ~ log n / L² (PROVED)
**Theorem.** Let R > 0, λ = Rκ1, a = eRL²/2, Λ_D = (L(L+1)/2)log n + L(L−1) (r90 Lemma P), and
K = ⌈max(e²a, Λ_D + λ + log 8)⌉. If 8K ≤ n, θ_K ≤ 1/2 and (e^{η_K} − 1 + 8K²/n)·e^{2λ} < 1/2, then f(x) = E x^T has no zero
in |x−1| ≤ R.
*Proof.* f(1+u) − e^{uκ1} = Σ_{k≤K} u^k(E C(T,k) − Q_k) + Σ_{k>K} u^k(E C(T,k) − Q_k). Average Lemma M over (F,H) and use
δ_k := e^{η_k} − 1 + 8k²/n, which is increasing in k. The first sum is then ≤ δ_K Σ_k (Rκ1)^k/k! ≤ δ_K e^{λ}. For the second, Lemma P gives
E C(T,k) ≤ e^{Λ_D} a^k/k! (after the factor R^k), and Q_k R^k ≤ a^k/k! (κ1 ≤ eL²/2). Since K+1 ≥ e²a, Σ_{k>K} a^k/k! ≤ 2e^{−(K+1)}. So the
second sum is ≤ 4e^{Λ_D−K−1} ≤ e^{−λ}/2. As |e^{uκ1}| ≥ e^{−λ}, |f(1+u)| ≥ e^{−λ}(1 − δ_K e^{2λ} − 1/2) > 0.   ∎
**Asymptotics.** K = O(L² log n), so δ_K = n^{−1}·exp(O(L log(L log n))). Choosing λ = ½ log(1/(2δ_K)) gives
  R = (1 − o(1)) log n / L²   whenever L log log n = o(log n).
Script (exact conditions, bisection on R): R·L²/log n = 0.68, 0.92, 0.99, 0.999 for L=1 at n = 1e20, 1e100, 1e1000,
1e10000; L=3: 0.42, 0.85, 0.98, 0.998.
**Corollary (gap 4, PROVED).** R = ω(L + (L² log n)^{1/3}) ⟺ L = o((log n)^{1/4}). On that range, r90 §3 gives for every k
|κ_k| ≤ k!(eRL² + 2Λ_D)/R^k and |R_tail(y)| ≤ [eL²(y−1)³/R² + 2Λ_D(y−1)³/R³]/(1 − (y−1)/R) = O((y−1)³ L⁸/(log n)²) = o(1).
So **gap 4 is closed for L = o((log n)^{1/4})**, including every fixed L. With r94 (m=0 reference), this closes (R2*) on that range
modulo the r41 §2 link, assuming gaps 1–3 hold there. They are stated for larger ranges; I did not re-verify them.
Honest size: this is an asymptotic statement. The r90 tail bound at y−1 = 1 is 0.006 for L=1, n=1e20, but 0.015 for L=2 only at
n=1e100, and 0.34 for L=3 at n=1e100. Why the radius stops at log n/L²: any additive comparison with e^{uκ1} loses e^{2Rκ1},
so Rκ1 ≤ ½ log n is the limit of this method. It is not a property of f, whose numerical radius is ~0.4 n/L.

### 6.4 L = 1: zero-free on |u| ≤ n/10 (PROVED)
f(1+u) = Σ_k u^k EC(T,k) with EC(T,k) = C(n/2,k)²2^k k!/(n)_{2k} = E[Λ^k]/k!, Λ = 1/(2S), S ~ Beta(a, ½), a = (n+1)/2 (r90 §4;
E S^{−k} = Π_{i<k}(n−2i)/(n−2i−1), finite for k ≤ n/2). Hence **f(1+u) = E[e_m(uΛ)]**, m = n/2, e_m the truncated exponential.
Let G = {Λ ≤ 1} = {S ≥ ½}, Δ = Λ − ½ ≤ 1−S on G, and 1/B(a,½) ≤ √(a/π) (Wendel). For |u| ≤ c n with c = 1/10:
- E[e^{uΛ};G] = e^{u/2}E[e^{uΔ};G], and |E[e^{uΔ};G] − P(G)| ≤ |u|E[Δe^{|u|Δ};G] ≤ |u|B^{−1}∫_0^∞ t^{1/2}e^{−(a−1−|u|)t}dt
  ≤ E1 := |u|√a/(2(a−1−|u|)^{3/2}) (→ 0.140); P(G^c) ≤ 2^{−a}.
- On G, |e_m(uΛ) − e^{uΛ}| ≤ E2 := |u|^{m+1}e^{|u|}/(m+1)! (≈ e^{−0.205n}).
- |E[e_m(uΛ);G^c]| ≤ e^{|u|} max_k E[Λ^k;S<½] ≤ E3 := 1.6√a 2^{−a}e^{|u|} (≈ e^{−0.247n}), using a − k ≥ ½.
So |f(1+u)| ≥ e^{−cn/2}(1 − 2^{−a} − E1) − E2 − E3 > 0. The script checks this for every even n in [6, 20000]. For n > 20000,
E1 < 0.15 and E2, E3 ≤ e^{−0.15n}·e^{−cn/2}. n=4 is checked by exact roots (ρ/n = 0.433). **f has no zero in |x−1| ≤ n/10 for all
even n ≥ 4.** The true radius is ~0.28n (r92b), and c = 1/10 is the limit of the crude E2 bound. Theorem Z_log is not needed for L=1.
This Beta mixture is the "cluster expansion" for L=1: the mean-field k-body terms are exactly the moments of Λ.

### 6.5 Lemma K and the general-L cluster expansion (OPEN; Lemma K as stated in §5 is FALSE)
- **Correction.** For L = 2, F = M1 ∪ M2 is a disjoint union of even cycles, so p(triangle) = 0 although the triangle has max
  degree 2 ≤ L. In general p(S) = 0 for every S with no L-edge-colouring extending to F (odd cycles at L=2, class-2 subcubic
  graphs at L=3, …). log p(S) is then −∞ and §5's "log[p(S)/Πp(e)] = ΣΦ_T, |Φ_T| ≤ (CL/n)^{|T|−1}" fails. The usable form is
  |e^{2Φ_T} − 1| ≤ … with Mayer factor −1 on such T. These hard-core T are harmless in the activity sums (a triangle costs
  ~|u|³(L/n)⁶ n³), but the lemma must be restated.
- I did **not** prove Lemma K (in either form) by switching, and I did **not** write the soft-core cluster expansion for general L.
  §6.3 replaces it on L = o((log n)^{1/4}). The range L = o(n^{1/3}) at radius ε n/L² stays OPEN.

### 6.6 How to recover the factor L (SKETCH + NUMERICS; this is the route to radius ~ n/L)
§5's n/L² comes from treating adjacent edges as hard-core-incompatible polymers. The true adjacency interaction is soft.
Given e at x, the other edges at x have relative probability (L−1)/L, so the Mayer factor for an adjacent pair is
≈ −2/L (squared for F and H), not −1. The per-vertex sum is then |u|(L/n)²·2n·(2/L) = 4|u|L/n, which gives radius ~ n/(4L). For j edges at a vertex the
Ursell factor is ~ (j−1)!/L^{j−1}, so the series is Σ_j L(|u|L/n)^j/j, again radius n/L. This matches all exact data (ρL/n ≈ 0.4).
Concretely, the configuration-model factorisation p_CM(S) = Π_v (L)_{d_v(S)} · (nL−2k−1)!!/(nL−1)!! suggests the split
f ≈ Σ_S u^{|S|} c_k² Π_v ((L)_{d_v})². Here c_k² is a mean-field k-only factor, to be handled by a Beta mixture as in §6.4.
- **PROVED:** the vertex key polynomials Σ_k C(n−1,k)((L)_k)² x^k are real-rooted. Start from (1+x)^L. The sequence {(L)_k} is a
  multiplier on degree ≤ L (reverse the polynomial, apply {1/j!}, reverse again). Then apply Schur–Malo with (1+x)^{n−1}. Checked
  numerically at n = 8, 50, 400; L = 2, 3, 5, 8.
- **NUMERICS:** the vertex part g(u) = Σ_{S⊂E(K_n), Δ(S)≤L} u^{|S|}Π_v((L)_{d_v})² is real-rooted with all zeros negative (n = 6, 7;
  L = 2, 3; exact coefficients, mpmath). Its nearest zero, rescaled by (nL)², is at ρL/n = 0.32, 0.25, 0.30, 0.24. With the c_k² factor,
  the nearest zero moves off the axis (arg ≈ ±2.7–2.9) to ρL/n ≈ 0.44–0.51. At (6,2) this matches exact f (0.45 vs 0.51).
- **OPEN (the program for n/L):** (1) a Heilmann–Lieb/Wagner theorem for degree-constrained subgraph polynomials with real-rooted
  key polynomials. I have not checked whether Wagner's theorem covers key polynomials of degree L > 2. It should give stability of g,
  plus a quantitative bound on its smallest root (Laguerre heuristic ~ n/(4L)). (2) The Beta mixture for c_k². (3) Lemma K′:
  p(S) = p_CM(S)·ρ(S) with ρ(S) a sum of local terms O(·/n) plus the hard-core exclusions of 6.5, proved by switching.
  (4) A perturbation of the stable main part by ρ. Step (3) is where r62/r67c switching enters. Steps (1)+(2) alone would already
  explain the observed near-negative-axis zeros at distance ~0.25–0.5 n/L.

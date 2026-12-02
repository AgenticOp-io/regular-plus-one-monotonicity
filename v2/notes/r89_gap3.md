# r89: (R2*) gap 3 -- error propagation through the r36 backward recursion

Script: `scripts/r89_gap3.py` (`python -I`, all asserts pass, ~6 s). Nothing edits main.tex.
Labels: **PROVED** = complete hand proof here (elementary, hand constants, not refereed); **CHECKED** = exact Fraction
brute force / identity check; **NUMERICS** = 60-digit Decimal runs; **ASSUMED** = input that is not proved here.

## Verdict
- Gap 3 as an error-propagation statement is **PROVED**. Change every slope γ_k by at most δ on the relevant interval and the
  recursion output Σ_j g_j(y_j) moves by at most F·y_max·δ·L(L-1)/2·e^{y_max L/(n-1)}, with F ≤ κ̂·L/2·(1+O(n^{-1/2}))
  (Theorem G3). So the propagated error is **L³δ-type**: it has no extra power of L, and r45's L⁶/n² came from a unit slip (r46 §1).
- Second-order versus leading slope: δ ≤ q2·L·B(x) = O(L/n²) for **every** overlap configuration (not only the uniform mean
  profile r46 used). The recursion error is therefore ≤ C(x)L⁴/n², with C(2)=4.04 in general and 1.35 for the uniform
  profile. Over all x∈[1/2,3], C_* = 98.3. Regime: n ≥ 4·10⁴, L ≤ √n/2. **PROVED.** The claim O(L⁴/n²) is **true** and
  sharp in order. At x=2 the exact leading constant is 1/6 (r46's proxy gives 1/12); this is NUMERICS plus a one-line
  asymptotic derivation (§5). It is o(1) exactly for L=o(√n).
- Second-order γ is **not** an input of gap 3. The exposure identity (§1) is exact for every deterministic slope family. What
  any choice of γ needs is that the linearisation remainders ε_j it leaves behind are controlled, and that is
  Hypothesis R plus gap 2 (r87/r88), **NOT proved here**. §4 makes the hand-off precise.

## 0. Model
This is r87's sequential model. Fix F (max degree ≤ L) on n vertices. For i=1..L let M_i be a uniform perfect matching of
K_n − U_i, where U_i = M_1∪…∪M_{i-1} is (i−1)-regular. Put X_i=|M_i∩F|, T=ΣX_i, m_j=|F∩U_j|=Σ_{i<j}X_i, and
G_j(y;U) = ln E_U[y^{|M∩F|}]. The link from (R2*) to this model is r41 §2 / r36 §3; it is not re-derived (same caveat as r87).
Regime **R**: n ≥ n0 = 40000, 2 ≤ L ≤ √n/2, x ∈ [1/2,3], η = 1/100, I = [x e^{-η}, x e^{η}], y_max = x e^η.

## 1. Exact exposure identity (PROVED; CHECKED)
Pick any deterministic functions g_j, γ_j on I. Set y_L = x and y_j = x·exp(Σ_{k>j} γ_k(y_k)), and **define**
ε_j := G_j(y_j;U_j) − g_j(y_j) − γ_j(y_j) m_j (random). Let Q be the sequential tilted law, in which step i draws M_i with
weight y_i^{X_i}. Then

  ln E[x^T] = Σ_j g_j(y_j) + ln E_Q[exp Σ_j ε_j].

*Proof.* dQ/dP = Π_i y_i^{X_i} e^{-G_i(y_i;U_i)}, so E_P[x^T] = E_Q[Π_i (x/y_i)^{X_i} e^{G_i}]. Since ln(x/y_i) = −Σ_{k>i}γ_k,
we get Σ_i X_i ln(x/y_i) = −Σ_k γ_k m_k. This cancels the γ_k m_k inside G_k. ∎
CHECKED: exact Fraction brute force, n=8, three sequential PMs, arbitrary rational e^{γ_k} and e^{g_j} (P1).
So the backward recursion carries no hidden approximation. The whole "error" of a slope choice lives in the ε_j, i.e. in R,
which r87 handles given Hypothesis R.

## 2. Lemma P (propagation, PROVED)
Take two slope families. The reference γ_k is Λ-Lipschitz on I; the perturbed one is γ̃_k = γ_k + δ_k with |δ_k| ≤ δ on I.
Suppose sup_I |γ_k|, |γ̃_k| ≤ g and (L−1)g ≤ η. Let g_j be F-Lipschitz on I. Then:
(a) both recursions stay in I (backward induction: |ln y_j − ln x| ≤ (L−1)g ≤ η);
(b) d_j := |ln ỹ_j − ln y_j| ≤ δ((1+c)^{L-j} − 1)/c ≤ (L−j)δ(1+c)^{L-j-1}, with c = Λ y_max;
(c) |Σ_j g_j(ỹ_j) − Σ_j g_j(y_j)| ≤ F·y_max·δ·L(L−1)/2·(1+c)^{L-2}.
*Proof.* d_j ≤ Σ_{k>j}(|γ_k(ỹ_k) − γ_k(y_k)| + δ) ≤ Σ_{k>j}(c d_k + δ), because |e^ũ − e^u| ≤ y_max|ũ − u| on I. The
comparison sequence b_j = (1+c)b_{j+1} + δ, b_L = 0, dominates d_j by backward strong induction (the right side is monotone),
which gives (b). For (c), |g_j(ỹ_j) − g_j(y_j)| ≤ F y_max d_j; summing, Σ_{i<L} i(1+c)^{i-1} ≤ (1+c)^{L-2} L(L−1)/2. ∎
The bound is attained to leading order by a coherent constant perturbation: the "coherent" column in P5 gives ≈ L⁴/(2n²) at
x=2, against a bound of 1.35 L⁴/n². So no cancellation is available in general, and none is needed.

## 3. Inputs of Lemma P in regime R
**(i) Reference slope.** γ⁰_k(y) = −(y−1)/(n−1) (r36 §3), with Λ = 1/(n−1).
**(ii) Lipschitz constant of g_j: PROVED by switching under tilt.** g_j(y) = G_j(y;U^ref) for any reference U^ref of max degree
≤ L−1, so g_j' = E_y[X]/y. Use the switching map M ∋ uv ↦ M − uv − xy + ux + vy of r87 L1, which is injective given uv. It changes
the weight y^{|M∩F|} by a factor in [κ^{-1}, κ], where κ = max(y,1/y)², and so P_y(uv∈M) ≤ κ/(n−2−4L′). Hence
F ≤ κ̂·nL/(2(n−4L+2)) ≤ κ̂·(L/2)·n/(n−2√n+2), with κ̂ = sup_I max(y, y^{-3}).
CHECKED: 2280 instances at n=8,10, y ∈ {1/2,2,3}, max ratio 0.51 (P2). This bound holds for the TRUE g_j, not a model.
**(iii) Slope error of the second-order model: PROVED algebra; CHECKED.** Write Φ for r36 §2's second-order ln Z, with F
L-regular, U (j−1)-regular, per-vertex overlap o_v ∈ [0, min(L, j−1)], a = y−1, s_v = a(L−o_v) − (j−1),
q1 = 1/(n−1), q2 = 1/((n−1)(n−3)).
- W1 = Σ_v s_v/2. In the uniform case Φ = ns/(2(n−1)) − n(n−2)s²/(4(n−1)²(n−3)) + n(a²(L−o)+j−1)/(4(n−1)(n−3)), which matches
  r46's lnZ exactly.
- r46's slope is exact: γ^(2) = −a q1 + q2(a s (n−2)/(n−1) − a²/2). So |γ^(2) − γ⁰| ≤ δ_unif = q2(AσL + A²/2).
- General overlap set: moving one F-edge vw into U changes Φ by −a q1 + a q2[(s_v − s̄) + (s_w − s̄) + s̄(n−2)/(n−1)]
  + q2 a²(1/(n−1) − 3/2), where s̄ = 2W1/n. So every unit increment, and hence the effective slope (Φ(o) − Φ(0))/m along
  any path, is within
  **δ_gen = q2[A L(σ+2A) + 3A²/2]** of γ⁰, with A = sup_I|a| and σ = sup_I max(1, a, 1−a).
  CHECKED: 480 exact identities and 10198 random increments, max ratio 0.505 (P3).
**(iv) Regime check.** (L−1)·sup|γ̃| ≤ A√n/(2(n−1)) + (n²q2)B/(4n) ≤ 0.00517 ≤ η at x=3 (A and σ are largest there), using
n ≥ 4·10⁴. P4 checks this exactly with rational bounds e^h ≤ 1+h+h²/(2(1−h)) and e^{-h} ≥ 1−h.

## Theorem G3 (PROVED, hand constants, unrefereed)
In regime R, let γ̃_k be any deterministic slopes with |γ̃_k − γ⁰_k| ≤ δ on I and (L−1)(A/(n−1)+δ) ≤ η. Then, for the true
g_j of §3(ii), |Σ g_j(ỹ_j) − Σ g_j(y⁰_j)| ≤ κ̂·y_max·ρ0·δ·L²(L−1)/4·e^{y_max L/(n−1)}, where ρ0 = n0/(n0−2√n0+2).
With δ = δ_gen (the second-order model, any overlap configuration) this is ≤ C(x)L⁴/n², where
C(x) = κ̂ y_max ρ0 Q0 G B/4, B = A(σ+2A) + 3A²/4, Q0 = sup n²q2, G = (1 − y_max√n0/(2(n0−1)))^{-1}.
Values: C(1/2)=1.54, C(1)=0.003, C(3/2)=0.72, **C(2)=4.04**, C(5/2)=14.1, C(3)=36.1, and C_* = 98.3 for all x∈[1/2,3].
With δ = δ_unif (r46's mean-profile slope), C_unif(2) = 1.35.

## 4. Exactly what is assumed and where (honest)
- Theorem G3 and §1 need nothing beyond §0's model. The model's link to (R2*) is r41 §2 / r36 §3 and is NOT re-derived here.
- §1 says the true ln E[x^T] equals the recursion output plus R = ln E_Q[e^{Σ ε_j}]. If we choose γ⁰ (explicit, proved
  Lipschitz), ε_j = (true ln Z_j remainder) + (model slope error ≤ δ_gen·m_j, PROVED here). The first term is
  **Hypothesis R / gap 2**: ASSUMED, open, r88's task. The second term has exactly Hypothesis R's form A L m/n², since
  δ_gen·m ≤ q2 L B m ≤ (Q0 B)·L m/n², i.e. A = Q0·B (= 3.12 at x=2), so it fits r87's integration as is.
- **Interface with r88** (landed in parallel; I have not re-audited it). r88 proves |ln Z(F,U) − ln Z(F0,U) + m(y−1)/(n−1)| ≤ 270 L m/n²
  for y∈[1/2,3] and n ≥ 1e6. Its slope is exactly γ⁰, the reference slope here, so §1 with γ = γ⁰ applies directly. ε_j then
  splits into two parts. One is r88's remainder, which is PROVED. The other is ln Z(F0_j,U_j) − g_j(y_j), the dependence of the
  m=0 reference on the random (F0,U_j): r88's caveat, which is the gap-2 / r36 §2 input and **still open**. To use r88's
  y-range, take x∈[e^η/2, 3e^{−η}] so that I ⊂ [1/2,3]. Under γ = γ⁰ the second-order slope error δ_gen is not needed
  at all; Theorem G3 is then only the statement that r36/r46's choice γ^(2) gives the same output to O(L⁴/n²).
- Third-order slopes (r48 NUMERICS: γ3 ~ L²/n³) enter only through δ. By Lemma P they shift the output by O(L⁵/n³). That is
  harmless, but it is not proved, because no third-order bound is proved.
- g_j(y_j) itself (the per-factor value, as opposed to its propagation) is gap 2/4 (κ-matching). Not touched.

## 5. NUMERICS and the sharp constant (x=2)
These runs use 60-digit Decimal, n ∈ {4e4, 1e6, 1e8}, L from 10 to 3000 with L ≤ √n/2, and the uniform slopes γ^(2) at
m_k = (k−1)L/2 against γ⁰ (P5).

| quantity ×n²/L⁴ | L=10 | 100 | 3000 (n=1e8) |
|---|---|---|---|
| ΔS with the model g_j = Φ(y,0)−Φ(1,0) | 0.142 | 0.164 | 0.1665 → **1/6** |
| r46 proxy Σ j Δy_j | 0.0825 | 0.0833 | 0.0833 = **1/12** (reproduces r46) |
| coherent δ_unif (worst case for Lemma P) | 0.47 | 0.49 | 0.4999 → 1/2 |

All are below C_unif(2) = 1.35 (asserted).
The asymptotic derivation is a sketch that matches the numerics. At a ≈ 1, δ_k ≈ (L−k)/n². Then Δln y_j ≈ (L−j)²/(2n²),
Δy_j ≈ 2Δln y_j and g' ≈ L/2, so ΔS ≈ Σ_j L(L−j)²/(2n²) ≈ L⁴/(6n²). r46's proxy uses weight j in place of L/2, which
gives L⁴/(12n²).

## Not done
- Hypothesis R / gap 2: the beyond-second-order part of ε_j, and the pointwise-in-m bound. Gap 4 (κ_k, k≥3).
- The general-x leading constant (only x=2 is derived). x outside [1/2,3] changes constants only (n0 grows).
- Non-regular F or U: δ_gen picks up |s_v − s_w| ≤ (A+1)L, which changes constants only. Not written out.

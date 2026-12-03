# r94: the m=0 reference ln Z(F0,U), which is r88's caveat and the gap-2 input to r89

Script: `scripts/r94_ref.py` (`python -I`, all asserts pass, about 1 s). Nothing in main.tex is edited.
Labels: **PROVED** means a complete hand proof here, conditional only on the cited earlier results. **CHECKED** means exact
Fraction enumeration. **NUMERICS** means float runs. **OPEN** means not proved.

## Verdict
- r88's caveat asked whether ln Z(F0,U) is independent of F0. Taken literally, the answer is **false**. Two r88-admissible
  choices of F0 for the same (F,U) differ by −(a²q2/2)(Σ_v d_{F0}(v)² − Σ_v d_{F0'}(v)²) + O(L³/n²). That difference can be
  Θ(a²Lm/n²). See §4: this is NUMERICS at n ≤ 16 and matches in sign and order.
- **r89 does not need that.** It needs one deterministic g_j that is within αL³/n² + βLm/n² of the reference, uniformly in
  F0 and U. The βLm/n² part has exactly the form of Hypothesis R, so it merges with r88's remainder (A' = 270 + 28 = 298).
- The needed statement (Lemma Ref) follows from r63's per-factor bound after a short argument. It is **PROVED** with explicit
  constants for n ≥ 10⁶, L ≤ √n/3, y ∈ [1/2,3]. The two inputs are r63 (proved modulo the quoted Penrose/Mayer expansion)
  and r88 (A0=270 from a grid evaluation).
- As a by-product, the r87/r88 integration step, which was only sketched, is now **PROVED** (Lemma I) in a short form
  without the ln n term. The full remainder in r89's exposure identity is |R| ≤ C_R L⁴/n² + L e^{−n}. That is o(1)
  exactly when L = o(√n).

## 1. What r89 consumes (exact)
The model is r89 §0: F has max degree ≤ L, and U_j = M_1∪…∪M_{j−1} is (j−1)-regular. Let a = y−1 and
Z(F,U) = E_unif[y^{|M∩F|}1{M∩U=∅}] over the perfect matchings of K_n. Then G_j(y;U) = ln Z(F,U) − ln Z(∅,U).
The r89 §1 identity holds for any deterministic g_j and slopes γ_j. With γ = γ⁰ = −a/(n−1) it reads
ln E[x^T] = Σ_j g_j(y_j) + ln E_Q[e^{Σ_j ε_j}], where ε_j = G_j(y_j;U_j) − g_j(y_j) − γ⁰ m_j.
r88 (Theorem R telescoped) gives G_j(y;U) = [ln Z(F0,U) − ln Z(∅,U)] + γ⁰m + e88, with |e88| ≤ 270Lm/n², for any
r88-admissible F0. Admissible means F0 ⊇ F\U, |F0 \ (F\U)| = m = |F∩U|, F0∩U = ∅ and Δ(F0) ≤ 2L. So ε_j = D_j + e88_j with
  D_j := ln Z(F0_j,U_j) − ln Z(∅,U_j) − g_j(y_j).
**Needed:** deterministic g_j such that, for every j ≤ L, every y in I ⊂ [1/2,3], every (j−1)-regular U and some admissible F0,
  |D_j| ≤ α L³/n² + β L m/n².   (Ref)
Uniformity is pointwise: no probabilistic input about F0 or U is used. For r89's Lemma P and Theorem G3, g_j must also be
F-Lipschitz. The choice below is r89 §3(ii)'s own g_j, so that holds. Then Lemma I turns (Ref) together with r88 into
|R| = O(L⁴/n²).

## 2. Lemma Ref (PROVED, modulo r63)
**Choice of g_j.** Let U♯_1 = ∅. For j ≥ 2, let U♯_j be a (j−1)-regular union of disjoint perfect matchings that avoids F.
It exists by Dirac's theorem: at each step, K_n − F − (earlier matchings) has minimum degree ≥ n−1−L−(j−2) ≥ n/2, so it is
Hamiltonian, and an even cycle contains a perfect matching. Put g_j(y) := G_j(y;U♯_j). This is a true zero-overlap value, as in
r89 §3(ii).
**Lemma Ref.** Let y∈[1/2,3], ω = max(|a|,1), n ≥ 10⁶, 1 ≤ L ≤ √n/3, j ≤ L, U (j−1)-regular, and F0 r88-admissible. Then
  |D_j| ≤ α(ω) L³/n² + 7a²q2·|ΔS| ≤ α(ω) L³/n² + 28.0001·L m/n²,  where ΔS := Σ_v d_{F0}(v)² − Σ_v d_F(v)²,
with α(ω) = 35K(ω) + 2K(1) and K(ω) = 125ω³ + 50ω²e^{2ω²} (r63). Values: α(1) = 1.83·10⁴, α(2) = 2.09·10⁷.
*Proof.*
(i) Normalisations agree. By inclusion–exclusion, Z(F0,U) = Σ_{S matching of H} Π_{e∈S} w_e q_{|S|}, where H = F0 ∪ U,
w = a on F0 and w = −1 on U, and q_k = P(S ⊂ M) for a k-matching S. This is r63's Z. (CHECKED P1.)
(ii) The second-order term. Let s_v = Σ_{e∋v} w_e. Then c1 = Σ_e w_e and c2 = −½Σ_v s_v² + ½Σ_e w_e². (CHECKED P2 against the
exact log-series.) F2 = c1q1 + c2q2 + κ2c1²/2.
(iii) Apply r63 to the four hosts H1 = F0∪U, U, H2 = F∪U♯ and U♯. Their max degrees are at most 2L+j−1 < 3L, L, 2L and L,
and all are ≤ √n because L ≤ √n/3. n ≥ 6·10⁴ω² holds. This gives
|D_j − [F2(H1) − F2(U) − F2(H2) + F2(U♯)]| ≤ K(ω)(27+8)L³/n² + 2K(1)L³/n². The U-only hosts have weights −1, so ω = 1 there.
(iv) The F2 combination is exactly −(a²q2/2)ΔS. The reasons: |F0| = |F|; U and U♯ are both (j−1)-regular, so c1, Σw² and the
cross term Σ_v d_{F0}(v)(j−1) = 2|F0|(j−1) agree; and F2(U) = F2(U♯). (CHECKED P3, 200 exact instances.)
(v) |ΔS| ≤ 14Lm. Write d_{F0} = d_F − o + g, where o is the degree in F∩U (o_v ≤ L) and g is the degree in G = F0\F
(g_v ≤ 2L), with Σo = Σg = 2m. Then ΔS = 2Σd_F(g−o) + Σ(g−o)². The first sum is at most 2L·4m in absolute value. The
second is at most Σg² + Σo² ≤ 2L·2m + L·2m. With a² ≤ 4 and n²q2 ≤ 1.000004, this gives 28.0001Lm/n². (CHECKED P3; the
largest observed |ΔS|/(Lm) is 3.) ∎
**The ΔS term is genuine, not slack.** In NUMERICS P5 (n = 12, 14, 16), two admissible F0 for the same (F,U) differ in ln Z by
roughly −(a²q2/2)ΔΣd². The sign matches in all 27 cases, and the ratio true/pred lies in [0.67, 1.84] at these tiny n.
Strict "F0-independence to O(L³/n²)", as r88/r36 §2 phrased it, therefore holds only when m = O(L²). It is not needed.

## 3. Lemma I: integration (PROVED; this replaces the r87/r88 sketch)
Let Q be r89's tilted sequential law, with y_i ∈ [1/2,3] deterministic and U_i (i−1)-regular. Take T = Σ_{i≤L} X_i and
0 ≤ c ≤ 1/n, and set h = e^c − 1. Then
  ln E_Q e^{cT} ≤ L·[9h·nL/(n−8L) + e^{−n}].
*Proof.* E_y(1+h)^X = Σ_k h^k E_y C(X,k). Use r89 §3(ii)'s tilted switching bound P_y(uv∈M) ≤ κ/(n−2−4L′) with
κ = max(y,1/y)² ≤ 9. Conditioning on S′ ⊂ M leaves a law of the same type on n−2|S′| vertices, so
P_y(S⊂M) ≤ Π_{i<s} κ/(n−2i−2−4L′) (CHECKED P4 for s ≤ 2). F has at most (nL/2)^k/k! k-matchings, so for k ≤ n/4 the k-th
term is at most (9h·nL/(n−8L))^k/k!. For k > n/4 we have X ≤ n/2, so these terms sum to at most 2^{n/2}h^{n/4}/(1−h) ≤ e^{−n}
(here 4h < 1/3000). Finally, apply the tower property over i. ∎
**Theorem (the gap-2 input closed).** Under the hypotheses of Lemma Ref, with γ = γ⁰ and g_j = G_j(·;U♯_j):
  ln E[x^T] = Σ_j g_j(y⁰_j) + R,  |R| ≤ C_R L⁴/n² + L e^{−n},  C_R = α(ω_max) + 2690.
*Proof.* |ε_j| ≤ αL³/n² + A′Lm_j/n² with A′ = 270 + 28.0001 ≤ 298.01, and Σ_j m_j ≤ L·T. Set c = A′L²/n² ≤ 1/n.
For the upper bound, ln E e^{Σε} ≤ αL⁴/n² + ln E_Q e^{cT}. For the lower bound, Jensen gives ln E e^{Σε} ≥ −αL⁴/n² − c·E_Q T,
and c·E_Q T ≤ ln E_Q e^{cT}. Lemma I gives ln E_Q e^{cT} ≤ 9.03(1+c)A′L⁴/n² + Le^{−n} ≤ 2690L⁴/n² + Le^{−n}
(P6 evaluates this). ∎
C_R = 2.1·10⁴ for y ⊂ [1/2,2] (ω = 1), and 2.09·10⁷ over [1/2,3]. These constants are crude because r63's e^{2ω²} is crude.
They are explicit. The bound is o(1) iff L = o(√n). r88's L² ln n/n² term does not appear.
**Remark (a second route, PROVED with the same ingredients).** Apply r63 directly to the host (F\U)∪U, without r88. The F2
difference is −a m q1 + O(Lm/n²) + κ2a²m²/2. The slope γ⁰ appears as the q1 term, and the result is Hypothesis R with
B = a²(1+o(1)). r88 is sharper because it has B = 0, so Lemma I applies without an m² term.

## 4. Status and caveats (honest)
- PROVED here: Lemma Ref, Lemma I, the Theorem, the existence of U♯ (Dirac), and the ΔS identity and bound.
- Inherited and not re-audited: (1) r63's per-factor Proposition, which is PROVED modulo the QUOTED Penrose tree-graph and
  Mayer theorems; its §3 n-monotonicity is evaluated at grid points. (2) r88 Theorem R, where A0 = 270 is a grid evaluation of
  an explicit rational bound. (3) r89 §1 and §3(ii). (4) The link r41 §2 / r36 §3 from (R2*) to the sequential model, which is
  still OPEN in the sense that it has not been re-derived.
- Regime: L ≤ √n/3, not √n/2, because r63 needs the host degree, at most 3L, to be ≤ √n. U must be regular. That holds in the
  model; for non-regular U, the cross term adds 8|a|Lm, which changes constants only, but this is not written out.
- Not touched: gap 4 (κ_k, (Z_R)), and evaluating Σ g_j(y_j) itself. By r63, g_j = F2(F∪U♯) − F2(U♯) + O(L³/n²) is explicit to
  the same order. That is a one-line corollary, but it was not checked against r36's formula.
- P5 numbers are tiny-n floats. They show only that the dependence is real and has the right sign. They are not evidence
  for the constants. Unrefereed.

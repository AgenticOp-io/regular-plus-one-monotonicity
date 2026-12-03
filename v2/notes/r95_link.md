# r95: the r41 §2 / r36 §3 link from (R2*) to the sequential model, and the assembly of (R2*)

Script: `scripts/r95_link.py` (`python -I`, all asserts pass, about 50 s). main.tex untouched.
Labels: **PROVED** = complete hand proof here, conditional only on the cited inputs. **CHECKED** = exact Fraction /
sympy verification. **NUMERICS** = high-precision float runs. **OPEN** = not proved.

## Verdict
1. **What "the r41 §2 link" is.** (R2*) (main.tex Prop. peel-cubic-cancels) is about T = |F1∩F2| with F1, F2 i.i.d. ν_L,
   where ν_L is uniform on ordered L-tuples of pairwise disjoint perfect matchings (main.tex l. 2130). r87–r94 all
   work in the **sequential model** Seq: M_1 is uniform, and M_i is uniform on the PMs of K_n − U_i, U_i = M_1∪…∪M_{i−1}.
   r41 §2 ("disjointness: already in 'M uniform on K_n − U_i'") and r36 §3 ("group-1 avoid factors and P(D)² cancel
   **exactly** … F/U-independent by regularity") identify the two laws. **That identification is false as stated.**
   ν_L is Seq reweighted by Π_j ζ(U_j), where ζ(U) = P(a uniform PM avoids U) and ζ is not constant on (j−1)-regular U.
   CHECKED: at n=8, ζ(C8) ≠ ζ(2C4), so ln ζ varies by 0.0625. (r90 already noted that r87's model is not ν_L's
   conditional law.) The gap is repaired below at cost K(1)L⁴/n² (Lemma Link, PROVED from r63).
2. **Assembly.** With Lemma Link, a second lemma (F-averaging) and an explicit algebraic comparison (Lemma Ψ), the cited
   inputs give (R2*) **for every y ∈ [1/2, 3]**, with explicit constants, n ≥ 10⁶ even and 2 ≤ L ≤ √n/3.
   **Gap 4 ((T3) or (Z_R)) is not an input.** The chain gives ln E[y^T] pointwise for each real y and needs no bound on
   individual κ_k. The κ_k (k ≥ 3) content lives in r63's per-factor remainder. The match to the quadratic is then a
   closed-form identity: the coefficient differences are D1 ≈ −L³(L−5)/(12n²) and D2 ≈ −L⁴/(3n²).
3. **Remaining for the full Proposition:** the y-range y ∈ (3, 1/c], i.e. hosts with density λ = D/(n−1) < 1/3. This
   is OPEN. It is constants-only, but r88's Theorem R is proved only for y ≤ 3. Also L = 1 (r89's regime starts at L = 2).
4. **Errors found in r87–r94** (precise, §5): r94 Lemma I's "c ≤ 1/n" is false (c ≤ 33.1/n), and its constant chain as
   literally written gives 2691.0 > 2690. Both are harmless: the proof needs only 4h < 1/3000, and the exact factor gives 2689.3.

## 0. Setting and cited inputs
n even ≥ 10⁶, 2 ≤ L ≤ √n/3, x ∈ [1/2,3], u = x−1, a = y−1, ε = q1 = 1/(n−1), q2 = 1/((n−1)(n−3)), κ := q2 − q1²,
K(ω) = 125ω³ + 50ω²e^{2ω²}, and ω = max(sup|a|, 1). For a graph U, ζ(U) := Z(∅,U) = P_unif(M∩U = ∅), and Z, G_j, g_j
are as in r94 §1–2 (g_j = G_j(·;U♯_j), U♯_j a Dirac-greedy (j−1)-regular union of PMs avoiding F).
Cited, not re-proved:
- **r63** per-factor bound: |ln Z − F2| ≤ K(ω)Λ³/n² for host max degree 1 ≤ Λ ≤ √n, n ≥ 6·10⁴ω².
  F2 = c1q1 + c2q2 + κc1²/2, c1 = Σw, c2 = −½Σ_v s_v² + ½Σw². (This is modulo the QUOTED Penrose/Mayer.)
- **r89 §1** exposure identity (exact).
- **r88** Theorem R, y ∈ [1/2,3] (A0 = 270, grid evaluation).
- **r94** Lemma Ref, Lemma I and the Theorem: for every F of max degree ≤ L,
  ln E_Seq[x^T] = Σ_j g_j(y⁰_j) + R_F, with |R_F| ≤ C_R L⁴/n² + Le^{−n} and C_R = 35K(ω) + 2K(1) + 2690.
  Here y⁰_L = x and y⁰_j = x·exp(−ε Σ_{k>j}(y⁰_k − 1)).
- r94 needs all y⁰_j ∈ [1/2,3]. **PROVED here (§3, step 0):** y⁰_j lies between 1 and x. So the whole x ∈ [1/2,3] is
  allowed, and r89/r94's η-shrink of the x-range is unnecessary. CHECKED in P5.

## 1. Lemma Link (PROVED; exact identity CHECKED)
**Lemma Link.** Let F be any graph on [n], x > 0, 1 ≤ L ≤ √n, n ≥ 6·10⁴. Let T_F = |F ∩ (M_1∪…∪M_L)|. Then
  (a) dν_L/dSeq (M_1,…,M_L) = W/E_Seq[W], W := Π_{j=2}^{L} ζ(U_j)   (exact);
  (b) |ln E_{ν_L}[x^{T_F}] − ln E_Seq[x^{T_F}]| ≤ 2Δ_L, Δ_L := 2K(1)Σ_{i=1}^{L−1} i³/n² = K(1)L²(L−1)²/(2n²) ≤ K(1)L⁴/(2n²).
*Proof.* (a) Let Φ(U) be the number of PMs of K_n − U. Then P_Seq(M_1..M_L) = Π_j 1{M_j∩U_j=∅}/Φ(U_j), while ν_L is
constant on disjoint tuples. Since Φ(U) = Φ(∅)ζ(U), the claim follows.
(b) Put ℓ_j = ln ζ(U_j) − ln ζ(U♯_j), where U♯_j is any fixed (j−1)-regular union of PMs. U_j and U♯_j are both
(j−1)-regular with weights −1, so c1 = −n(j−1)/2 and c2 = −n(j−1)²/2 + n(j−1)/4 agree, and F2(U_j) = F2(U♯_j). By r63 with
ω = 1 and Λ = j−1 ≤ √n, |ℓ_j| ≤ 2K(1)(j−1)³/n². So ln W = const + Σℓ_j, with |Σℓ_j| ≤ Δ_L. Then
E_ν[x^T] = E_Seq[x^T W]/E_Seq[W]: the numerator lies in E_Seq[x^T]·e^{const}·[e^{−Δ},e^{Δ}] and the denominator in
e^{const}·[e^{−Δ},e^{Δ}]. ∎
CHECKED (P1): (a) holds exactly on all disjoint tuples for (n,L) = (6,2),(6,3),(8,2),(8,3), which is 197 820 tuples at (8,3).
(b) holds in the form |diff| ≤ 2Σ_j osc_j(ln ζ) for x ∈ {1/2,2,3}. The r63 constant itself cannot be tested at n ≤ 8.
**Consequence.** r36 §3's "cancel exactly" is false. The true statement is cancellation up to 2Δ_L = O(L⁴/n²), which is
the same order as every other remainder. So the link costs nothing in range.

## 2. Lemma F (F-averaging, PROVED; algebra CHECKED)
For F L-regular and U♯ (j−1)-regular, disjoint, with r = j−1, the second-order value is F-free:
  ψ_j(y) := F2(F∪U♯) − F2(U♯) = A_j a + B a²,  A_j = α0 + βLr,  B = −βL²/2 + nq2L/4,
  α0 = nL/(2(n−1)),  β = nq2 − κn²/4 = n(n−2)/(2(n−1)²(n−3)).
(F∪U♯ has c1 = (n/2)(aL−r), Σw² = (n/2)(a²L+r), s_v ≡ aL−r.) CHECKED (P3) against F2 computed edge-by-edge on explicit
hosts (n = 12,16,20). Also |B| ≤ βL²/2 for L ≥ 1.
**Lemma F.** For every L-regular F (in particular every F in supp ν_L) and y ∈ [1/2,3],
|g_j^F(y) − ψ_j(y)| ≤ K(ω)(L+j−1)³/n² + K(1)(j−1)³/n². Hence, with Ψ(x) := Σ_j ψ_j(y⁰_j),
  |Σ_j g_j^F(y⁰_j) − Ψ(x)| ≤ (15K(ω) + K(1))L⁴/(4n²).
*Proof.* Apply r63 to the hosts F∪U♯_j (max degree L+j−1 ≤ 2L−1 ≤ √n) and U♯_j. Then sum, using
Σ_{i=L}^{2L−1} i³ ≤ ∫_L^{2L} t³dt = 15L⁴/4 and Σ(j−1)³ ≤ L⁴/4. The y⁰_j are F-free (γ⁰ is explicit). ∎

## 3. Lemma Ψ: the explicit recursion output is the quadratic (PROVED; CHECKED + NUMERICS)
**Lemma Ψ.** For n ≥ 10⁶, 1 ≤ L ≤ √n/3 and x ∈ [1/2,3],
  |Ψ(x) − (x−1)κ1 − (x−1)²κ2/2| ≤ C_Ψ(x) L⁴/n²,
  C_Ψ(x) = 0.0836x²|u| + 0.3343xu² + 10⁻⁴x²u² + 0.0834|u| + 0.3334u²   (C_Ψ(2) = 1.42, C_Ψ(3) = 7.02).
Here κ1, κ2 are the exact factorial cumulants of T under ν_L⊗ν_L:
  κ1 = nL²/(2(n−1)),  κ2 = nL(L−1)p_adj + N_dis p_dis − κ1²,  p_adj = L(L−1)/((n−1)(n−2)),
  N_dis = E(E−1) − nL(L−1),  p_dis = 4N_dis/(n(n−1)(n−2)(n−3)),  E = nL/2.
(This follows from S_n-invariance and L-regularity alone. CHECKED (P2) exactly against ν_L⊗ν_L for (n,L) = (6,2),(6,3),
(8,2),(8,3),(10,2).)
*Proof.* **Step 0** (range). Let b_j = y⁰_j − 1, σ_j = εΣ_{k>j}b_k and δ_j = u − b_j = x(1−e^{−σ_j}). By backward induction
every b_k has the sign of u and |δ_k| ≤ xe^{s̄}ε(L−k)b̄, where b̄ = max|b_k| and s̄ = 7·10⁻⁴ ≥ |σ_k|. Since
xe^{s̄}ε(L−1) ≤ 1.0009·10⁻³, we get b̄ ≤ 1.0011|u| and |δ_j| ≤ 1.0018 x|u|ε(L−j) < |u|. So y⁰_j lies between 1 and x.
**Step 1** (exact decomposition). With ρ_j = e^{−σ_j} − 1 + σ_j ∈ [0, σ_j²e^{|σ_j|}/2], we have δ_j = x(σ_j − ρ_j) and
σ_j = ε(L−j)u − εΣ_{k>j}δ_k. Expanding Ψ = Σ_j (A_j b_j + B b_j²) gives
  Ψ = u·ΣA_j − (u+u²)·εΣ_jA_j(L−j) + u²·LB + E_Ψ,
  E_Ψ = xεΣ_jA_jΣ_{k>j}δ_k + xΣ_jA_jρ_j − 2uBΣ_jδ_j + BΣ_jδ_j².
**Step 2** (bounds). Use A_j ≤ Ā ≤ 0.50018L, |B| ≤ βL²/2, βε ≤ 0.50001/n², ε² ≤ 1.000002/n², Σ_jΣ_{k>j}(L−k) ≤ L³/6 and
Σ(L−j)² ≤ L³/3. The four terms are at most 0.0836x²|u|, 0.0837xu², 0.2506xu² and 10⁻⁴x²u², each times L⁴/n².
**Step 3** (coefficients; sympy-exact, P4). Write c_lin = ΣA_j − εΣA_j(L−j) and c_quad = LB − εΣA_j(L−j). Then
  D1 := c_lin − κ1 = −L²n(L−1)(Ln − 2L − 5n + 7)/(12(n−3)(n−1)³),
  D2 := c_quad − κ2/2 = −L²n(L−1)(L−2)(4n−5)/(12(n−3)(n−1)³).
Since (L−1)|L−5|/L² ≤ 1 and (L−1)(L−2)/L² ≤ 1, we get |D1| ≤ 1.0001L⁴/(12n²) and |D2| ≤ 1.0001L⁴/(3n²).
There are no L/n or L²/n terms: the L³/n and L²/n parts of κ2 are reproduced exactly. Then
Ψ − P2 = D1·u + D2·u² + E_Ψ. ∎
NUMERICS (P5, 50 digits, n ∈ {10⁶, 10⁸}, L up to √n/3, seven x values): |Ψ−P2| ≤ C_Ψ L⁴/n² is asserted, with largest
ratio 0.57. At L = √n/3, n²|Ψ−P2|/L⁴ = 0.58 (x = 2) and 3.98 (x = 3). E_Ψ alone ≈ 0.99 and 5.46; it partly cancels D1, D2.
For comparison, r36's 0.99L⁴/n² at x = 2 used a slightly different per-factor model; differences of O(L⁴/n²) are expected.

## 4. Assembly: (R2*) (PROVED modulo the cited inputs)
**Theorem (R2*) on y ∈ [1/2,3].** Let n ≥ 10⁶ be even, 2 ≤ L ≤ √n/3, y ∈ [1/2,3], and T = |F1∩F2| with F1, F2 i.i.d. ν_L. Then
  |ln E[y^T] − (y−1)κ1 − (y−1)²κ2/2| ≤ C(y)L⁴/n² + Le^{−n},
  C(y) = C_R(ω) + K(1) + (15K(ω) + K(1))/4 + C_Ψ(y),  ω = max(|y−1|,1).
Numerically, C ≤ 2.35·10⁴ on [1/2,2] (ω = 1) and C ≤ 2.32·10⁷ on [1/2,3] (P6).
*Proof.* Condition on F1 = F, which is L-regular. Chain: Lemma Link(b); then r94's Theorem (needs y⁰_j ∈ [1/2,3], §3
step 0); then Lemma F; then Lemma Ψ. Each bound is uniform in F, so ln E_{F1}[e^{(·)}] lies between the extreme exponents. ∎
**Consequence for main.tex Prop. peel-cubic-cancels.** In the Prop, y = λ^{−1}(1+O(L/n)) with λ = D/(n−1) ∈ [c, 1−c].
- If λ ≥ 1/3 + δ0 for a fixed δ0 > 0 (in particular, if the Prop's c > 1/3), then y ≤ 3 for large n. (R2*) then holds
  uniformly on L = o(√n), so Var P_L/(E P_L)² → 0 throughout L = o(√n). This is PROVED modulo the inherited items below.
- **OPEN:** λ ∈ [c, 1/3], i.e. y ∈ (3, 1/c]. Every step above is y-uniform in form except the cited r88 Theorem R
  (stated and grid-evaluated only for y ∈ [1/2,3]: its S-bounds use y^{a'} ∈ [1/4,9], and p_g ≤ 9/(n−2−2L)) and r94's
  numeric constants (a² ≤ 4 in Lemma Ref(v); κ ≤ 9 in Lemma I). r63 already allows any ω, with n ≥ 6·10⁴ω². Extending r88
  to y ≤ Y is constants-only (Y-dependent A0, n0), but it is not done.
- **Not covered:** L = 1 (r89's regime R starts at L = 2; r90 has an exact L = 1 law, not used here).
- **Inputs, exactly:** r63 (QUOTED Penrose/Mayer, plus §3 n-monotonicity on a grid), r88 (A0 = 270 by grid evaluation),
  r89 §1, r94 (Lemma Ref, Lemma I, Theorem). Not needed: r87's T1 (replaced by r94 Lemma I), r89 Lemma P / Theorem G3
  (γ = γ⁰ is used directly), r90/r91 (Z_R)/(T3).
- **Gap 4.** (T3) or (Z_R) would give individual κ_k bounds or complex-y control. They may be of independent interest,
  but they are not needed for (R2*) as main.tex states it on y ∈ [1/2,3].

## 5. Errors found in r87–r94 (precise)
- **r41 §2 / r36 §3** (the link itself): the identification of ν_L with the sequential model, and "cancel exactly", are
  false (§1). Repaired by Lemma Link at cost K(1)L⁴/n². r87/r89/r94's caveat "link not re-derived" is now discharged.
- **r94 Theorem proof:** "Set c = A′L²/n² ≤ 1/n" is false. At L = √n/3, c = A′/(9n) ≤ 33.1/n. Lemma I's proof uses only
  4h < 1/3000 (true: 4h ≤ 1.33·10⁻⁴) and the tail (4h)^{n/4} ≤ e^{−n} (true). So Lemma I applies.
  "9.03(1+c)A′ ≤ 2690" is false as written (9.03·298.01 = 2691.0). With the exact factor 9(h/c)·n/(n−8L) at the worst
  case n = 10⁶, L = √n/3, it is 2689.3 ≤ 2690 (P6). Conclusion unchanged.
- **r89/r94 x-range** (an improvement, not an error): with γ = γ⁰, y⁰_j lies between 1 and x, so x may range over all of
  [1/2,3] rather than [e^η/2, 3e^{−η}].
- Nothing else re-audited: r63, r88 and r94's Lemma Ref are taken as stated. I re-read Lemma Ref (iii)–(v) and found no
  slip. Unrefereed.

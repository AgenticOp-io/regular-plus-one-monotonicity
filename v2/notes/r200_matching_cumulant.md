# r200: the IM25 cumulant second difference (hyp:matching-cumulant)

Verdict: **proved**, assuming IM25 (arXiv:2508.18731) Theorems 1.2 and 1.3 as quoted in main.tex.

- `lem:matching-cumulant` (labels `lem:matching-cumulant` and `hyp:matching-cumulant`): |Δ²K| ≤ C(1+T)/n²,
  uniformly over the pair (F1, F2). This is the r193 hypothesis with k = 1.
- So `thm:matching-linear-rate` (relvar of the perfect-matching count = O(1/n²) at linear degree) is a theorem
  again, conditional only on IM25 Thm 1.2 and 1.3.
- New `cor:long-step-all-L`: prop:chain-budget with L steps of length 1 gives
  P(G_d ⊄ G_{d+L}) ≤ C_c L/n. That closes the window √n/ω ≤ L < C0√n, and covers every L = o(n) with four
  linear margins (still under IM25).
- `thm:long-step` keeps its unconditional statement, with one added sentence pointing to the corollary.

## Why r193 failed and what replaces it

- r193 compared whole hosts: Σ_X − Σ_∅ = O(n⁻²) entrywise. For disjoint edge pairs that error is as large as
  Σ_ef itself.
- r200 never compares hosts directly. It interpolates the edge weights and bounds **mixed edge derivatives**
  of each Wick diagram, and for those the crude entry bounds are enough.

## Proof outline (main.tex, proof of lem:matching-cumulant)

**Step 0, the Wick functional.** 𝒦(a, λ, δ) is the polynomial in a, c_ℓ(λ_e), δ and Σ = W⁻¹ given by
Leonov–Shiryaev. Here W = Σ_e a_e Λ(λ_e) u_e u_eᵀ, and R carries the weight a_e. At the real hosts,
𝒦 = K(X), with a = 1 − 1_X.
- Diagram types: r ≤ 4 factors, of which s are δ-factors, with L links. Put χ = r − L. For s = 0, χ ≤ −1.

**Admissible data.** |a_e| ≤ 1, λ_e ∈ I_c, and Σ_k |a_jk Λ_jk − Λ0| ≤ C1 for every j.

**Claim A (entries).** Under admissibility, |Σ_xx| ≤ C/n and |Σ_xy| ≤ C/n² for x ≠ y.
- Write W = Λ0 Q_n + E with ‖E‖_∞ ≤ 2C1, and use a Neumann series in the ∞-norm.
- No positivity is needed.

**Claim B (counting).** Take a connected diagram whose nodes range over E(K_n), with some nodes marked (fixed).
Bound each non-tree link by C/n and each free leaf by O(1). Then the diagram is at most
- n^{χ'+1} with no marked node;
- n^{χ'−1} with one marked node;
- n^{χ'−2−[e∩f=∅]} with two marked nodes at edges e and f. This comes from the path-sum induction
  A_i(q) ≤ C n^{−1−[e∩q=∅]}.

The δ-diagrams are at most C‖δ‖₁‖δ‖_∞^{s−1} n^{−(L−r+1)}.

**Claim C (derivatives).** Both ∂_{a_e} and ∂_{λ_e} either fix a factor at e or insert e into a link, so χ is
unchanged. Hence:
- |𝒦| ≤ C;
- |∂𝒦| ≤ C n⁻²;
- |∂_e∂_f 𝒦| ≤ C n^{−3−[e∩f=∅]} for e ≠ f, and ≤ C n⁻² for e = f.

**Step 1.** K(U) and the regularised 𝒦(a^U, λ_U·1, 0) differ by O(T/n²):
- the δ-diagrams are ≤ C T n^{−r/2−1};
- the λ-path costs n⁻² Σ_e |η_j + η_k| ≤ C T/n².

**Step 2.** Replace λ_X by the common λ0, with ψ_X(μ) = 𝒦(a^X, μ1, 0):
- ψ' = O(1) and ψ'' = O(1);
- ψ'_U − ψ'_{F_i} = O(1/n);
- λ_U − 2λ_{F1} + λ0 = O((1+T)/n²).
- Total error O((1+T)/n²).

**Step 3.** Take a(s,t) = 1 − s1_{F1} − t1_{F2}, so a(1,1) = a^U − 1_S. Then
Δ² = ∫∫ Σ_{e∈F1, f∈F2} ∂_e∂_f + O(T/n²). The pairs of F1 × F2 split as:
- T pairs with e = f, each O(n⁻²);
- at most n pairs sharing one vertex, each O(n⁻³);
- at most n²/4 disjoint pairs, each O(n⁻⁴).

The total is O((1+T)/n²).

## Script (illustration only, not part of the proof)

`v2/scripts/r200_matching_cumulant.py`, run with `OPENBLAS_NUM_THREADS=1 python -I`. It uses its own
Gauss–Jordan, and its asserts pass. It covers n = 12..32 at λ = 0.4, on the host K_n − F.

| quantity | range over n = 12..32 |
|---|---|
| n·max Σ_xx | 4.5–5.3 |
| n²·max Σ_xy | 2.5–3.8 |
| n·path (adjacent) | 23–35 |
| n²·path (disjoint) | 226–325 |
| n³·(mixed 2nd difference, adjacent edges) | −1.18 → −0.69 |
| n⁴·(mixed 2nd difference, disjoint edges) | −4.8 → −2.3 |

The mixed second difference is that of the weight-0 cumulant part (κ1 of the quartic term plus ½κ2 of the
cubic term).

## main.tex changes

- hyp → lem:matching-cumulant, with its proof.
- conjecture → theorem thm:matching-linear-rate (IM25-conditional), with a short proof.
- cor:matching-rate-reduction(i) now concludes the theorem.
- New cor:long-step-all-L before §factor-complementary.
- Sentences added to thm:long-step, rem:long-step-window, the intro, the heuristic remark, rem:r193-status,
  and the status paragraph.
- All "Conjecture~\ref{thm:matching-linear-rate}" references now read "Theorem".
- Build: 136 pages, 0 errors, 0 undefined references.

## Caveats

- Everything is conditional on IM25 Thm 1.2 (p = 2, σ = 1) and Thm 1.3. Neither is refereed here.
- Constants are not explicit; n0(c) comes from Claim A.

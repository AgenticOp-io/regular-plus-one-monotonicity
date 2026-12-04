# r128: (Z_R) via the proxy: analytic disc for f_CM, and what the transfer to f needs

**Status: PARTIAL.** (a) PROVED: f_CM has no zero in |x−1| < n²/(100e·L(L+4n−8)) (≥ n/(500e L) for all L ≤ n, ~ n/(1087 L) for L = o(n)),
uniformly in L. (b) NOT proved. Rouché against f_CM cannot work for growing L (shown below). The GWS step behind (a) applies verbatim to the
exact f and reduces (Z_R) at radius c·n/L to one zero-free disc (G_Ψ) for a positive-weight hard-core gas with a multiplicative
interaction. (G_Ψ) is open; it is proved when the interaction is ≡ 1, which is case (a).
Script `v2/scripts/r128_zr_proxy.py` (`python -I`, asserts pass, ~5.5 min).

Notation: N = nL, D = N/2, c_k = 1/((N−1)(N−3)⋯(N−2k+1)), f_CM(1+u) = Σ_k c_k² W_k u^k with
W_k = Σ_{|S|=k, simple, Δ(S)≤L} Π_v ((L)_{d_v})² (r98), and g(λ) = Σ_k W_k λ^k. ρ(·) is the smallest modulus of a zero.

## 0. A cleaner form of the proxy (PROVED, exact check n ≤ 5)
f_CM(1+u) = E Π_{e∈E(K_n)} (1 + u·m1(e)m2(e)), where P1, P2 are iid uniform pairings of the N half-edges and m_i(e) is the
multiplicity of e in P_i (loops ignored). Proof: E N_S(P) = Π_v (L)_{d_v} c_k, where N_S(P) = Π_{e∈S} m(e), and P1, P2 are independent.
So f_CM is E x^T with the two ν_L-graphs replaced by configuration multigraphs and the indicators replaced by multiplicities.

## 1. Lemma GWS-split (PROVED, given the classical Grace–Walsh–Szegő theorem)
Let r(u) = Σ_{k≤D} α_k β_k C(D,k) u^k with A(z) = Σ C(D,k) α_k z^k and B(z) = Σ C(D,k) β_k z^k, and A(0) = B(0) = 1. Then ρ(r) ≥ ρ(A)·ρ(B).
*Proof.* Write B(z) = Π_{i≤D}(1 + b_i z), padding b_i = 0 if deg B < D. Then |b_i| ≤ 1/ρ(B) and C(D,k)β_k = e_k(b). So r(u) = F(b_1u, …, b_Du)
with F(z) = Σ_k α_k e_k(z), which is symmetric and multiaffine with F(ζ,…,ζ) = A(ζ). If |u| < ρ(A)ρ(B), every b_i u lies in the open
disc K = {|ζ| < ρ(A)}. K is convex, so GWS needs no degree hypothesis and gives ζ ∈ K with r(u) = A(ζ) ≠ 0. ∎
This does *not* need real-rootedness. r119 tried GWS only as a way to preserve real-rootedness, and that is why it found nothing.
Here GWS is used quantitatively on a disc, and the zeros of r may be non-real.

## 2. Theorem r128-A: zero-free disc for f_CM (PROVED)
Apply §1 twice:
- f_CM = (c_k²) ⊙ W_k: ρ(f_CM) ≥ ρ(p_N)·ρ(g), with p_N(ζ) = Σ C(D,k) c_k² ζ^k. This is explicit and depends on N only.
- p_N = (c_k) ⊙ (c_k): ρ(p_N) ≥ ρ(q_N)², with q_N(z) = Σ C(D,k) c_k z^k.
- **q_N is the exact L=1 pgf** at n = N, because c_k·m_k(K_N) = C(N/2,k) (asserted). So **ρ(q_N) ≥ N/10** for all even N ≥ 4 by
  r92c §6.4 (Beta mixture, proved there, unrefereed). Re-asserted here by exact roots for N ≤ 80.
- **g is a hard-core partition function** (asserted exactly, (n,L) = (3,2),(4,2),(3,1),(5,1)). Give each vertex L A-slots and L B-slots.
  The vertices of Γ are "hyperedges" h = ({u,v}; an A-slot and a B-slot at u; an A-slot and a B-slot at v). Two hyperedges are adjacent if
  they use the same vertex pair, or the same A-slot, or the same B-slot. An independent set of Γ is exactly a simple S with Δ(S) ≤ L together
  with injective slot labels at each vertex, and the number of such labellings is Π_v ((L)_{d_v})². So g(λ) = Z_Γ(λ). The maximum degree of Γ
  satisfies Δ+1 ≤ L⁴ + 4(n−2)L³. **Kotecký–Preiss** (hard-core gas, a ≡ 1) then gives g(λ) ≠ 0 for |λ| < 1/(e(L⁴+4(n−2)L³)).
  Shearer / Scott–Sokal would improve e(Δ+1) only to ≈ eΔ.

Combining: **f_CM(x) ≠ 0 for |x−1| < (N/10)²/(e(L⁴+4(n−2)L³)) = n²/(100e·L(L+4n−8))**, for every n ≥ 4 and every 1 ≤ L ≤ n−1 with nL even.
The constant is poor (1/1087 against the true ~0.4), but **the radius is order n/L with no loss in L**.
The point of the slot refinement is this. In r92, KP on edges gives per-vertex activity |u|L²/n, so its scale is n/L². Here a hyperedge blocks
one slot out of L at each end, and the scale becomes n/L.

Numerics (radii × L/n; the bound columns are the exact GWS products, not the crude constants):

| n | L | ρ(f_CM) | GWS ρ(p)ρ(g) | GWS ρ(q)ρ(h1) | ρ(g)N²L/n | KP bound n/(e(L+4n−8)) |
|---|---|---|---|---|---|---|
| 32 | 2 | .448 | .024 | .098 | .194 | .097 |
| 24 | 3 | .451 | .021 | .074 | .172 | .097 |
| 16 | 4 | .401 | .021 | .067 | .167 | .098 |
| 12 | 6 | .334 | .019 | .058 | .154 | .096 |

ρ(p_N)/N² = .147, .132, .126, .123, .122 (N = 8 … 128), and ρ(q_N)/N → ~.28 (= W(1/e), r119).
The h1-split, h1 = Σ c_k W_k u^k, stays within a factor ~5–6 of the true ρ(f_CM) for every L tested. So the GWS loss is roughly L-independent.

## 3. Why Rouché against f_CM cannot give (b) for growing L (PROVED, exact cumulants)
- **r103's growth in L is the first factorial-cumulant mismatch.** For ν_L, p(e) = L/(n−1), so κ_[1](f) = nL²/(2(n−1)). Also
  κ_[1](f_CM) = n(n−1)L⁴/(2(nL−1)²), and
  δ1 = κ_[1](f) − κ_[1](f_CM) = nL²(L−1)(2nL−L−1)/(2(n−1)(nL−1)²) ~ L(L−1)/n.
  The cause is CM loops: about (L−1)/2 pairs are wasted. On |u| = cn/L this gives |δ1 u| = c(L−1), which is r103's ratio
  (.24 → .50 at c = .2 for L = 2 → 3).
- **κ_[2] is exact for ν_L too.** Pair probabilities follow from symmetry: p(e′|e) = (L−1)/(n−2) for adjacent edges and
  (nL/2−2L+1)/C(n−2,2) for disjoint edges. This gives δ2 ~ L(L−1)(L²−7L+8)/n² (sympy limit).
- Against h = f_CM·e^{δ1u+δ2u²/2}, which has the same zeros as f_CM, the Rouché ratio drops a lot: c = .2: .25/.24/.54/.50 → .01/.01/.02/.02;
  c = .3: → .04/.12/.14/.09, at (6,2),(8,2),(6,3),(8,3).
- **But** δ2u²/2 ≈ c²L²/2 on the circle, and log f and log f_CM are both of order N there (log f ≈ N·Φ(uL/n)). Rouché needs log f − log h = O(1)
  on the circle, so every factorial-cumulant mismatch δ_k u^k/k! would have to be tracked to O(1). The first two already grow like L and L².
  Even at Theorem A's small radius, δ2 R²/2 ~ L²/(2·1087²) is unbounded for L up to √n. Additive coefficient comparison is worse:
  it loses e^{2Rκ1} (r92c). **Conclusion: "Rouché vs f_CM" is the wrong transfer for L → ∞.** This is not a matter of constants.

## 4. The transfer that does work structurally: GWS on the exact f (PROVED reduction)
f(1+u) = Σ_k E C(T,k) u^k = Σ_k c_k² W^Ψ_k u^k, where W^Ψ_k := E C(T,k)/c_k² = Σ_{|S|=k} (p(S)/c_k)², p(S) = P_{ν_L}(S ⊂ F), and deg ≤ D.
§1 applies unchanged:
  **ρ(f) ≥ ρ(p_N)·ρ(g_Ψ) ≥ (N/10)²·ρ(g_Ψ),  g_Ψ(λ) = Σ_S λ^{|S|} Π_v ((L)_{d_v})² ω(S)²,  ω(S) := p(S)/(c_{|S|} Π_v (L)_{d_v}).**
So **(Z_R) at radius γ n/(100L(4+L/n)) follows from**
  **(G_Ψ): g_Ψ(λ) ≠ 0 for |λ| < γ/(nL³(4+L/n)), for some fixed γ > 0.**
g_Ψ is the hard-core gas on Γ of §2 with the multiplicative interaction ω(S)². When ω ≡ 1 (the CM case), (G_Ψ) holds with γ = 1/e (Theorem A).
Exact small-n check (asserted ρ(f) ≥ ρ(p_N)ρ(g_Ψ)), radii × N²L/n:
ρ(g_Ψ) = .274, .250, .198 against ρ(g) = .319, .278, .225 at (6,2),(8,2),(8,3). So the interaction shrinks the disc by only ~12–14%.

**Missing bound (precise).** Show that ω(S)² is close enough to 1 in cluster form for KP to survive on Γ. One sufficient form:
ω(S)² = Π_{clusters C ⊂ S} (1 + φ_C), where the clusters are connected (in S) and Σ_{C ∋ given slot} |φ_C|·(L⁴|λ|)^{|C|}·(#placements) ≤ small
at |λ| ~ γ/(nL³). Heuristic sizes are encouraging. For a cycle C_ℓ, ν_L versus CM gives ω = 1 + (−1)^ℓ (L−1)^{1−ℓ} (count proper L-colourings
of C_ℓ). The per-slot KP weight is then ~ γ^ℓ: the factor L^ℓ from activity cancels against (L−1)^{1−ℓ} and the per-slot normalisation 1/L.
L = 2 is special (ω = 0 or 2 on cycles, since odd cycles are forbidden), but its weight (2γ)^ℓ is still summable for small γ.
This is Lemma K′ (r92 §6.5 / r98 §4) in the form actually needed: **multiplicative, relative to Π(L)_d·c_k, with decay (L−1)^{−(cycle rank)}**.
It is not proved here. The vertex-pair constraint and the slot structure take care of the hard-core part, so only the soft part ω remains.

## 5. Summary
- PROVED: §0 identity, Lemma GWS-split, g = Z_Γ, Theorem r128-A (f_CM zero-free on |x−1| < n²/(100eL(L+4n−8)), all L).
  It rests on the classical GWS and KP theorems and on r92c §6.4 (L=1 radius N/10).
- PROVED: δ1 and δ2 in closed form. r103's L-growth is δ1. Rouché vs f_CM (even moment-matched) cannot reach growing L.
- PROVED reduction: (Z_R) at radius c·n/L ⟸ (G_Ψ). OPEN: (G_Ψ), i.e. multiplicative Lemma K′ with cycle-rank decay plus a KP sum on Γ.
- Not done: constants are crude (true radii are ~20–40× larger). (G_Ψ) is checked only at n ≤ 8, where ρ(g_Ψ) ≈ 0.87 ρ(g).
  GWS, KP and r92c §6.4 are quoted, not re-derived. Unrefereed.

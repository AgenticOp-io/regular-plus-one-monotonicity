# r90: (R2*) gap 4 -- all-k cumulant bounds reduced exactly to one zero-free disc; Lemma P proved

Script: `scripts/r90_gap4.py` (`python -I`, all asserts pass, ~1 min). main.tex untouched.
Labels: **PROVED** (full argument here, hand constants, unrefereed), **NUMERICS** (exact small-n data or floats), **SKETCH/OPEN**.

## 0. Target
F1, F2 iid nu_L (union of an ordered L-tuple of pairwise disjoint PMs of K_n), T=|F1 ∩ F2|, f(x)=E x^T (a polynomial of
degree nL/2 with f(1)=1), log f(1+u) = Σ_k κ_k u^k/k!. (R2*) asks R_tail(y) := log f(y) − (y−1)κ1 − (y−1)²κ2/2 = o(1),
uniformly for y = λ^{-1}(1+O(L/n)) (so y−1 is a fixed constant ≥ 1), L = o(√n). Gap 4 (r36 §4.4): control the κ_k, k ≥ 3.

## 1. A uniform-in-k bound is the same thing as a zero-free disc (PROVED, elementary)
**(a) Necessity.** If |κ_k|/k! ≤ B R^{-k} for all k ≥ 1, the series g(u) = Σ κ_k u^k/k! converges on |u| < R and e^g = f(1+u)
there (identity theorem), so f has no zero in |x−1| < R. A bound |κ_k| ≤ k! C^k L^a/n^b with fixed (a,b) has R = 1/C;
the shape |κ_k| ≤ k! C^k L^{k+1}/n^{k−1} = k! (nL)(CL/n)^k has R = n/(CL). Either way R ≤ ρ := dist(1, zeros of f).

**(b) Sufficiency (Carathéodory).** Suppose (Z_R): f ≠ 0 on |x−1| ≤ R. Then h(u) = log f(1+u) is analytic there, h(0)=0,
and Re h = log|f| ≤ A(R) := log E(1+R)^T on |u| = R (since |f(1+u)| ≤ E|1+u|^T). Fourier coefficients of Re h on the circle:
|h_k| R^k = (1/π)|∫(Re h − A)e^{−ikθ}dθ| ≤ (1/π)∫(A − Re h)dθ = 2A (using ∫Re h = 2π Re h(0) = 0). Hence for all k ≥ 1
  |κ_k|/k! ≤ 2A(R)/R^k,   and for complex u, |u| = sR, s < 1:  |R_tail| ≤ Σ_{k≥3} 2A s^k = 2A(R) s³/(1−s).
(Checked exactly on all small cases below with R = 0.5ρ, 0.9ρ, every k ≤ 14.)

**(c) Lower bound on what any such bound costs.** From |κ1| ≤ B/R, B ≥ Rκ1 ≈ RL²/2, so the tail bound 2Bs³/(1−s) is
≥ L²(y−1)³/R². A uniform-in-k route therefore gives o(1) **iff** it is run on a zero-free radius R = ω(L).

## 2. Lemma P: factorial moments for ALL k, and the A(R) bound (PROVED)
**Lemma P.** For every k ≥ 0, E C(T,k) ≤ P(D)^{-1} (eL²/2)^k / k!, hence for every R ≥ 0
  A(R) = log E(1+R)^T ≤ e R L²/2 + Λ_D,   Λ_D := log 1/P(D) ≤ (L(L+1)/2) log n + L(L−1),
where P(D) = probability that L independent uniform PMs of K_n are pairwise disjoint (n ≥ 2L).

Proof. (i) For a k-edge set S, p(S) := P_ν(S ⊂ F) ≤ P_ind(S ⊂ M_1∪…∪M_L)/P(D) (ν = independent PMs conditioned on D).
Union over colourings c: S → [L] with each colour class S_i a matching: P_ind ≤ Σ_c Π_i q_{|S_i|}, q_s = 1/((n−1)(n−3)…(n−2s+1)).
(ii) q_s ≤ (e/n)^s for all s ≤ n/2: the factors (n−2j−1)e/n decrease in j, so log Π_{j<s} is smallest at s = 0 or s = n/2,
and at s = n/2, (n−1)!! = n!/(2^{n/2}(n/2)!) ≥ (√(4π)/e)(n/e)^{n/2} by Stirling bounds (script also checks n ≤ 2000).
So p(S) ≤ L^k (e/n)^k / P(D). (iii) E C(T,k) = Σ_{|S|=k} p(S)² ≤ max_S p(S) · Σ_S p(S) = max p · C(nL/2,k) ≤ P(D)^{-1}(eL²/2)^k/k!.
Summing, E(1+R)^T ≤ P(D)^{-1}(1 + eRL/n)^{nL/2} ≤ P(D)^{-1} e^{eRL²/2}.
(iv) P(D) = Π_{i≤L} P(M_i ∩ U_i = ∅ | D_{<i}), U_i = M_1∪…∪M_{i−1} ((i−1)-regular), M_i independent uniform. **Dirac-greedy:** in
K_r minus a graph of max degree ≤ i−1 with r ≥ 2i+2, the smallest vertex has ≥ r−i partners and every choice leaves r−2 ≥ 2i
vertices of min degree ≥ (r−2)/2, which have a PM (Dirac); so PM(K_n − U_i) ≥ Π_{r=2i+2, step 2}^{n}(r − i). Dividing by (n−1)!!
and using −log(1−x) ≤ 2x (x ≤ 1/2), Σ_{r} 2/(r−1) ≤ log((n−1)/(2i−1)), log(2i−1)!! ≤ i log 2i gives
Λ_D ≤ Σ_i [(i−1)(log(n/2i)+2) + log(2i−1)!!] ≤ (L(L+1)/2) log n + L(L−1).   ∎
Checks: Dirac-greedy count vs brute force (n = 6, 8, 10, i ≤ 3, 20 random U each); Lemma P for every k ≤ nL/2 and A(R) at
R ∈ {0.5, 1, 2, 5} on exact nu_L for (n,L) = (6,2),(8,2),(8,3),(8,4),(10,2). Λ_D is crude (true Λ_D ≈ L²/4; bound has log n).
Note: the switching route of r87 L1 is NOT used: under nu_L the conditional law of M_i given M_{<i} is not uniform on
K_n − U_i (it is weighted by the number of completions), so r87's sequential model does not literally describe nu_L. Going
through P(D) avoids this at the price of the log n in Λ_D.

## 3. Conditional theorem for gap 4 (PROVED given (Z_R))
Combining §1(b) and Lemma P: **if f(x) = E x^T has no zero in |x−1| ≤ R, then for every k ≥ 1**
  |κ_k| ≤ k! · (e R L² + 2Λ_D) / R^k,
  |R_tail(y)| ≤ [e L²(y−1)³/R² + 2Λ_D (y−1)³/R³] / (1 − (y−1)/R)   (1 ≤ y < 1+R; the same for complex y).
- With R = c n/L: |κ_k| ≤ k! c^{−k} (ec + o(1)) L^{k+1}/n^{k−1} — the requested "k! C^k L^a/n^b" shape with a = k+1, b = k−1
  (a, b MUST depend on k: by §1(a) the n/L radius is what produces the (L/n)^{k−1}), and
  |R_tail| ≤ (e/c²)(y−1)³ L⁴/n² + O((y−1)³ L⁵ log n / n³) = o(1) for L = o(√n).
- Minimal radius that suffices: R = ω(L + (L² log n)^{1/3}). Gap 4 is thus **reduced, with explicit constants, to the single
  analytic statement (Z_R)**; no separate control of κ_k for k ≥ 4, of signs, or of a k-dependent constant is needed.
- Alternative for real y only (PROVED, Taylor): R_tail(y) = ∫_1^y (y−x)²/2 · K3(x) dx with K3(x) = x^{−3} κ_[3](T under the tilt x^T),
  so a bound sup_{x∈[1,y]} |κ_[3]^{(x)}| ≤ C L⁴/n² would also close gap 4 with no k ≥ 4 at all. Not attempted.

## 4. Is (Z_R) plausible, and where is the barrier? (NUMERICS + SKETCH)
Exact nu_L ⊗ nu_L enumeration (Fractions; numpy roots of the exact polynomial):

| n | L | #graphs | P(T=0) | ρ (nearest zero to 1) | ρL/n |
|---|---|---|---|---|---|
| 6 | 2 | 60 | 0.050 | 1.339 | 0.446 |
| 8 | 2 | 2835 | 0.073 | 1.754 | 0.438 |
| 8 | 3 | 19355 | 8.0e-4 | 1.135 | 0.426 |
| 10 | 2 | 219240 | 0.082 | 2.004 | 0.401 |
| 8 | 1 | 105 | 0.571 | 2.753 | 0.344 |
| 10 | 1 | 945 | 0.576 | 3.219 | 0.322 |
| 6 | 3 / 8 | 4 | 0 | 1 (zero at x=0) | — |

L = 1, all n (PROVED exact formula): E C(T,k) = E[(1/(2S))^k]/k! for k ≤ n/2, S ~ Beta((n+1)/2, 1/2) (Beta integral of
Π_{i<k}(n−2i)/(n−2i−1)), so κ_k(T) = k-th cumulant of Λ = 1/(2S); numerically κ_k = (k−1)!/(2n^k)·(1+O(k²/n)) (k ≤ 8, n ≤ 400),
and ρ/n = 0.302, 0.290, 0.284 at n = 20, 40, 80 (mpmath, 60 digits).
- Both families: ρ ≈ (0.28…0.45)·n/L, i.e. consistent with (Z_R) at R = c n/L, which would give κ_k ≈ k!(L/(cn))^{k−1}L² and
  the tail O(L⁴/n²). Data are n ≤ 10 (L ≥ 2): **not evidence for uniformity in n**; it only rules out an obviously small ρ.
- Degenerate small cases (6,3), (8,4): T ≥ 1 always (2·nL/2 > C(n,2)), so f has a zero at x = 0, ρ = 1, and the cumulant series
  diverges at y ≥ 2. This cannot happen for L ≤ √n/2 (P(T=0) > 0 by Dirac-greedy), but it shows ρ is genuinely finite and
  that zeros can sit on the negative real axis, so (Z_R) is a real hypothesis, not a formality.
- **Barrier (intrinsic to the uniform-in-k route).** By §1(a),(c) any uniform-in-k bound gives o(1) exactly when the zero-free
  radius is ω(L). If ρ ≍ n/L (as the numerics suggest), n/L ≫ L ⟺ L = o(√n): the route reaches L = o(√n) and no further.
  This coincides with the k = 3 term itself: by main.tex rem:peel-kappa3 (κ3 = 5L⁴/n² + n³(t3 − L³/n³)² + …, t3 bound open),
  κ3(y−1)³/6 is Θ(1) at L ≍ √n, so R2* in its "o(1) after two cumulants" form cannot extend to L ≍ √n either way.
  Largest range allowed: L = o(√n) (with κ3 kept explicitly the next term is κ4 ~ L⁵/n³, but the containment lemma stops at √n).
- Small-n κ3 (exact, e.g. (10,2): 895/5103 ≈ 0.175) are far from the asymptotic 5L⁴/n² (0.8): n ≤ 10 is pre-asymptotic.

## 5. Not proved (honest)
- **(Z_R) itself** — zero-freeness of E x^T on |x−1| ≤ R with R = ω(L + (L² log n)^{1/3}) — is OPEN. It is a Lee–Yang type
  statement for a different polynomial than r47/r49/r51's P_H(z); none of their dead ends was retried. Numerics only n ≤ 10.
- The Taylor route (tilted κ_[3] bound) is not attempted.
- No individual κ_k (k ≥ 4) is bounded unconditionally; the L = 1 all-k asymptotic is numerical (exact formula proved).
- Λ_D carries a spurious log n (true ≈ L²/4); harmless for the conclusion. Constants hand-derived, unrefereed.
- Gaps 1–3 (r87/r88/r89) not touched here; (R2*) stays OPEN.

# r102: (Lam) is REFUTED; the corrected input is a statement about the law of T only

**Status: REFUTED** (numerics on an exact closed formula at L = 2 for n ≤ 320, plus L = 1 exact rationals, plus a mechanism sketch).
The corrected inequality (Lam♯) is stated in §4. Its sufficiency for (T3) is PROVED by an exact identity. (Lam♯) itself is
**NOT proved**. §5 explains why it is no easier than (T3).
Script: `v2/scripts/r102_lam.py` (`python -I`, about 2 min, all asserts pass). main.tex and other rounds' files untouched.
Notation as in r96/r99: μ_u(S) ∝ u^|S| p(S)², N = |S|, Λ(S) = u Σ_{e∉S} p(S+e)²/p(S)², m = EN, h = (N−m)² − N,
and the weighted least-squares split Λ = λ0 − cN + R with E R = 0 and Cov(R,N) = 0.
(Lam) (r96 §2, r99 §2): sd_μ(R) ≤ C c².

## 1. Exact L = 2 model of the whole S-gas (PROVED; CHECKED)
For L = 2, F = M1 ∪ M2 is a 2-factor with all cycles even. Each such F arises from 2^{#cycles} ordered pairs (M1, M2).
p(S) > 0 iff S has max degree ≤ 2 and no odd cycle. Such an S has a **type** τ = (i, e, o1, o3, c):
- i isolated vertices,
- e paths of even length ≥ 2,
- o1 single edges,
- o3 paths of odd length ≥ 3,
- c (even) cycles.

A completion of S joins its segments into even cycles. A cycle through segments of lengths ℓ_1..ℓ_r has length Σℓ + r, so
it is even iff the block contains an even number of "even-class" segments (I, E). Counting cyclic arrangements with
orientations (isolated vertices have none), plus the exact r = 1 and r = 2 cases, gives
  **W(S) = #{(M1,M2) : S ⊂ M1∪M2} = 2^c i! e! o1! o3! [x_I^i x_E^e x_O1^o1 x_O3^o3] ((1−b)² − a²)^{−1/2} e^{−b − x_I²/2 + 2x_O3},**
  a = x_I + 2x_E,  b = 2(x_O1 + x_O3).
(The r ≤ 2 corrections cancel the −a²/2 − b²/2 of the log series except for −x_I²/2 and +2x_O3.) Then p(S) = W(τ)/W(n,0,0,0,0).

Adding an edge e moves τ to one of 11 explicit types (I–I → O1, I–E → O3, …, O3 self-closure → c+1), with explicit
multiplicities. So **Λ(S) depends only on τ, and N = n − i − e − o1 − o3**. The gas is therefore an explicit finite sum over
types, computable for large n.
CHECKED:
- W is exact (integers) for every S at n = 4, 6, 8 (127 667 sets at n = 8).
- Λ(S) from the transitions equals the direct Λ(S) for all S at n = 6, 8.
- The whole pipeline (labelled-structure counts, weights, Λ) reproduces m, c, sd(R), sd(E[R|N]), κ_[3] and Cov(R,h) of the
  brute-force gas at n = 6, 8 and u ∈ {0.3, 1, 2}.
- The float evaluation of W agrees with exact rationals to 4e-16 at n = 20, 80, 320.
- The truncation N ≤ 22 (or 30) leaves tail mass ≤ 3e-16.

## 2. Refutation (NUMERICS on the exact formula)
L = 2. Here c → 2u(L−1)/n, as r96's c_pair predicts (the column c·n/(2u) → 1.005).

| u | n=20 | 40 | 80 | 160 | 320 | slope of log(sd R/c²) vs log n, 160→320 | sd(R)·n^{3/2} at 320 |
|---|---|---|---|---|---|---|---|
| 0.5 | 3.18 | 4.49 | 6.33 | 8.95 | 12.65 | 0.499 | 0.714 |
| 1 | 2.98 | 4.33 | 6.22 | 8.87 | 12.60 | 0.506 | 2.85 |
| 2 | 2.71 | 4.06 | 6.01 | 8.71 | 12.48 | 0.519 | 11.37 |

(Rows give sd(R)/c².) So **sd(R) ≍ 0.71 u² L²/n^{3/2}** while **c² ≍ 4u²/n²**, and sd(R)/c² ~ √n → ∞.
No constant C works, so (Lam) is false at L = 2. L = 1 is worse (exact rationals): Λ = (u/2)(1 + 1/(n−2N−1)) is a function of N,
c ≈ −u/n², and sd(R)/c² = 32, 59, 116, 229 at n = 20…160 (u = 1/2), i.e. ~ n.
**Mechanism (SKETCH).** At fixed N, Λ depends on the shape of S. To second order, Λ ≈ λ0 − cN + (2u/n)·P2, where P2 is the
number of degree-2 vertices of S (for L = 2, P2 = i − n + 2N, given N). P2 fluctuates at fixed N with sd ≍ m/√n.
That gives sd(R) ≍ u m/n^{3/2}. The same mechanism (adjacent pairs in S lower Λ by O(u/n) each) is present for every L ≥ 2,
so (Lam) should fail for all L ≥ 2, but only L = 1, 2 are computed.

## 3. Why this does not matter: exact identities (PROVED; CHECKED on (6,2), (6,3), (8,2))
(a) **E_μ[Λ | N = k] = u·E(T)_{k+1}/E(T)_k** for every L.
Proof: Σ_{|S|=k} w(S)Λ(S) = Σ_{|S|=k} Σ_{e∉S} w(S+e) = (k+1) Z_{k+1}, with Z_k = u^k E C(T,k).
(b) h is a function of N, so **Cov(R,h) = Cov(E[R|N], h)**. The shape fluctuations that break (Lam) drop out exactly.
(c) **κ_[3] = (2c²m/(1+c) + Cov(R,h))/(1+c)** exactly.
Proof: GNZ gives κ_[2] = Cov(Λ,N) = −c Var N (because R ⟂ N), and Var N = m + κ_[2], so κ_[2] = −cm/(1+c).
Cov(N,h) = κ3 − κ2 = κ_[3] + 2κ_[2]. Substitute into r96's κ_[3] = −c Cov(N,h) + Cov(R,h).
**Correction to r96 §2.** r96 listed "Cov(N,h) = O(m)" as an input. That is too weak: c·O(m) = O(uL³/n), which is larger
than L⁴/n² for L < n. Identity (c) removes the need for that input entirely; the linear part contributes exactly 2c²m/(1+c)².

## 4. The corrected inequality and what it gives (sufficiency PROVED)
**(Lam♯)** For u ∈ [u0, Y−1] and 2 ≤ L ≤ c0√n:
  |Cov_μ(E_μ[R|N], h)| ≤ C(u) L⁴/n²,
with the simplest sufficient form: sd_μ(E_μ[R|N]) ≤ C u² L²/n² together with sd(h) ≤ C m.
Inputs **(c♯)** |c| ≤ C uL/n and **(m♯)** m ≤ C uL² are also required.
**Claim (PROVED from §3(c)).** (Lam♯) + (c♯) + (m♯) imply |κ_[3](N)| ≤ C′(u) L⁴/n². Hence (log f)'''(1+u) = κ_[3]/u³ = O(L⁴/n²)
on [u0, Y−1], which is (T3).
NUMERICS (L = 2, n ≤ 320):
- sd(E[R|N])/c² = 0.22 → 0.35 (u = 1/2), 0.13 → 0.34 (u = 1), 0.11 → 0.33 (u = 2): bounded and saturating.
- κ_[3]/u³ · n² = 12.13, 12.12, 12.11 at n = 320. This matches r96 §5's x = 1 value L²(L−1)(5L−7) = 12. So (T3) holds at L = 2
  with a u-independent constant, as expected (L = 2 is already covered by r92c's (Z_R)).
- L = 1: sd(R)·n² → 0, so (Lam♯) holds there, while c² normalisation fails because c ∝ 1/n² is anomalously small.
  That is why (Lam♯) is normalised by L²/n², not c².

## 5. Why (Lam♯) is not proved here (honest)
By §3(a), E[R|N] = uρ_N − λ0 + cN with ρ_k = E(T)_{k+1}/E(T)_k. So (Lam♯) says: **the factorial-moment ratios of T are affine in
k, for k = m ± O(√m), to absolute error O(L²/n²)** (relative error O(1/n²)). This is a statement about the law of T alone. Given (c♯)
and (m♯), it is equivalent to the κ_[3] bound itself. The S-gas/Papangelou layer of r96 therefore adds nothing: everything beyond N
averages out exactly. A proof needs the second differences of k ↦ E(T)_{k+1}/E(T)_k to relative precision O(1/n²) at k ≈ m, i.e.
second-order factorial-moment asymptotics. That is r90 §3's "Taylor route", not a switching bound. r99's one-sided switching gives only upper bounds, and
§2 shows the S-level two-sided expansion r99 asked for is false at the order (Lam) needs.
**Recommendation.** Retire (Lam) and the S-gas route to (T3). Gap 4 is not an input to (R2*) (r95, r100). If κ_k bounds are still
wanted, the remaining routes are (Z_R) (r90/r92c) or a direct ρ_k asymptotic.

## 6. Not done
- No proof of (Lam♯), (c♯) or (m♯) for general L.
- The refutation is numerical (exact formula, n ≤ 320), not an asymptotic theorem. The √n rate is a fit plus a sketch.
- L ≥ 3 is not computed beyond r96's n ≤ 8 tables.

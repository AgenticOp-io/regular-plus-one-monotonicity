# r106: (Lam#) — ROUTE DEAD (it is (T3) restated; no independent content)

**Status: ROUTE DEAD.** (Lam#) is not proved, and it cannot be proved by this route: it is equivalent to the κ_[3] bound.
Script `v2/scripts/r106_lamsharp.py` (`python -I`, seconds, asserts pass). Only this note and the script were written.

## 1. Why it is a tautology (exact)
GNZ for the S-gas: (k+1)μ_{k+1} = μ_k Λ_k, with Λ_k = E[Λ|N=k] = u·E(T)_{k+1}/E(T)_k (r102 §3a). So the law of N is the birth–death
chain with rates Λ_k, and E[R|N=k] = Λ_k − λ0 + ck. (Lam#) says Λ_k is affine in k near m to absolute error O(L²/n²).
Affine Λ_k means N is exactly Poisson-like; the second difference of Λ_k is the entire content of κ_[3] (r102 (c) gives
κ_[3] = (2c²m/(1+c) + Cov(E[R|N],h))/(1+c)). r102 (c) is re-verified in exact Fractions at L=1 (n up to 160, three u).
So any proof of (Lam#) must give κ_[3] = O(L⁴/n²) directly — that is (T3), the thing we wanted. The S-gas layer adds no leverage:
the only S-level object, shape of S at fixed N, is what r102 showed is irrelevant (it averages out exactly) and what refutes (Lam).

## 2. L = 2 (types τ = (i,e,o1,o3,c))
Within the exact type model, E[R|N=k] is a ratio of sums over types at fixed N, i.e. again a ratio of factorial moments
E(T)_{k+1}/E(T)_k of the 2-factor model. Proving its near-affinity needs the same asymptotic expansion of those moments to
relative O(1/n²) as (T3). I found no cancellation that lets the type structure do this. The only L=2 evidence is r102's numerics
(exact formula, n ≤ 320): sd(E[R|N])/c² ≈ 0.33, κ_[3]n²/u³ = 12.1 → matches L²(L−1)(5L−7)=12. L=2 is already covered by r92c (Z_R)
anyway, so a type-model proof would add nothing new.

## 3. General L: the obstruction, with numbers
Precision needed: Λ_k ≈ uL(1+O(1)) while the bound is L²·L²/n², i.e. relative O(L³/n²·u⁻¹): at L=1 and n=160, u=1: λ0 ≈ 0.5,
Cov(R,h)n² = 6.8e-3, d²Λ n³ = 4.23. The second difference of Λ_k is ~4/n³ against Λ_k ≈ 1/2 — relative 1e-6·... i.e. one must
resolve Λ_k to relative O(n⁻³) pointwise at k≈m. A switching argument gives relative O(L/n) per step (r62/r67c: O(D/n²) per
M-preserving step, and r99's one-sided bounds only bound from one side); two-sided expansion at O(n⁻²) is what r102 §2 shows is
false at the S level (sd(R)/c² ~ √n at L=2, slope 0.50–0.52). The conditional-on-N version (Lam#) escapes that refutation only
by being equivalent to the unprovable-by-switching moment statement.

## 4. Numbers (script, L=1 exact, u=1)
n=20,40,80,160: Cov(R,h)n² = 1.2e-1, 3.7e-2, 1.5e-2, 6.8e-3 (→0); κ_[3]n² = 1.3e-1, 3.8e-2, 1.5e-2, 6.9e-3; d²Λ·n³ = 6.6, 5.1, 4.5, 4.2.
Cov(R,h) ≈ κ_[3] to within 1% (identity (c): the 2c²m term is lower order). L=1 therefore satisfies (Lam#)/(T3) trivially (m<1).
This is the only general-L-free check I can do exactly; L≥3 would need exact type models (r96 has n ≤ 8 only).

## 5. Verdict
Stop sending workers at (Lam), (Lam#), the S-gas or Papangelou route. Gap 4 (κ_k, k ≥ 3) stays open and is only reachable through
(Z_R) (r90/r92c/r103) or a direct ρ_k = E(T)_{k+1}/E(T)_k second-difference asymptotic. (R2*) does not need it (r95/r100).

## 6. Not done
No L ≥ 3 computation; no proof for any L beyond r92c's small-L range; §3's "relative n⁻³" is a numerical reading at L=1, not a theorem.

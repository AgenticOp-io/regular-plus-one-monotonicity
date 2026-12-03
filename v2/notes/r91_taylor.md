# r91: Taylor route for (R2*) gap 4 (real y) -- identity verified; the L^4/n^2 bound is NOT proved

Script: `scripts/r91_taylor.py` (`python -I`, asserts pass). main.tex untouched. Context: r90_gap4.md §3.

## 1. Identity (PROVED, checked exactly)
Let m(x)=E_x T, v(x)=Var_x T, tilt ∝ x^T, f(x)=E x^T. Then (log f)' = m/x, m' = v/x, v' = κ3^{(x)}/x, so
(log f)'' = (v−m)/x² = κ_[2]^{(x)}/x²,  (log f)''' = (κ3−κ2)/x³ − 2(κ2−κ1)/x³ = (κ3−3κ2+2κ1)/x³ = κ_[3]^{(x)}/x³,
where κ_[3] = μ3 − 3μ1μ2 + 2μ1³ is the 3rd factorial cumulant (μ_k = E_x (T)_k). Taylor with integral remainder at 1 gives
R_tail(y) = ∫_1^y (y−x)²/2 · x^{−3} κ_[3]^{(x)} dx, exactly the stated identity (the κ_k of r90 are factorial cumulants,
log f(1+u)=Σκ_k u^k/k!). NUMERICS check: (log f)''' vs κ_[3]^{(x)}/x³ at x=1,1.7,3 (<1e-12) and the integral identity at
y=2,3 (<1e-15) on exact ν_L⊗ν_L for (n,L) = (6,2),(8,2),(8,3),(10,2),(8,1),(10,1).

## 2. Small-n data (NUMERICS)
sup_{x∈[1,2]} |κ_[3]^{(x)}| / (L^4/n^2) = 5.5, 6.7, 5.1, 6.9, 5.9, 3.3 for the six cases (bounded, no blow-up), and x=1 values
κ3(1)/(L^4/n^2) = 1.5, 1.2, 2.6, 1.1, 0.4, 0.9. At y=3 the sup grows (≈ 2–3x), as expected from the x³ and tilted-mean growth.
n ≤ 10 is pre-asymptotic (r90 §4); this is consistent with, not evidence for, the C L^4/n^2 bound.

## 3. What is NOT proved (OPEN, sharpened)
No bound sup_{x∈[1,y]}|κ_[3]^{(x)}| ≤ C L^4/n^2 is proved. What Lemma P gives: for x ≥ 1 (so f(x) ≥ 1),
E_x C(T,k) = x^k f^{(k)}(x)/(k! f(x)) ≤ x^k Σ_j C(k+j,k)(x−1)^j E C(T,k+j) ≤ P(D)^{-1} x^k (eL²/2)^k e^{e(x−1)L²/2}/k!·(const),
i.e. each tilted μ_k is O(L^{2k}) up to the factor P(D)^{-1}e^{O(L²)}, hence κ_[3] = O(L^6)·e^{O(L²)}: the naive bound,
and it already loses the e^{O(L^2)} constant because Lemma P only has an upper bound on f.  The needed cancellation is the third
Ursell (connected) function of the shared-edge point process under the tilt:
  κ_[3]^{(x)} = Σ over ordered triples of distinct edges (e1,e2,e3) of the truncated correlation
  ρ3 − ρ2ρ1 − ρ2ρ1 − ρ2ρ1 + 2ρ1ρ1ρ1  (ρ_j = tilted j-point density of {e ∈ F1∩F2}),
and it is Θ(L^4/n^2) only if (i) pair correlations satisfy ρ2(e,e')=ρ1ρ1(1+O(L²/n)) for adjacent and disjoint pairs, and
(ii) the triple correction is of the same relative order uniformly in x∈[1,y]. At x=1 (i) is r67/r88-type input (exact pair
probabilities are forced by S_n-invariance, r90 kappa2_closed); the tilt makes ν⊗ν⊗(x^T) a Gibbs measure on pairs of graphs
with an attractive edge-overlap weight, and (i),(ii) under that weight are the new input. Using r88's one-edge weighted switching
would need a version with weight x^{|F1∩F2|} on the switched edges; not attempted here (no new switching proof in this round).
Also: (log f)''' bounded on [1,y] is implied by (Z_R) via r90 §1(b), and conversely sup_x κ_[3]^{(x)} = O(L^4/n^2) is a real-axis
statement strictly weaker than (Z_R), so it is the right target, but d/dx κ_[3]^{(x)} ∝ κ_[4]-type terms, so it cannot be
bootstrapped from x=1 data without a bound on κ_[4]^{(x)} (same difficulty one order up).

## 4. Status
(R2*) gap 4 remains OPEN. Reduced statement: (T3) sup_{x∈[1,y]} |κ_[3]^{(x)}(T)| ≤ C(y) L^4/n^2 for L=o(√n), equivalently
tilted pair/triple edge-overlap decorrelation with relative error O(L²/n) uniformly in the tilt x ≤ y.

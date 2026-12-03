# r109: referee report on r102 ((Lam) refutation, exact L=2 S-gas, identities)

**Verdict: CONFIRMED WITH FIXES.** Every exact claim of r102 reproduces independently; the fixes are wording/scope, none changes a conclusion.
Script: `v2/scripts/r109_referee_r102.py` (`python -I`, ~70 s, exact `Fraction`s, all asserts pass). I also re-ran `r102_lam.py` unchanged (`python -I`, all asserts pass, numbers in the r102 tables reproduce).

## What was checked (independent code, not imported from r102)
1. **W(S) formula.** Own implementation of 2^c i!e!o1!o3! [x^..] ((1-b)^2-a^2)^(-1/2) e^{-b-x_I^2/2+2x_O3} (truncated multivariate series, Fractions) vs brute-force count of ordered disjoint PM pairs (M1,M2) with S ⊂ M1∪M2:
   n=6 (all 1546 S, 12 types), n=8 (all 127 667 S, 29 types), n=10 (514 080 pairs; 54 types, 2 random S per type, numpy count, also checks type-invariance). All equal.
2. **11 transitions + multiplicities.** For every S at n=6, 8 and one S per type at n=10: the multiset {type(S+e): e∉S, p(S+e)>0} equals the claimed `moves(τ)` (counts included). Exact.
3. **Support.** n=6, all 2^15 edge subsets: p(S)>0 ⇔ type valid and W>0 (see Fix 1).
4. **Identities (2),(3),(4), exact rationals**, tables (6,2),(6,3),(8,2), u∈{1/3,1,2}: GNZ mean EΛ=m; E[Λ|N=k]=u(k+1)a_{k+1}/a_k = u E(T)_{k+1}/E(T)_k; Cov(R,h)=Cov(E[R|N],h); κ_[2]=−cm/(1+c); κ_[3]=Cov(Λ,h)=(2c²m/(1+c)+Cov(R,h))/(1+c). All hold as exact equalities. Algebra re-derived by hand: Cov(N,h)=κ3−κ2=κ_[3]+2κ_[2]; κ_[2]=−c·VarN with VarN=κ_[2]+m; substitute into κ_[3]=−c Cov(N,h)+Cov(R,h).
5. **Same R as (Lam) in r96/r99.** r102's `stats_from` and mine use the identical definition: weights μ_u(S) ∝ u^|S|p(S)², Λ(S)=u Σ_{e∉S}p(S+e)²/p(S)², Λ=λ0−cN+R with the μ_u-weighted LSQ fit (asserted E R=0, Cov(R,N)=0). At (8,2,u=1/3) the LSQ c is within 2% of r96's closed form c_pair=u[2(L−1)(n−1)−L²]/((n−1)(n−3)) (r96 quotes .0865 vs .0857). So the refuted quantity is literally (Lam) of r96 §2/r99 §2 (same u, same normalisation, R centred and N-orthogonal). r96's own script is not in this worktree; I compared against the definitions in the notes.
6. L=1: Λ(N)=u(n−2N)/(2(n−2N−1)) satisfies GNZ exactly (n=8,12).

## Findings
- **F1 (minor, r102 §1, "p(S)>0 iff S has max degree ≤2 and no odd cycle").** Incomplete: need also completability. n=6: 90 valid-type S have W=0 (e.g. a 4-cycle plus 2 isolated vertices; the 2 leftover vertices cannot join). r102's *code* is fine (`logW` returns None for W≤0, and `moves` targets with W=0 drop out), and the formula gives W=0 there (checked). Fix the sentence: "p(S)>0 iff the type is valid and W(τ)>0". Affects only types with O(1) leftover isolated vertices; irrelevant for large n.
- **F2 (minor, wording, §1 "CHECKED").** r102's n=8 check is over the brute-force table, which is exactly what I redid; the n=10 check is new here. The type-invariance of p(S) (S ↦ τ) is also confirmed at n=10.
- **F3 (scope, §2).** The refutation is numerical on an exact formula: n ≤ 320, exponent 0.50–0.52 over n=160→320 (reproduced). It is *not* an asymptotic theorem, and the claim "should fail for all L≥2" rests on a sketch (§2 Mechanism). Also (Lam) is refuted only as normalised by c²; sd(R)n^{3/2} is flat (2.85 at u=1, 11.4 at u=2, ratio 4=u²), which supports sd(R)≍u²L²n^{-3/2}. The note says all this; I only flag that the headline "REFUTED" should read "refuted at L=2 (numerically, n≤320) and L=1 (exact)". The L=1 case is exact, but there c∝1/n² is anomalously small, so L=1 is a weak witness; L=2 is the real one.
- **F4 (not an error, important reading, §4).** Cov(R,h) itself does not blow up: Cov(R,h)·n² = −1.2, −2.7, −3.4, −3.7, −3.85 (u=1, n=20…320), same order as κ_[3]n²≈12.1 and still drifting. So r102's claim "sufficient but not proved" for (Lam♯) is correct, and Cauchy–Schwarz sd(R)sd(h) (order n^{-3/2}·m) is indeed too weak, which is exactly why (Lam) fails while (T3) survives. At L=2, κ_[3]/u³·n² = 12.12 at n=320 (u=1; 96.9/8 at u=2) vs r96's 12.
- **F5 (§4 sufficiency).** Checked: with |c|≤CuL/n, m≤CuL², sd(h)≤Cm, sd(E[R|N])≤Cu²L²/n² one gets |κ_[3]|≤(2c²m/(1+c)+sd·sd)/(1+c) = O(u³L⁴/n²), needs 1+c bounded below (true for c≥0 small and c∈[−1/2,·]). The "(Lam♯) ⇔ (T3)" equivalence follows from the exact identity given (c♯),(m♯) (as r102 says); it is not an independent route. r102's §5 recommendation to retire the S-gas route is justified.
- **F6 (nit).** r102 table row header "slope … 160→320" for u=0.5 is 0.499; my rerun matches (0.499/0.506/0.519).

## Not checked
- The large-n (n up to 320) EGF labelled-structure counts and float W evaluation: relied on r102's own pass (its n=6,8 full-pipeline agreement with brute force and float-vs-rational test); I did not rebuild them. The brute-force and formula checks above cover W and the moves, which are the only inputs besides the counts.
- No L≥3 gas beyond n≤8 tables; r96's script absent here.

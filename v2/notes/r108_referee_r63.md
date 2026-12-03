# r108: adversarial referee report on r63 (per-factor bound |ln Z − F2| ≤ K(ω)Λ³/n²)

Script: `v2/scripts/r108_referee_r63.py` (`python -I`, stdlib only, all asserts pass). Nothing else edited.

**Verdict: SOUND WITH FIXES.** No fatal error. One false-as-written numerical inequality (Chernoff exponent 0.0271), a few
cosmetic constant/range slips, and several unwritten monotonicity steps. The Penrose/Mayer part is standard and I re-derived it.
The downstream citations (r88, r94, r95, r100) use r63 inside its hypotheses.

## Findings

| # | Where | Issue | Severity | Fix |
|---|-------|-------|----------|-----|
| 1 | r63 §4(T), first range k ≤ n/8 | Claims P_k ≤ e^{−0.0271n}. Chernoff P(Γ(a)<x) ≤ exp(a−x−a ln(a/x)) at a=3n/8+½, x=n/4 gives exponent −0.02705n−0.2, so e^{−0.0271n} is **not implied** once n ≳ 4·10³, in particular at n0 = 6·10⁴ω². (Chernoff is not tight, so the claim may be true, but it is not proved.) | fixable | Use 0.027. Then T ≤ e^{2ωΛ/3−0.027n}+(n/2)e^{−0.0885n}, and e^{−0.019n} still follows at n≥n0 (checked: −0.027n+(2/3+1.04)n/245+ln 4n ≤ −0.019n). |
| 2 | r63 "Standing range" | n0 = 6·10⁴ω² gives √n ≥ 244.9ω, not 245ω (245² = 60025). All derived constants (ρ0 ≤ 0.045, ωΛ ≤ n/240) still hold at 244.9. | cosmetic | State n0 = 245²ω² = 60025ω². |
| 3 | r63 §3 | "Result" evaluates C3(n) at four n only (1e4, 5e4, 1e5, 1e6); monotonicity between not written; the n>10⁶ tail relies on 4B/κ³ n⁵ decreasing (true, explicit: 4018.8(1−5/n)^{-3}) and ε, M1³ corrections decreasing (true, ε is super-exponentially small). I re-evaluated the same quantities at n=1e4, 6e4, 1e6 independently with exact formulas: κ ≥ 0.192(1−5/n)n³, B ≤ 7.12n⁴, mode shift ≤ 0.053/n, d ≥ 0.19/n, 4B/κ³·n⁵ ≤ 4025. | cosmetic (gap in write-up, not in truth) | Add one line: M1,M2,M4 are explicit rational functions of n times (1+O(1/n)); all three correction terms are monotone for n≥10⁴. |
| 4 | r63 §3 Lemma, M1 | The lemma divides by κ where the argument gives |k·EY| with k=V''(m)≥κ. Fine (k ≥ κ), but the text says "|kEY| ≤ …" and then states M1 with 1/κ without saying k≥κ is used. | cosmetic | Add "since k ≥ κ". |
| 5 | r63 step (C) | The Jensen lower bound uses Eτ² ≤ 2EY²+2δ², giving A0(M2+δ²); fine. But the δ² term constant "1.6ω³Λ³/n²" is a loose upper bound on g0Λ²(2.8ωΛ+4)²/n³ (which is ≤ 0.26ω³Λ³/n² in range); true, just not derived. | cosmetic | none needed. |
| 6 | r63 combine, (K) | The term a(κ1^J−q1) is not listed in the final sum (only a²κ2 term is). It is ≤ 1.6ω√n e^{−0.0057n}, negligible. Also e^{−0.0057n} is just under the √(e^{−0.01157n}) rate from Cauchy–Schwarz (e^{−0.00578n}); OK. | cosmetic | add to the e^{−cn} bucket. |
| 7 | r63 §5 Proposition | The statement "K(ω)=125ω³+50ω²e^{2ω²}" is correct given the ω² e^{1.95ω²} term of (C) (checked for ω=1,1.5,2,4,9: 7.8ω²+40.6ω²e^{1.95ω²} ≤ 50ω²e^{2ω²}). The e^{ω²} factor comes from A0ℓ² ≤ g0/4; r100's Lemma K′ (Λ ≤ √n/ω ⇒ K_p=125ω³+294ω²) is correct arithmetic (40.6e^{1.95}+7.8 = 293.2 ≤ 294). | none | — |
| 8 | r94 Lemma Ref (i),(iii) | r94 writes the host as F0∪U with weight a on F0 and −1 on U. r63's weight convention is x−1 on **F\U**, −1 on U. This is consistent only because r88-admissible F0 satisfies F0∩U=∅, and U♯ avoids F by construction (Dirac), so H1=F0∪U and H2=F∪U♯ are edge-disjoint unions. r94 does say both, but not at (i)/(iii). | cosmetic | Add "F0∩U=∅, F∩U♯=∅" to r94 (iii). |
| 9 | r94 (iii) hypotheses | Hosts have Λ ≤ 3L−1 ≤ √n (L ≤ √n/3), ω=max(|a|,1) ≤ 2 for y∈[1/2,3], n ≥ 10⁶ ≥ 6·10⁴·4. U-hosts have ω=1. α(ω)=35K(ω)+2K(1): (3L)³+(2L)³=35L³ ✓ with two K(1) hosts of degree ≤L ✓. All inside r63's range. | none | — |
| 10 | r95 Lemma Link / Lemma F | Link: hosts U_j, U♯_j are (j−1)-regular, ω=1, Λ=j−1 ≤ √n, n ≥ 6·10⁴ ✓; Δ_L=K(1)L²(L−1)²/(2n²) ✓ (Σi³ = L²(L−1)²/4). Lemma F: Λ = L+j−1 ≤ 2L−1 ≤ √n needs L ≤ √n/2, given L ≤ √n/3 ✓. j=1 gives Λ=0 (empty U), where r63 requires Λ≥1; trivial (ζ(∅)=1). | none | note j=1 explicitly. |
| 11 | r100 Lemma K′ | Needs Λ ≤ √n/ω for all hosts. Hosts have Λ<3L ≤ √n/ω requires L ≤ √n/(3ω); r100 states this regime (L ≤ √n/(3ω)). OK. | none | — |

## What I re-derived (all correct)

- **Mixture identity** E[t^k] = ∏(n+1−2i)^{-1} = q_k, k ≤ n/2 < a_G (exact Fractions, n=8,10,13,40), and q_k = P(S⊂M) for perfect matchings of K_n (brute force n=6,8).
- **Penrose/Mayer.** Ξ=Σ_S∏tw_e is a hard-core gas with edges as polymers, incompatibility = share a vertex (incl. equal). Penrose's tree bound |φ^T| ≤ #trees; counting tuples compatible with a labeled tree gives ≤ mΔ^{k−1}; k^{k−2}/k! ≤ e^k/k². So |c_k| ≤ (m/Δ)(eΔω)^k/k², with Δ=2Λ−1, convergent for ρ=eΔωt<1. Identity Ξ=e^Φ on [0,2/n]: series converges on the disc, Ξ polynomial, equal for small t, identity theorem ⇒ equal on ρ<1, so Ξ≠0 there. Fine. The k=1 term is exact (no e), which is why Φ′ has the factor 1+eρ/(2(1−ρ)); I checked this.
- **Exact check** of the cluster bound on small hosts (cycle8, K44, K5, random graphs; weights in {−1, x−1}, x−1∈{−1,1,2,−½}): c1=Σw, c2=−½Σs_v²+½Σw² (the F2 formula r94/r95 use), |c_k| ≤ bound for all k up to deg+6, and the Φ, Φ′, Φ″, R3 bounds of §2 at ρ ≤ ½.
- **Constants** g1 ≤ 0.535, g0 ≤ 7.77, sup|Φ| ≤ 1.04ωΛ, R3 coefficient 4.8, ρ0 ≤ 0.045, 701g1³ ≤ 107.5, 107.5+1.6+4.8+8.4 ≤ 125, window Chernoff exponents 0.0228 / 0.0115, tail base 118.2→e^{−0.0885n}.
- **Tilted-κ3 lemma**: re-proved by hand (integration by parts; boundary terms ≤2εℓ^j; V'(m)=0 and mean value) and tested the M1..M4 and |κ3| bounds on three independent convex potentials by fine quadrature (assert-pass). r63's V″, V‴ monotonicity on J, κ, B, mode shift, d checked for n=1e4, 6e4, 1e6.
- **Whole proposition** at huge n: exact Z=Σ_S∏w q_|S| for K44/K5/cycle8 hosts at n=10⁶, 4·10⁶ with Λ=2..4, ω up to 2: |ln Z−F2| ≤ K(ω)Λ³/n² holds (very loosely; true error ~10⁻¹⁶ at n=10⁶ for K44 with all −1, decaying ~n⁻³ there).

## Not checked

- Whether r36/r52 consume exactly "Λ ≤ 2L for each of the L factors" (r63 itself marks this OPEN, as taken from r36).
- r63's Chernoff-vs-exact check beyond n ≤ 10⁴ (mpmath won't converge); the Chernoff bound itself is a theorem, so no gap.
- Sharpness. K(ω) is astronomically loose; irrelevant for soundness.
- Penrose's inequality itself is quoted (standard, Penrose 1967; Friedli–Velenik Ch. 5), not reproved. The k=1,2 coefficients are verified exactly, and the general bound holds on all test hosts.

## Net

(R2*) chain: r94 → r95 → r100 may keep citing r63. The only edit needed is Finding 1 (replace 0.0271 by 0.027); it does not change any constant downstream (K, K_p, α unchanged).

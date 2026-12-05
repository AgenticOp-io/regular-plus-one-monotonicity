# r182 referee: thm:long-step chain assembly

Verdict: **sound with fixes.** Fixes made in main.tex (proof of thm:long-step only). No claim was downgraded.

## Scope
Statement and proof of thm:long-step (main.tex ~l.543), with Prop:chain-budget, Cor:window-criterion,
Cor:long-step-all-L, Thm:long-from-flat, Thm:factor-moment-sparse/-sqrt, Thm:mllt-sqrt, Thm:matching-linear-rate,
Lem:matching-cumulant, Thm:deletion-below-sqrt, Thm:plus-one-recorded.

## Checks
1. **Kernel composition.** Gluing is by conditional draws, so the marginals are preserved and containment is
   transitive. The constant-L case composes L plus-one couplings; the L->inf case and the window case glue
   maximal couplings with uniform marginals. All correct.
2. **Empty-step bound (EZ>0).** Prop:chain-budget needs EZ^± > 0. For matchings this holds because the union of D'
   factors of a 1-factorization of K_n is D'-regular and contains a perfect matching. Correct.
3. **Chain marginals.** The H-marginal of the uniform pair law is proportional to the number of l-regular spanning
   subgraphs of H (l-factors), so dTV <= (1/2)sqrt(v+). The G-marginal is proportional to the l-factors of the
   complement, which is uniform of degree n-1-D_{i-1}, so dTV <= (1/2)sqrt(v-). Correct. The mixed Cauchy-Schwarz
   step is correct.
4. **Uniformity of constants.** Cor:long-step-all-L: 2L terms with 1/2 factor give L*sqrt(C_c)/n. C_c depends only on c
   (IM25 uniformity, r205). Degrees D' in [d+1, d+L] satisfy min(D', n-D') >= c(n-1) >= (c/2)n, as needed. Correct. The
   O_c constant is asymptotic (n >= n_0(c)); the statement's C_c L/n is read that way.
5. **Window L ~ sqrt n.** Cor:window-criterion: q steps of length ell in [ell, 2ell), budget q*o(ell/sqrt n) = o(L/sqrt n)
   = o(1) only for L = O(sqrt n). This matches its hypothesis. The window is covered only via ell=1 (matching,
   conditional on IM25). Remark:long-step-window keeps the unconditional window open below C_0 sqrt n. Consistent.
6. **Cited scripts, run with `python -I`:** r197_tilted_bulk_checks.py (all passed; item 4 reports the omega-dependent
   bounds that motivate C_0), r198_second_diff.py (asserts passed), r200_matching_cumulant.py (ok; cited only as an
   illustration), r202_referee_check.py (ok). None of these is used as a proof step.
7. **Build.** pdflatex, two passes: 0 errors, 0 undefined references, 136 pages.

## Gaps found and fixed (main.tex, proof of thm:long-step)
- (a) The proof did not say why it suffices to treat three kinds of sequence (each claim is 1-o(1) along a sequence).
  Added the subsequence sentence.
- (b) The statement's conditional every-L clause (O(L/n) under IM25 Thm 1.2/1.3) had no pointer in the proof. Added
  a closing paragraph pointing to Cor:long-step-all-L.
- (c) The L-constant case rests on thm:plus-one-recorded, which is recorded from the companion paper and not
  re-proved or re-checked here. Marked it as such in the proof.

## Residual caveats (not fixed; stated as is)
- The unconditional part of thm:long-step rests on the companion paper (plus-one, L constant), Gao20 (not used at
  linear degrees), and the r197/r198 proofs of mllt-sparse/mllt-sqrt (refereed in r201). Nothing here rests on
  Monte Carlo or numerics.
- The every-L clause and the window closure rest on IM25 Thms 1.2/1.3 (unrefereed input; r205 uniformity and
  existential constants). Conditional, as labelled.
- C_0(c) in Thm:mllt-sqrt is existential. The window below C_0 sqrt n stays open (Remark:long-step-window (1)-(3)).
- Lem:matching-cumulant is proved in the paper by a counting sketch (spanning-tree / crude entry bounds). This
  referee did not re-derive it line by line; r202 is the prior referee read.
- Dn, Ln even: automatically true since n is even; harmless redundancy in the hypotheses.

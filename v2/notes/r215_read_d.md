# r215 read D: main.tex lines 8600-end (referee)

Full read of 8600-11225 (end of file). Labels checked with `v2/scripts/r215_labels.py`: 266 labels, 995 refs, 0 missing. Build (pdflatex, two passes): 0 errors, 0 undefined or multiply-defined refs, 136 pages.

Spot re-derived (by hand, exact where stated): interval/switch counts (prop:host-switches, n=6 and n=3 checks); prop:iii-two-sided identity a = I_low + c_n - I_surv; prop:integral-a identity 1/N = int_1^inf 1[N<u] u^-2 du; prop:iii-weighted-tail split; Dn/2 switch arithmetic; prop:near-disjoint-miss exponents; prop:azuma-miss exponent; prop:sprinkle-posterior-gap variance ratio leading term eps/(1+eps); prop:triangle-proxy conditional ratio and the limit (1+eps)/(2+eps); lem:peel-from-factor and prop:peel-transfer-threshold (Minkowski step); lem:size-bias (a)-(c); the Gao20 principal-term expansion -n/(2 delta) + O(n/delta^3) in prop:overlap-mass (exact to O(d^-2)); lem:residual-window-means exponent n log(n/delta); thm:long-matching-into-dirac (exact uniformity by S_n-invariance plus transitivity on perfect matchings: valid); cor:unconditional nesting coupling (valid, modulo the fallback for D<n/2 noted below); C6/2C3 switch count (three, valid).

## Fixed in place (small; 9 edits, range 8600-end)
1. ~10346 conj:residual-factor-sharp status: "Theorem thm:sharp-rate-short" -> Proposition, conditional on its error budget (r214d turned it into a Proposition).
2. ~10407 prop:residual-two-gaps / BIM-length sentence: m/sqrt(delta) = Theta(d^{1/6}(log n)^{1/3}) -> Theta(d^{1/18}(log n)^{4/9}) (the proof already had the latter).
3. ~10379 prop:residual-sharp-bim proof: delta^3 = Theta(d^2 log n) and m^2/delta^3 = Theta(1/d) were wrong; now delta^3 = Theta(d^{8/3}(log n)^{1/3}), m^2/delta^3 = Theta(d^{-5/3}(log n)^{2/3}) (the statement already had this).
4. ~10182 prop:residual-degree-conditioned: delta(d+delta)^2/n was printed as Theta(d^{8/3}(log n)^{1/3}/n) (that is delta^3/n); now Theta(d^{26/9}(log n)^{1/9}/n). The stated range d=o(n^{9/26}(log n)^{-1/26}) is correct for this.
5. ~10845 Program: "The mid-window rate fails for every linear density" contradicted the r185 retraction (and ~11028); now "earlier claim ... is withdrawn; weight -2 residue vanishes".
6. ~10983 Program: removed narration "(round r145)".
7. ~11017 Program, Theorem factor-moment: "Settled." now carries the caveat that the below-sqrt half rests on thm:linear-below-sqrt, whose tail beyond kappa L^2 is open (r214 item 3).
8. ~10197 cor:residual-moment-m1: "(extended to exact g)" was an unproved step; now marked conditional on prop:residual-nearly-regular-matching.
9. ~9611 prop:switch-not-bulk: stray sentence fragment "E[log(1+X)]=O(log D) ..." removed; the following "the bound" now follows a complete sentence.

Build after fixes: 0 errors, 0 undefined refs, 136 pages.

## Open issues (not fixed)

### HIGH
1. prop:residual-nearly-regular-matching (~9935-9968): the proof says the eps_n error "tracks the relative shift of the McKay/Gao principal term between g and the constant sequence delta". lem:residual-window-means (~10075) shows that same principal term moves by exp(Theta(n log(n/delta))) between delta1 and (delta+2)1. A uniform O(eps_n) error is therefore not justified and looks inconsistent with that lemma. The proposition is conditional on an assumed extension of Gao20 Thm 6 (stated), but the error explanation must be fixed or the claim weakened. It feeds cor:residual-moment-m1 and prop:residual-to-peel-weight. Needs maths, not a text edit.
2. thm:linear-below-sqrt (~6780): open tail K > kappa L^2 (r214 item 3, still open). thm:factor-moment (fixed caveat) and the below-sqrt range of thm:long-step (~11041) rest on it. Remains open.
3. Cross-ref, outside my range (r212a high 1, still in the text): thm:long-sparse-near-complete (~935-955) says "contiguous" and then "up to total variation o(1)". Contiguity does not give TV. The program paragraph (~11054) still says the theorem "settles" the regime.

### MEDIUM
4. prop:switch-iterated (~9653-9678): "branches by at most X=O(D^4) at every step" is a uniform degree bound over all factors on the path. prop:host-switches only proves concentration of the switch count from the forced factor G_0 in expectation. The depth-k bound is therefore unsupported as written.
5. prop:switch-not-bulk (~9608-9651): "the target is exponentially small" rests on log(|Omega_D| p^{Dn/2}) being large, which is never computed. The displayed identity log((1+eps)D/n)+log(n/D)=log(1+eps) is trivially true and does not establish it. The negative conclusion needs that asymptotic or a citation.
6. Heuristic propositions labelled as propositions: prop:near-disjoint-miss, prop:indep-indicators-kill, prop:azuma-miss (Azuma exponent uses E[p^{-K}] from the same independence approximation), prop:triangle-proxy (the step |Omega_T| ~ |Omega_D| pi^3 is "configuration-model asymptotics", uncited). Suggest relabelling as heuristics (or "Remark, heuristic") so they are not read as theorems.
7. thm:tv-regular-host (~9446): relies on McK85 Thm 4.6 "as quoted in Gao21; not re-read in McK85" (stated), and on thm:growing-degree-factor for Var N/(EN)^2 -> 0 (which carries r214's open rate). Its displayed bound exp(sum x^k/2k)-1 is not derived from the Var bound in the text.
8. thm:tv-planting (~9413-9444): the "dTV(Q,P) -> 1 unconditionally" step assumes the planted edge-count shift (1-p)Dn/2 with no derivation; checked only at n in {6,7}.
9. thm:residual-matching-constrained (~10010-10072) and thm:residual-factor-fixed (~10294): proofs end "Lemma laplace of PlusOneV1 returns ..." (and "Lemma ratio-error of PlusOneV1"). The analytic core is delegated to the v1 companion. Needs the v1 lemma statements checked before these can be called proved here.
10. Stale constant: prop:residual-nearly-regular-matching (~9821) has eps0 = Theta((log n/d)^{1/3}) "at the process-optimal rate", while prop:residual-sublinear, rem:residual-unconstrained, prop:residual-degree-conditioned use eps0 = (log n/d)^{1/9}; the Program refers to a "rate-1/3 residual". Author to decide which constant is meant; not changed.
11. thm:kcycle-r68 (outline env, ~10692-10703): explicit constants, self-described as unrefereed. Labelled as an outline, so acceptable, but any cited use should carry "conditional".
12. rem:rounds-r52-r60, rem:rounds-r61-r63, rem:rounds-r62-r68 (~10581-10740): about 160 lines of round-by-round narration (round IDs, "refereed in r108", "checked by hand", the r65 "wrong identity" history). Strong cut candidates; the mathematical status should be one short remark each.
13. Unconditional section, thm:unconditional-matching-gap-all (~11085): for D < n/2 the uniform marginal of M needs a fallback for the failure event (e.g. an independent uniform matching). The proof says "M is exactly uniform in both cases" without stating the fallback. Add one sentence.
14. prop:peel-transfer-threshold (~10543-10563) closing "In particular ... upgrades ... throughout n^{1/2}=o(L)=o(n) ... past the n^{1/3} barrier": conditional on the exceptional-set hypotheses, which rem:fjs-not-flat says are not available. The sentence reads as unconditional; reword.

### LOW
15. lem:peel-from-factor (~10495-10505): "Taking F to be all L-regular graphs ... D(F) >= m >= 1 for every L-regular F": not true for non-1-factorizable L-regular graphs; the clause is vacuous or false. Drop it.
16. prop:iii-as-tail (~8930-8934): the erratum narration "(The displayed bound ... was wrong ...)". Cut.
17. prop:nm-not-flat (~9722-9733): counts 16588 and 7080 have no script cited. Add the script name.
18. prop:overlap-mass (~10264-10291): Gao21 Cor 15 / Lemma 18 cited for the location of the second-moment sum; the expansion itself was checked (see above).
19. Program paragraph (~10924-10930): "Together they would imply Conjecture config-split (the second and third fail as literal identities...)" reads as if the implication holds; the sentence should say the route is blocked.
20. rem:residual-unconstrained (~9872): \ref{prop:bim-residual-scale} points at a Remark with a prop: label; \ref{lem:sparse-package-residues} and \ref{prop:bim-residual-scale} are Remarks. Rename labels to rem:.
21. ~10418 "Proposition~config-loops of PlusOneV1" and similar: unresolved text references to the v1 companion. Acceptable, but use \cite-style for consistency.
22. prop:mid-window-residue (label at ~476) is a \begin{theorem} environment with a retraction. Consider a Remark environment.
23. rem:rounds-r61-r63 (~10651): "The argument was refereed in r108 (sound ...)". Internal round reference; cut.
24. Program (~10824-10826) "Version 1.0 is sent. This manuscript is the bar." narration; cut.
25. thm:factor-rate (~11025): "rate o(L^3/n^3)" not cross-checked here; consistency with the r61-r63 rates not verified.

## Counts
HIGH 3 (1 maths, 1 open from r214, 1 cross-ref), MEDIUM 11, LOW 11 (25 items). 9 in-place fixes. Build 0 errors, 0 undefined refs, 136 pages.

## Not done
Did not re-derive thm:linear-below-sqrt, thm:growing-degree-factor, or the v1 lemmas (laplace, ratio-error, residual-sharp); they are cited and checked only where noted above.

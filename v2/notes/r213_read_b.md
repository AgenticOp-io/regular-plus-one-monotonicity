# r213 read B: main.tex lines 2500-5855 (as of bd27cbe)

Line numbers refer to bd27cbe (before my edits). Build after edits: 136 pages, 0 errors, 0 undefined refs.
No gap found that breaks a result the paper claims as proved. Checked by hand and found correct: Lemma two-factor-identities
(entropy chain rule, det Sigma_2/Sigma_3), Lemma mllt-far (a)-(c) constants, Lemma edge-cumulants covariances gamma(P,P'),
Lemma matching-cumulant Claims A-C and Steps 1-3 (counting exponents, Taylor remainders), Cor matching-rate-reduction (i) with k=1.

## Fixed in place
- 3147-3149: `\ref` destroyed by a stray carriage return ("Lemma~<CR>ef{lem:decomp-overlap}") in Prop peel-cubic-gap proof. Restored.
- 2713-2714: "the conjecture remains open" (Theorem factor-moment is proved) -> now says Thm peel-second-moment does not reach L > sqrt n.
- 2788: "No such expansion is carried out here" -> points to Prop peel-cubic-cancels (conditional).
- Rem no-l2n (2849, 2868): "not proved here for several colours" / "Theorem factor-moment is the statement C->1" -> points to Thm mllt and Thm factor-moment-conditional.
- 3116-3119: "closing that gap is ..." now also names Prop peel-cubic-cancels and Outline peel-second-moment-sqrt.
- 4951: "ordered peel past n^{1/3} stays open" -> "not proved unconditionally; conditional range c' sqrt n is the Outline".
- 3655-3663: Cor long-step-all kept its window exclusion with no pointer to cor:long-step-all-L (r200); pointer added.
- "Proposition~\ref{prop:mid-window-residue}" (7 places in range) -> "Theorem" (the environment is a theorem).
- Narration cut: r194/r196 annulus history (4170-4173), "former choice 8s+48" (4264), "r201: printed at least 8" (4297), r198/r196 pointers and the whole superseded proof of lem:sparse-second-diff (4520, 4562-4607), "conjecture from r181 to r193" (5114), "stated as hypothesis in r193" (5550).

## Open items (not fixed)
Severity: H = a proved-labelled statement whose proof is incomplete or conditional without saying so; M = should be fixed before circulation; L = cosmetic.

H: none.

M1. Cor factor-rate-sparse (4910-4926). The proof says Lemma sparse-second-diff "upgrades the error ... from O(n^-1 a^-2) to O(n^-1 a^-1)". Theorem mllt-sparse as stated only has error O(n^-1 a^-2) in N_m. The upgrade needs the intermediate form N_m = prefactor * exp(Re h_m + O(n^-9/8)) (Step 5 and Step 6 give it, error e^{-Omega(n^{2 eps})} + n^-9/8 + far region e^-n) cited explicitly. Add one sentence stating that form (or state it in thm:mllt-sqrt with o(n^-1 a^-1) instead of o(1)).
M2. Four lemmas phi6-varw-delta, c35-delta, k3xxw-delta, k4-delta (4609-4761) and rem factor-rate-mid-obstruction, sparse-package-residues: labelled Lemma but c35/k3xxw/k4 are "verified at points, not proved" (their own proofs say so), and since r198 nothing uses them (lem:sparse-second-diff uses prop:mid-window-residue). phi6-varw-delta is exact symbolic but equally unused. Demote to remarks or cut; as lemmas they overstate.
M3. Lem containment-ratio (3002-3042), Cumulants paragraph: "averaged over S_n as in IM25 Thm 2.5" is applied to a fixed non-symmetric host X. N(X) itself is not averaged; the claim that the S_n-average of the covariance comparison controls the comparison for each X needs one line (the average is over relabelling of indices inside one cumulant expression, and rem:peel-sqrt-depends asserts this, r116). Uniformity in (F1,F2) rests on that assertion. Worth a referee pass against IM25 Thm 2.5.
M4. Prop peel-cubic-cancels (3153-3230): kappa_2 closed form -L^3/n+L^2/n+O(L^4/n^2) "agrees with exact enumeration at (n,L) in {(6,2),(6,3),(8,2),(8,3)}" and the three A,B,C(x) coefficients are "sympy identities". The derivation of kappa_2 for nu_L is not in the paper (only "adjacent pairs -2, disjoint +1"). The cubic cancellation is therefore supported by a symbolic identity plus 4 enumerated points, not a written proof. Conditional on (R2*) anyway. Either write the two-line count or label as computer-checked.
M5. Outline peel-second-moment-sqrt and Rem r2star-status (3232-3296): conditional on r88 hand steps "which no one has refereed" and on interval arithmetic that checks only given those steps; n_IM(c) uncomputed. Labelled "Outline", which is right; Cor peel-flat-sqrt is labelled conditional. Fine, but the Remark title/intro says "(R2*) is proved modulo ..." while the Proposition peel-cubic-cancels statement says "if (R2*)". Make the two read the same (say "proved modulo unrefereed r88 steps" in the proposition's last sentence).
M6. Lem containment-ratio / Thm peel-second-moment-third use McKay-IM25 constants "n large" with no explicit n_0 and an existential constant; fine, but state it once (r205 says existential, uniform over 4 hosts; that is stated for r193 hosts, not for the hosts F1 u F2 here; Prop im-containment does state uniformity).
M7. Cor matching-rate-reduction (i)/(ii) (5704-5716) says "for a fixed k". The proof step "(1+T)^k/n^2 <= C(1+T)" holds only for k<=3 (T<=n/2); (ii)'s analogue only k<=2. Only k=1 is used. Restrict the statement.
M8. Thm mllt-sqrt (4843-4880): statement has error o(1) in the exponent, while its use in cor:factor-moment-sqrt is fine. Same remark as M1 if a rate is ever wanted at L ~ sqrt n.
M9. Rem factor-rate-mid-obstruction, mllt-status final sentence (4949): "leaves only O(n^-1 + n^-2 a^-3), conditionally" — conditional on what is not said, and the weight -1 remainder proved is O(n^-1 a^-1), not O(n^-1). Rewrite or cut.

L1. Round-history narration still in range: Rem rounds-r32-r38 (3414-3476, ~60 lines of r32..r56 history, some marked "sketch/numerical"), Rem rounds-r40-r41 (3478-3517), Rem weak-law-false (3519-3542), Rem matching-linear-rate-heuristic (5118-5197, a retracted proof, 80 lines), Rem r193-status (5734-5770). Suggest moving to an appendix or notes; they do not support any claim. rem:r193-status is referred to at 5557 ("comparing whole hosts directly fails"): keep one sentence if cut.
L2. Dead material since r197/r198: Lem mllt-tilt (3966), Lem precision-lead (4473) is used only by the superseded proof I cut, Lem mismatch-shift (5036) only by the heuristic remark. lem:mllt-tilt is not referenced anywhere. Candidates for deletion.
L3. Labels on the wrong environment: rem:..., label "prop:bim-residual-scale"/"prop:package-not-persist" on a Remark (4815-4816), "lem:sparse-package-residues" on a Remark (4774), "hyp:matching-cumulant" on a Lemma (5543), "thm:peel-second-moment-sqrt" on an Outline, "conj:factor-moment" on a Theorem (also 428). \ref prints only the number so output is right, but the prose "Remark~\ref{prop:...}" (lines 9911, 10453, 11048, 11053, outside my range) is fragile.
L4. Thm factor-moment-conditional (3610) label/title still say "conditional" although the proof is unconditional (Hyp mllt proved as Thm mllt). Rename the label or title.
L5. Proof of Thm mllt-sparse lacks "Step 1-4" headings (jumps to "Outer regions", "Step 5", "Step 6"); references to "Step 5 of Thm mllt" vs "Step 5 of mllt-sparse" are ambiguous in Lemma sparse-second-diff and Cor factor-moment-sqrt.
L6. Rem peel-eight (4957) and Rem matching-trace-coefficient (4970-5034): numerical-checked remarks, correctly labelled as not asymptotic; matching-trace-coefficient ends by calling a v1 rate (prop half-rate) the reference for an incompatibility, but r181 demoted that v1 rate (same flaw). Reword to "incompatible with an O(1/n^2) rate" without citing v1.
L7. 3456: one 1.5k-character paragraph (r45-r56) in Rem rounds-r32-r38 mixes numbers and sketches; unreadable. Cut with L1.
L8. Sandwich rate: no "1/3" sandwich rate occurs in 2500-5855; 5848 says rate-1/9 (correct).
L9. Dangling \ref/\cite: none (0 undefined after two pdflatex runs).

## Statements resting on MC / formal expansion / numerics but labelled theorem/proposition/lemma
- Prop peel-cubic-cancels: sympy + 4 enumerated points for kappa_2 (M4); conditional on (R2*).
- Lem cumulant-constant: exact rational arithmetic on a 7x7 grid proves a degree<7 identity: legitimate.
- Lem c35-delta, k3xxw-delta, k4-delta: "verified, not proved" (M2).
- Lem sparse-second-diff: relies on script r195/r198 symbolic identity d_m=-m/4 in Q(a,lambda) (Theorem prop:mid-window-residue, outside range) and on "limit exists for all 50 classes, asserted in the script"; the limit exists because W_M is a rational function bounded by Lemma edge-cumulants, add that sentence (4542-4545).
- Prop cycle-first-order (3357): "Proof sketch", leading expansion with scripts; labelled Proposition. Medium: label it as sketch or move to remark (r25).
- Thm matching-rate-one-over-n and Thm matching-linear-rate: conditional on IM25 Thm 1.2/1.3 (stated in the titles/hypotheses). OK.

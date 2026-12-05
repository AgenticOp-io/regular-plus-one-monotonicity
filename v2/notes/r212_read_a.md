# r212 read A: main.tex lines 1-2513 (commit bd27cbe numbering)

Adversarial read. Fixed in place: F1-F7 below. Everything else listed with severity.

## Fixed in place
- F1 abstract (l.76): long-step claimed for every L=o(n); now says unconditional outside L~sqrt n, IM25-conditional in the window.
- F2 thm:residual-moment: setting uses the unverified rate-1/9 sandwich; said so in the statement.
- F3 remark after thm:long-from-moment: cited thm:long-step as a moment theorem; now thm:factor-moment-sparse.
- F4 l.829-832, 1013, 1079, 1668: cited v1 prop:band-rate / prop:distance-rate (formal expansion, demoted r181); now thm:matching-rate-one-over-n (assumes IM25 1.2/1.3), stated at each use. The distance-rate (t^2+1)/n^2 refinement dropped; matching-linear-rate gives O(1/n^2).
- F5 thm:successive-peel, thm:peel-bounded-to-flat, thm:peel-moments: all use thm:matching-linear-rate, so are IM25-conditional; titles now say so. "unconditionally above half degree" (l.~1998) corrected.
- F6 l.961 filler identity with arbitrary 2n^{1/4}: replaced by n^{1/3} (what d+l=o(n^{1/3}) gives).

## Issues not fixed
HIGH
- H1 thm:long-sparse-near-complete (l.941-957): "contiguity passes the TV bound to the free-split factor F" is invalid. Contiguity does not preserve closeness in TV (density 2x vs uniform is contiguous, TV 1/4). Needs TV-closeness of the free-split union to mu_{d+l}, not contiguity. Repairable only if the companion proves TV.
MEDIUM
- M1 lem:deletion-density (fourth moment), thm:two-peel-variance, lem:fixed-moments cite "Lemma band-fourth"/"pair-saddle" of the companion (unchecked; same family as the band-rate props demoted in r181). lem:fixed-moments is stated for fixed r but its proof is a sketch of that lemma; l.2232 admits the dependence on r is unspecified.
- M2 prop:mid-window-residue (l.473) is labelled Theorem but its proof is a computer-algebra identity in scripts/r195_midfail_symbolic.py (exact rational-function arithmetic, nothing in the paper); the consequence is conditional on lem:a-minus-two-class, "not re-refereed". Should be proposition + "verified by script".
- M3 thm:residual-moment still sits in "Proved" in spirit although its setting (peel with rate-1/9 sandwich) is unverified; and McK85 Thm 4.6 hypotheses at delta(d+delta)^2=o(n) not rechecked here.
- M4 l.1359-1371, 1689-1695: "the recurrence is the remaining estimate" / peel-budget remains the route to every L=o(n). Stale: long step for all L=o(n) is cor:long-step-all-L (IM25-conditional); prop:peel-budget recurrence is open (r177) and no longer needed. Same for prop:aligned-peel (O(1/n) version, superseded by aligned-peel-square).
- M5 thm:uniform-moments rests on McK11 Cor 5 / Thm 3 as quoted at l.2238-2260 (hypothesis min(d,n-d-1)>=n/(3a log n), error O(n^-b)); not in the r179 source check. I re-derived every exponent reduction (perfect matching (1-l)/(4l); r-regular -(1-l)r(r-2)/(4l); minus rF(M) = -C(r,2)(1/l-1)/2) and the lem:overlap-one constants (c0, 8e^2x0^2c0^2=e^-1.2/2): all consistent.
- M6 thm:long-matching-gap (2nd part), thm:long-matching-growing, factor-sublinear-colength-one: the sublinear variance 1/(6D^3)+O(D^-4)+O(D/n)+o(1) is "recorded" from the companion, unchecked.
LOW
- L1 notation "n^{1/2}=o(L)=o(n)" is used where L=Theta(n) (thm:factor-complementary l.799, dense-host l.872, long-matching-gap, matching-into-dirac); read literally L=o(n) is false there. In thm:factor-moment the proof replaces L by min(L,D-L), which only matters if L=Theta(n); with L=o(n) literal there is no gap (D-L=Theta(n)).
- L2 thm:factor-complementary: allows D-L bounded/0; companion theorem below n^{1/3} may need length -> infinity (not stated).
- L3 many "the identity ... was checked" filler lines (811, 904, 952, 1005-1008, 1015, 1050, 1081, 1097, 1118, 1153, 1466, 1576, 1626, 1778, 1971): arithmetic is correct but they read as machine narration; also l.1097 (n^{2/3}-1)/n^{1/2} is unrelated to the hypothesis.
- L4 remark l.355: "equals mu_D when S_n is transitive on Omega_D" is vacuous (S_n is not transitive on D-regular graphs).
- L5 lem:avoid-overlap/lem:overlap-one: p_k <= (n/2)^{-n/4} should be (n/2-1)^{-n/4}; harmless.
- L6 l.645-649 remark compares n^{-1/4} box error with l^2/n ("exactly the borderline"): only true for l>=n^{3/8}.
NARRATION to cut (5)
- Intro l.136, 180-185 repeats abstract; l.194 "after an audit (r143-r148)"; l.259-261 note numbers r153/r155/r160/r164; l.475, 500-538 (r185 retraction/r195 proof history, old 287/216 value); l.588-694 remark rem:long-step-window (r181/r194/r196/r197/r198 narration, "Two points were unchecked", items (1)-(3) still "open" although window closed under IM25 and n^{1/3}<<L<<sqrt n is covered by thm:linear-below-sqrt for factor moments); l.1697 title; l.1781-1790.

## Checked and sound (no change)
thm:long-from-flat (TV <= alpha+delta arithmetic), thm:long-exact-upper identities, prop:chain-budget + cor:window-criterion, cor:long-step-all-L (budget L sqrt(C)/n), thm:successive-peel (kernel/complement bookkeeping), thm:peel-bounded-to-flat (rho_j telescoping, Cauchy-Schwarz), thm:two-peel-variance expansion, thm:peel-moments induction, thm:log-peel-flat unrolling, rem:exact-upper-eight counts (19355, 3507, 90=72+18, 35), Dirac/Hamilton/matching couplings (S_n-transitivity), thm:long-from-peel constants (576/7). Sandwich rates: no place uses 1/3 as a proved input; 1/9 used in thm:residual-moment/window, flagged unverified. Build: 0 errors, 0 undefined refs, 136 pages.

Counts: high 1, medium 6, low 6, narration 5 groups; 6 fixes.

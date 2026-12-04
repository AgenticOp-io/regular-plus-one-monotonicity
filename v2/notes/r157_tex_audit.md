# r157: audit of v2/paper/main.tex against notes r143-r151 and STATUS.md (2026-12-04)

Audit only; main.tex NOT edited (r152 is editing rate labels). Line numbers are `v2/paper/main.tex` at HEAD 5ff3bb3 and will move when r152 lands.
Excluded by request: the 1/9, 1/5, 1/3 rate labels. Sources: r143 (dependency), r145 (chain to Q), r146, r147, r148, r150, r151 (bim25 + writeup), STATUS.md r135-r142.
Read: lines 1-345 in full (abstract, intro, sec:status, Sec 3-4 openers) and each location below. Not re-read: the ~9600 lines of proofs. Flags are textual; no proof was re-derived.

## A. Unproved or outline-only, still stated as results or relied on without a flag

1. **Lines 245-282: thm:plus-one-recorded, thm:third-step-recorded, thm:free-chernoff-recorded.** Theorem environments with no proof ("This is Theorem 1 of PlusOneV1"). r143 flags all three; no audit has opened the companion.
   Suggest after each: "Recorded from the companion; not proved here and not re-checked in this audit."
2. **Line 40 (abstract) "linear-band chains of length o(n^{2/5})".** The only o(n^{2/5}) theorem is thm:growing-degree-gao (6699), which needs hyp:gao6 (6545), an unpublished strong reading of Gao20 Thm 6 (r142, r143 A.6, r147). The unconditional range is D^3=o(n) (thm:growing-degree-factor). "Linear-band" also does not match "growing degree".
   Suggest: "growing-degree m-factor second moments for D^3=o(n), and for d=o(n^{2/5}) under a strong reading of Gao's theorem (Hypothesis gao6)".
3. **Lines 2895-2920, rem:r2star-status: first sentence "(R2*) is proved".** The r88 hand steps are unrefereed; r110/r139 interval arithmetic only checks the bound given r88's steps (2911-2914 say so, the first sentence does not). Line 9490 repeats "(R2*) is proved separately".
   Suggest: "(R2*) is proved modulo the r88 hand steps, which no one has refereed". Same at 9490.
4. **Lines 2961-2977, cor:peel-flat-sqrt.** Conditional label added by r151. The text still says it "replaces the range L<=n^{1/3} of Cor peel-flat-third" and "ordered peel is flat for every L=o(sqrt n)". r143 C.6: linear degree only, no nesting range beyond thm:long-step.
   Suggest append "(linear degrees only; conditional on the outline)".
5. **Lines 9526-9611, thm:kcycle-r68 outline.** Now an outline, but 9552, 9560, 9566 ("Gap found and closed", "crude constants") and 9611 ("Steps 1 and 3 partly computer algebra") read like proofs.
   Suggest a banner: "No constant in this outline is verified outside this project."
6. **thm:growing-degree-gao and its n^{2/5} range: lines 6710, 6793, 9163, 9190, 9220, 9228** present n^{2/5} as "the range in which the Gao relative error ..." works. r142: a D^2/n^2 per-edge error cannot separate the exp from the product form; the product form makes (Z2) fail past (n/log n)^{1/2}; method gives n^{1/2}/log with (M), n^{4/7} with (M)+(T), wall n^{2/3}.
   Suggest "(under Hypothesis gao6 in the strong form)" at each.
7. **thm:sharp-rate-short (6805), thm:tv-planting (8265), tv-regular-host (~8300).** Rest on McK85 Thm 4.6 reached "via Gao21 Thm 14" (r147: McK85 Thm 4.6 never checked directly). Numerics are corroboration only (r143).
   Suggest the Assume line say "as quoted in Gao21; not re-read in McK85".

## B. Conditional or vacuous results labelled "Theorem"

8. **Lines 980-1000, thm:window "Final-window reduction".** r145: vacuous. Its hypothesis is a binomial upper graph at eps=C sqrt(log n/d), which is the upper half of Q; the (G,G*_0) coupling is never used in the proof (995-1000); "Assume the symmetric lower-window statement" (992) is stated nowhere and "the symmetric argument" (1000) has no route.
   Suggest: relabel "Proposition (conditional; hypothesis restates the conclusion)"; add "this reduces nothing"; state the lower-window hypothesis explicitly or delete it.
9. **Line 954 thm:process-to-Q.** Correctly conditional on BIM25 Conj 1.3 (r147 confirms the quote). Proof leans on "the Chernoff-floor proposition of PlusOneV1", not in this paper. Suggest "(conditional)" in the title and a pointer.
10. **Lines 1003, 1026, 1108, 1231, 4675: thm:long-from-moment, long-from-flat, long-exact-upper, long-from-peel, selection-reduces.** Conditional reductions named "Theorem" (r143 housekeeping 10, still not done per r151_writeup). thm:long-from-moment "Assume conj:factor-moment at every D with min(D,n-D)=Theta(n)": that label (397) is an alias of the PROVED thm:factor-moment, and thm:factor-moment-conditional (3272) and thm:long-step give it unconditionally at linear length, so the Assume is vacuous and the statement reads as open.
    Suggest relabel "Proposition (conditional)" or cite thm:factor-moment-conditional.
11. **Lines 4675-4690 thm:selection-reduces (iii),(iv).** (iii) is an assumption that r143 A.3 and rem:iii-uniform-vs-averaged expect to be false; proved only for one orbit (cor:iii-one-orbit). Suggest title "(conditional)" and "(iii) is expected to fail as stated; the averaged form is Proposition iii-averaged".

## C. Config-split and Q statements that disagree with the audits

12. **Lines 330-340 rem:config-split-canonical: "The conjecture follows from three inputs: (iii') at D; relvar o(1) of Z_d under nu_D; L2(nu_D)-flatness of A(F)".**
    r140: Lemma T drops (A2) and the inverse-moment lemma; CS-can <= (H1),(H2),(N1) + relvar_mu Z_d, and (iii'_D) <= (H1)+(H2). r135: (Z2) in its nu_D form is no longer the needed form. r138: (A2) <=> B-flatness + conj:residual-factor-sharp + a new inverse-mean statement. r146: per-host (A2), (N1), Lemma T term 2 look false in the regime; a proof must average over hosts first.
    Suggest append: "This three-input list is the r117 form. Round r140 replaces it by (H1),(H2),(N1) (Section status); round r146 gives numerical evidence that the per-host inputs fail, so any proof must average over hosts. Read 'follows from' as 'would follow from'."
13. **Lines 335-338 and the closing material at ~9753-9775 and 9810-9835.** The regular-to-regular consequence (G~mu_d, F~mu_D, G subset F) needs TV(lambda,mu_d)->0, i.e. (iii') at degree d (r145 link 6). Untracked: not in "What would close each statement".
    Suggest add it to the config-split entry there.
14. **Lines ~8666-8668 and 9790-9792 "A thinning of the rate-1/3 residual ... whose output is binomial is the other route".** r145: no such route has content in the repo. Suggest "no argument is known; listed as a possibility only".
15. **Lines ~9758-9764 "The three peel-weight flatnesses of PlusOneV1 ... Together they are Conjecture config-split".** r145 link 12 and props nm-not-flat, zd-not-flat show flatnesses 2 and 3 fail as literal identities at n=6. Suggest "Together they would imply".

## D. Conjecture status wording

16. **Abstract lines 73-76, line 177, line 9758: "remain/stay open" for conj:residual-moment-bim.** sec:status (line 230) and remark 378-392 say "probably false as stated / not proved false for the peel law". r143 A.8 recommends the stronger downgrade; the abstract gives no hint.
    Suggest abstract: "the BIM-length residual (probably false as stated)".
17. **conj:residual-factor-sharp (label near 9120; statement not re-read).** r143 A.7: relvar -> 0 is already proved in the stated ranges (thm:growing-degree-factor 6294-ish, gao6 version); what is open is the rate O(m^2/delta^3), the band m~delta/2, near-regular hosts. Verify the statement does not present qualitative relvar -> 0 as open. NOT verified here.

## E. Retirements, stale "unrefereed", and the unverified premise

18. **Lines 3123-3131 (r36 "Superseded").** "(Z_R) is known only for L=o((log n)^{1/4})" omits r128 (zero-free disc ~n/(1087L), all L, for the proxy f_CM only). Neither changes any statement (r143 A.1). Suggest one clause: "(Z_R) for the true generating function is open and retired (Section status)".
19. **Lines 9469 and 9485-9488 (r63).** "has not been refereed" is stale: r108 refereed r63 as sound with fixes (line 2914 says so). Suggest "refereed in r108 (sound, with the fixes in Remark r2star-status)".
20. **Sec:status "Proved here (modulo cited published theorems)", lines ~214-222.** It lists below-sqrt n cases and the Dirac/Hamilton/matching couplings. Not all are unconditional: thm:long-matching-growing (811) needs Gao20; thm:linear-below-sqrt (5677) needs Gao20; the recorded theorems of Section 3 need the unchecked companion; thm:growing-degree-gao needs hyp:gao6.
    Suggest: "(modulo cited published theorems, and for the recorded items of Section 3 the unchecked companion)".
21. **Sec:status "Unverified premise", lines ~233-237.** It says the source states no rate and Thm 2.4 "carries an error term we had to re-derive". r150 and r151 show more than the rate is unverified: (a) BIM25 constants are not absolute (quantifier order 1/n << 1/C << 1/C0 << eps, mu << 1); (b) Lemmas 6.3, 6.12, 6.13, 6.15 assume lambda >= log^{-3} n (log^{-4} for 6.7, 6.9), which forces mu >= (log n)^{-1/2} as stated; (c) Claim 7.2 loses a square root (upper error = sqrt of lower error); (d) r150 S3 "C0<=3" slip and the omitted delta<=n^sigma condition in lem:one-vertex-chernoff. So any eps->0 sandwich at any exponent is an extrapolation, not just the 1/3 one.
    Suggest add: "BIM25 states its sandwich for fixed eps with constants depending on eps and mu; every vanishing-eps statement, at any exponent, is an extrapolation (r150, r151)." Everything using G*_0 with eps_0->0 depends on it: conj:config-split (292), thm:selection-reduces (4675), thm:window (980), the peel sections (~8456-8542).
22. **Line 181 "The attacks that stop at a signed O(L^3/n) ... are proved in PlusOneV1."** Same unchecked-companion issue as item 1. Suggest "recorded in".

## F. Checked and consistent (no action)
- BIM25 Thm 1.1 fixed eps, Omega(d) nesting corollary, Gao21, long step at linear L not new (abstract and sec:status; r148).
- "Config-split does not imply Q" (sec:status; r145).
- Q, config-split, residual-moment-bim, residual-factor-sharp "stay open" (line 177).
- Peel-sqrt and k-cycle are `outline`; cor:peel-flat-sqrt conditional (r151).
- hyp:gao6 rewording (6560-6575) matches r142/r147.

## Not checked
No proof re-derived. Companion PlusOneV1 not opened. Items 17 and the IM25 range statement in thm:mllt-sparse (~3646; r147: IM25 is dense-host only) need a read of the statements.

# r143: dependency map and theorem audit

Audit only; nothing proved. All line numbers are `v2/paper/main.tex` at HEAD after merging origin/master. Sources: PLAN.md step 1, STATUS.md (r25-r142), PROGRAM.md, and the notes r135, r140, r142. Theorem extraction was done by script (every `\begin{theorem}` plus its `proof` extent); statements marked "not in main.tex" were grepped (no hit for Z2, A2, H1, N1, chi2, r135, r140, r142, r129, r128).

## Bottom line before the tables

1. **(Z_R) and gap 4 improve no statement in main.tex.** Lines 2850 and 3047-3052 say so, and the text elsewhere agrees (see A.1). Roughly 14 rounds went into them (r90, r91b, r92c, r102, r103, r119, r120, r121, r126, r127, r128, r129, r134, r141) with no change to any theorem.
2. **(Z2), (iii'_D), (A2), H1, H2, N1, (M), (T) are not in main.tex at all.** They exist only in notes. The only open statements main.tex carries are the four conjectures (conj:Q 217, conj:config-split 225, conj:residual-moment-bim 304, conj:residual-factor-sharp 9070) and the two hypotheses hyp:mllt (3155, discharged by thm:mllt 3408) and hyp:gao6 (6462, still an assumption).
3. The r126-r142 results (kappa_3,4 proved r129, f_CM zero-free disc r128, Lemma S/T r140, (Z2) reduction r135) are **not merged into main.tex**; only r139 is (line 2847).

## A. Open inputs

Format per item: (1) main.tex statement(s) that need it; (2) change if proved tomorrow; (3) redundancy.

### A.1 (Z_R) zero-free disc for E x^T, and gap 4 (kappa_k, k>=5 uniform)
Same input: gap 4 <=> (Z_R) by Caratheodory (r90).
1. **None.** Line 2850: "The bounds on kappa_k, k>=3 (gap 4), are not an input and remain open." Line 3047-3052: (R2*) "is now proved by rounds r95 and r100 ... and gap 4 below is not an input to that proof"; gap 4 "is bypassed, not closed". Line 2934: bounds on kappa_k, k>=4 "are not needed for the proposition (prop:peel-kappa3 at ~2912): (R2*) is proved by another route". Line 9401/9385: r59b zero-free disc no longer used. Theorem thm:peel-second-moment-sqrt (2853) uses (R2*) of rem:r2star-status (2829) and nothing from gap 4.
2. **Nothing changes.** I checked whether it would extend a range. It would not: thm:peel-second-moment-sqrt is capped at L <= sqrt(n)/(3w) by the IM25 containment lemma (lem:containment-ratio, 2483, requires L <= n^{1/2}/2), and line 2909-2910 says "beyond sqrt n the containment lemma does not apply". Lambda is also fixed in [c,1-c]. A zero-free disc of radius cn/L would improve a cumulant-route proof of (R2*) that already exists by another route, on a range that is already the full range of the containment lemma. The only conceivable gain is the "lambda -> 0 or 1" remark (2845: "Not covered"), but (Z_R) is not what limits that (n_0 depends on c, Y).
3. **Redundant.** (R2*) is proved by r95+r100 (+r139 for Y>=3). kappa_3, kappa_4 are proved separately (r129, STATUS; not in main.tex). r128 proved a zero-free disc for the *proxy* f_CM only.
Verdict: side quest, and not even a useful one. Recommend retiring (Z_R)/gap 4 and (G_Psi) from PLAN.md.

### A.2 (Z2): relvar of Z_d under nu_D (equivalently E_nu Y -> 1, E_nu Y^2 -> 1), window n^{2/5} <~ d = o(n)
1. No label. Needed only as input 2 of conj:config-split, in rem:config-split-canonical (238-268): "relative variance o(1) of Z_d under nu_D, the host-restricted form of Theorem factor-moment". Its mu_D version (relvar_mu Z_d -> 0) is proved in thm:factor-moment (328), thm:linear-below-sqrt (5594), thm:growing-degree-factor (6294, D^3=o(n)) and thm:growing-degree-gao (6609, L*D^2=o(n), under hyp:gao6; at L*=O(sqrt D) this is d=o(n^{2/5})).
2. The conjecture would lose one of its three inputs (258-266). thm:growing-degree-gao's range would be extended from d=o(n^{2/5}) to d=o(n^{1/2}/log) given (M), to n^{4/7} given (M)+(T) (r142). That is a range extension of a side theorem (second moment of m-factors), not of any nesting/sandwich statement.
3. Partly redundant: mu_D part covered for d=o(n^{2/5}) and for linear d. r140 (Lemma S/T) bypasses the nu-transfer of (Z2) (needs only relvar_mu, (H2) and (N1)). So (Z2) as stated in r135 is no longer the needed form.

### A.3 (iii'_D): dTV(nu_D, mu_D) -> 0 (prop:iii-averaged, 8125; item (iii) of thm:selection-reduces, 4616-4623)
1. thm:selection-reduces(iii) (4620) and (iv) (4623), conj:config-split (225), and the paragraph at 9625-9635. Proved only for one orbit, D in {1, n-2} (cor:iii-one-orbit 7476). rem:iii-uniform-vs-averaged expects the uniform version to be false.
2. A conj:config-split input would close; nothing in the theorem list changes (thm:selection-reduces is already conditional on it).
3. Not redundant. Evidence is numerical only (r131 MC at n=12,14 cannot resolve 0.05; r137 exact chi2 n<=8 falls 1e-3..1e-8, no growth at density 1/2; r122 SSC at fixed D). r140 shows (iii'_D) <= (H1)+(H2).

### A.4 (A2): L2(nu_D)-flatness of A(F) = Z_d(F)^{-1} sum_G 1/N_m(G*_0 \ G)
1. Third input of conj:config-split (264-266). Not in main.tex by name.
2. Would close the third input.
3. Superseded in form by r140 (Lemma T drops (A2) and the inverse-moment lemma). r138: (A2) <=> B-flatness + conj:residual-factor-sharp + an inverse-mean statement. r132: exact n<=8 shows R=E_nu(A/alpha-1)^2 ~ 1e-2 and *growing* with n at fixed (d,m), as the TV does; no evidence for d -> infinity.

### A.5 (H1), (H2), (N1) (r140 sec 5; none in main.tex)
After r140, conj:config-split's "CS-can" reduces to these three plus relvar_mu Z_d -> 0 (proved in its range).
- **(H1)** exact-degree host second moment E_w[rv_s] -> 0 for D-factors of a uniform graph with degree sequence s. main.tex: thm:residual-moment (275) proves it only for perfect matchings (m=1); regular host versions are thm:growing-degree-factor/-gao and conj:residual-factor-sharp (9070). Proving it would upgrade the m=1 theorem to general m; **no existing theorem changes**.
- **(H2)** complement-avoidance flatness, L2 form. Needs a forbidden-edge first moment; r136 found this is exactly what LW and Isaev-McKay do not give (r123 confirms LW cannot replace Gao20 Thm 6). Not redundant, unproved, no numerics beyond n<=8.
- **(N1)** E_nu t2 -> 0: host-conditional L1 concentration of N_m(X\G) over G. Implied by r138's (M2) = conditional form of conj:residual-factor-sharp.
Verdict: this is the real content of conj:config-split. None has a proof route; (H2) has no route at all (r136, r142 wall at n^{2/3}).

### A.6 (M) and (T) (r142; not in main.tex)
(M): second-order Gao subgraph probability in exp form (kappa = 0 exactly). (T): large-overlap truncation for the B-step.
1. Needed only to extend thm:growing-degree-gao (6609) beyond d=o(n^{2/5}); hyp:gao6 (6462) as stated has D^2/n^2 error that cannot decide the exp/product forms (r142 sec 1). If the product form were true, (Z2) would **fail** for d >> (n/log n)^{1/2}.
2. If proved: range of thm:growing-degree-gao becomes d=o(n^{1/2}/log) ((M) alone), n^{4/7} ((M)+(T)); wall n^{2/3} for the whole four-pairing method. Also hyp:gao6 would need strengthening to a statement nobody has published.
3. Not redundant; not derivable from published results (r142). It reaches nothing near linear d.

### A.7 conj:residual-factor-sharp (9070; also cited at 71, 169, 299, 325, 6442, 6459, 6769, 9129-9193)
1. Is itself the open statement. Needed by thm:residual-moment's m>1 extension (299, 325), by (N1)/(M2), and by (A2).
2. Rate O(m^2/delta^3) and range m=o(delta^{3/2}) would become a theorem; the relvar -> 0 part is already proved for m <= (1/2-c)delta with delta^3=o(n) (thm:growing-degree-factor 6294) and under gao6 (6609); fixed degree exactly (thm:fixed-degree-factor 5976, thm:residual-factor-fixed 9050).
3. Largely redundant for qualitative use (relvar -> 0 holds). What is open is the *rate*, the band m~delta/2, near-regular hosts, and the passage pairing -> simple graph at relative error o(delta^{-3}). Only matters if some downstream step needs a rate; none identified. r114 barrier is Gao20 Thm 6's m delta^2/n error.

### A.8 conj:residual-moment-bim (304)
1. Statement as written (m=Theta sqrt(d log n), relative variance o(1) for the residual of G given G*_0). Refs: 9122, 9148, 9330, 9581-9592, 9656.
2. Would close the residual half of the peel route to Q and to config-split.
3. **Probably false as stated.** r115 refutes the Bernoulli residual (relvar >= exp(Theta(n m^2/delta)) - 1). r118 and r124 (MC n<=16 only, 1 chain, no ESS per r133c) suggest the peel law does not rescue it. rem:residual-moment-bim-status (311) already says the conjecture is "not proved false for the peel law". Recommend downgrading in the abstract and PROGRAM to "believed false; only exact-degree form can hold".

### A.9 conj:config-split (225)
1. Itself; used by thm:selection-reduces(iv) (4623), rem:config-split-canonical (238), and sections at 9148, 9584-9590, 9625.
2. It would give G ~ mu_d, F ~ mu_D with G ⊂ F with probability 1-o(1) at increment m=Theta sqrt(d log n) (253-256). That is a Chernoff-increment nesting for all sparse d. I did **not** find a theorem in main.tex that deduces conj:Q from it; thm:window (913) assumes a different final-window coupling hypothesis. The chain is r145's job.
3. Not redundant. True at a single orbit only (cor:iii-one-orbit). At fixed (d,m)=(1,1) the distance tends to 1 (odd cycles), so growth of d is essential, and all numerics (n=6,8,10) cannot test d -> infinity.

### A.10 conj:Q (217)
1. Statement; proved conditionally by thm:process-to-Q (887, Assume BIM25 Conjecture 1.3) and thm:window (913, assumes a final-window statement). BIM25 Thm 1.1 gives only fixed epsilon (9600-9602).
2. Promotion to theorem needs (a) BIM25 Conj 1.3 (external, open; its authors say it needs new ideas), or (b) config-split + chain, or (c) a thinning route (9606), which has no content in the repo.
3. Not redundant. Everything else in the plan feeds into this or is a side result.

## B. Theorem table

Columns: label (line) | external assumption stated or imported by the proof | weak-evidence flags. "Cond." = theorem environment is a conditional reduction (not unconditional). "Complete" = proof text gives the argument in main.tex. External keys: PO = companion PlusOneV1 (v1, not in this repo's proof text); Gao20 = Thm 6; McK85 = Thm 4.6; IM25; BIM25.

| label (line) | external / hypothesis | flags |
|---|---|---|
| thm:plus-one-recorded (178) | Assume Gao20 Thm 6 (statement, 181) | **No proof**: cites PO Thm 1 |
| thm:third-step-recorded (190) | none stated | **No proof**: cites PO |
| thm:free-chernoff-recorded (202) | none | **No proof**: cites PO, Wormald99, JLR00 |
| thm:residual-moment (275) | Assume McK85 4.6 | complete; statement says m>1 withdrawn |
| thm:factor-moment (328) | none | complete (11-line proof, relies on thm:factor-moment-sparse 4258 + mllt-sparse) |
| thm:factor-rate (350) | none | complete |
| thm:factor-rate-mid-fail (373) | none (uses mllt) | complete |
| thm:long-step (410) | none | complete, 23 lines |
| thm:factor-complementary (473), -rate-complementary (494) | PO lemmas | complete modulo PO |
| thm:factor-sublinear-colength-one (515) | Assume Gao20 | complete modulo PO |
| thm:factor-dense-host (542) | McK85 4.6 (565) | complete |
| thm:factor-rate-dense-host (588) | = prev | 3-line corollary (o(1)=o(L^3/n^3) since L=Theta(n)); vacuous strengthening |
| thm:long-sparse-near-complete (611), long-matching-gap (660) | PO, Wormald99, JLR00 | complete modulo PO |
| thm:long-matching-into-dirac (715), long-hamilton-dirac (782), long-matching-at-least-three (844) | none beyond classical (Dirac, CFR02, KSVW01, RW94) | complete |
| thm:long-matching-growing (744) | Assume Gao20 (746) | Cond. on a cited published theorem |
| thm:long-hamilton-wide (802) | CFR02, KSVW01, RW94 | complete |
| thm:process-to-Q (887) | **Assume BIM25 Conj 1.3** | Cond. (open conjecture); proof complete |
| thm:window (913) | assumes final-window statement + lower window | Cond.; 5-line proof, hypothesis ~ conclusion |
| thm:long-from-moment (936) | Assume conj:factor-moment (=thm:factor-moment label, 330) at every D | Cond. on a range-limited theorem; check stated range matches |
| thm:long-from-flat (959), long-exact-upper (1041), long-from-peel (1164) | flatness hypotheses stated | Cond. reductions; proofs complete |
| thm:successive-peel (1504), peel-bounded-to-flat (1555) | none | complete |
| thm:two-peel-variance (1666) | PO | complete modulo PO |
| thm:peel-moments (1817) | none | complete |
| thm:uniform-moments (1974), log-peel-flat (2047) | McK11 Cor 5, Thm 3 (1900-1925); sparse formula McK11 Thm 1 (2095) | complete; constants from McK11 not made explicit |
| thm:peel-second-moment (2242), -third (2652) | via lem:containment-ratio (2483) = IM25 Thm 2.5 with C(c) not explicit | complete modulo IM25; n_0 unspecified |
| **thm:peel-second-moment-sqrt (2853)** | IM25 (uniformity in (F1,F2) argued by r116, rem 2903); n_IM(c) "not computed" (2864); rests on (R2*) (rem:r2star-status 2829) = r88, r95, r100, r110, r139 | **Proof text says "details in v2/notes/r112_peel.md" (2869); r2star-status flags r88 hand steps "unrefereed" (2908) and r110/r139 interval arithmetic, "same caveat on r88's steps" (2847)**. **Not complete in main.tex.** |
| cor:peel-flat-sqrt (2887) | as above | inherits; also redundant for nesting (see C) |
| thm:factor-moment-conditional (3195) | Hypothesis mllt, discharged by thm:mllt | complete given mllt |
| thm:mllt (3408) | none | complete (107 ln), long |
| thm:mllt-sparse (3564) | IM25 Lemma 2.7, Thm 2.6 (3745-3752) | complete (245 ln); no flagged partial |
| thm:factor-moment-sparse (4258) | mllt-sparse | complete (9 ln, short because it is a corollary) |
| thm:matching-linear-rate (4479) | PO | complete |
| thm:selection-reduces (4593) | (iii) is an assumption; (iv) assumes dTV(L,nu_D)->0 | Cond. |
| thm:half-below-sqrt (5435), thm:linear-below-sqrt (5594) | Gao20 (5478, 5636) | complete modulo Gao20 |
| thm:fixed-degree-factor (5976) | SSC (Janson95, Wormald99) | joint-moment factorisation "checked numerically for k=3,4,5" (6009): the argument is given, numerics only corroborate |
| thm:growing-degree-factor (6294) | none external | derivative formula for n d_K Phi_0 obtained by sympy script (6393-6395, r3_worker3_ell.py), not hand derivation; BIM range claim |
| **thm:growing-degree-gao (6609)** | **hyp:gao6 (6462), a uniform-in-H1 strengthening of Gao20 Thm 6, not a published statement** | Cond. on unpublished hypothesis; "checked for 3<=D<=300" (6661) and script r114; r142 shows the hypothesis cannot tell exp from product form |
| thm:sharp-rate-short (6715) | Assume Gao21 Thm 14 (= McK85 4.6) | script check cited (6757) |
| thm:deletion-below-sqrt (6867) | PO | complete |
| thm:tv-planting (8175), tv-regular-host (8208) | McK85 4.6 (8210) | numerics at 8204, 8230 are corroboration only |
| thm:residual-unconstrained (8599) | none | 2-line proof "this is thm:factor-moment"; duplicate, not a new result |
| thm:bern-degree-uniform (8727) | none | complete |
| thm:residual-matching-constrained (8767) | McK85 4.6 | complete |
| thm:residual-matching-mean (8972) | none | trivial identity, complete |
| thm:residual-factor-fixed (9050) | Gao20 | complete (6 ln); only cites conj:residual-factor-sharp (9067) |
| **thm:kcycle-r68 (9437)** | none | **No `proof` environment**: a prose outline plus a status list. Constants hand-derived and re-derived in rounds r69-r86; r75 "STILL UNVERIFIED" items, r76/r77 corrections; "not refereed externally" (STATUS r67c). Hand constants. |

Flagged theorems (proof not fully in main.tex or conditional on something not published/proved):
- **No proof in main.tex:** thm:plus-one-recorded (178), thm:third-step-recorded (190), thm:free-chernoff-recorded (202), thm:kcycle-r68 (9437).
- **Proof defers to a note / uncomputed constant / unrefereed hand steps:** thm:peel-second-moment-sqrt (2853) and cor:peel-flat-sqrt (2887).
- **Conditional on an unpublished hypothesis:** thm:growing-degree-gao (6609, hyp:gao6).
- **Conditional on an open conjecture or on a stated hypothesis equal to the goal:** thm:process-to-Q (887), thm:window (913), thm:selection-reduces (4593), thm:long-from-moment (936), long-from-flat (959), long-exact-upper (1041), long-from-peel (1164).
- **Numeric/script-assisted step:** thm:growing-degree-factor (6393), thm:fixed-degree-factor (6009), thm:sharp-rate-short (6757), thm:tv-planting (8204).
- **Duplicate/trivial:** thm:residual-unconstrained (8599), thm:factor-rate-dense-host (588), thm:residual-matching-mean (8972).
- The count of `\begin{theorem}` is 56 (plus 4 conjectures, 2 hypotheses), not about 65; the rest are lemmas/propositions.

## C. Headline in 10 lines

1. **Unconditional new results (v2):** the factor second moment relvar Z_L -> 0 on linear hosts for L^2=o(n) (5594) and for L linear (3195+3408), and for every n^{1/2}=o(L) (328); the four-linear-margin deletion for every L=o(n) (410), hence G_d ⊂ G_{d+L} whp for all L at linear degrees (3241); and one-deletion L=o(sqrt n) (6867).
2. **Unconditional, classical-tool couplings:** uniform matching / Hamilton cycle inside every host of degree >=3 or >=n/2 (715, 782, 802, 844); these are not nestings of two regular graphs.
3. **Conditional on Gao20 Thm 6 (published):** matching inside every growing degree (744), the companion nesting G_d ⊂ G_{d+1} (178), co-length one (515), linear-below-sqrt (5594).
4. **Conditional on hyp:gao6 (unpublished):** growing-degree m-factor second moment past n^{1/3}, range d=o(n^{2/5}) (6609). Unconditional version is D^3=o(n) (6294).
5. **Conditional on BIM25 Conj 1.3:** conj:Q (887). **No unconditional Chernoff-scale sandwich beyond BIM25's fixed-epsilon Thm 1.1, and no sparse nesting G_d ⊂ G_{d+m} beyond d+m=o(n^{1/3})** (202, recorded from v1).
6. The (R2*) / peel / zero-free-disc programme (r25-r139) ends in thm:peel-second-moment-sqrt (2853): ordered peel flat to L=o(sqrt n) at **linear degrees only** (e >= cn). That is already implied for nesting by 410/3241 (every L=o(n) at linear degrees). I found no statement in main.tex for which it is needed. It is a second proof, not a new range.
7. The only route to a result outside readers would care about (sparse nesting at Chernoff scale, conj:Q) is conj:config-split, whose real content is (iii'_D) + (H1) + (H2) + (N1) (+ (Z2) in a window). None has a proof route. (H2) has no route; r142 puts a wall at n^{2/3} even for (Z2).
8. conj:residual-moment-bim is probably false as stated (r115 refutes Bernoulli; r118/r124 weak numerics for the peel law). Do not plan around it.
9. **Critical path:** (iii'_D), (H2), (H1)/(N1) = conj:residual-factor-sharp, and a chain config-split => Q (r145). **Side quests:** (Z_R), gap 4, (G_Psi), kappa_k, (R2*) refinements, (M)/(T), (Z2) window, rate in conj:residual-factor-sharp.
10. Housekeeping: merge r129 (kappa_3,4), r140 (Lemma S/T) into main.tex or say they are off-paper; state in the abstract that peel-sqrt gives no new nesting range; re-label thm:long-from-* and thm:window as "Proposition (conditional)".

## Direction assessment (blunt)
The last ~50 rounds (r90-r142) mostly hardened a proof route that the main.tex theorems do not need ((R2*) at linear degree, gap 4, (Z_R)). What matters externally is sparse-degree nesting at Chernoff scale; that is stuck on exact-degree/forbidden-edge estimates (H2) and on a conjecture that may be false (residual-moment-bim). The honest options are: (a) stop and write up what is unconditional (A-C items 1-3), (b) invest only in (H2)/(iii'_D) with a plan that tests d -> infinity (r146), (c) look at whether BIM25 Conj 1.3 route is worth anything. Continuing the zero-free-disc line has no expected payoff.

## Not checked
No theorem proofs were re-derived; flags are textual. I did not verify that each "complete" proof is correct, only that the argument is on the page. I did not open PO (the companion), so "complete modulo PO" is unverified. Counts: 56 theorem environments extracted by script.

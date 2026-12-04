# r151: write-up round (main.tex brought in line with what is proved)

Edits to v2/paper/main.tex (paper builds with pdflatex x2: 119 pages, no errors, no undefined refs/citations).

Done
- New Section "Status, prior art, and what is not claimed" (sec:status): prior art (BIM25 Thm 1.1 + Omega(d) nesting corollary, Gao21, GIM), proved / outlined / conjectured lists, retired items.
- Abstract + remark after cor:long-step-all: long step at linear L is a BIM25 corollary; only L=o(n) is new.
- Peel-to-sqrt n (thm:peel-second-moment-sqrt) and k-cycle (thm:kcycle-r68) are now `outline` environments ("Outline (proof incomplete)") with status paragraphs; cor:peel-flat-sqrt marked conditional. Peel-sqrt stated as a second proof at linear degree only.
- hyp:gao6 sentence "which is how the theorem is stated" replaced: it is a reading of Gao20 Thm 6; H1-uniformity of the constant and the A,B main-term form unchecked; D^2/n^2 error cannot separate exp from product form (r142).
- New Section "Results merged from r129 and r140": Prop kappa34 (r129b: reduction, switching lemma, certified constants; pointer to notes/scripts), Lemma S (size bias), Lemma T (host-averaged TV, no inverse moments).
- (Z_R)/gap 4 text in rem:r2star-status and the r36 "Superseded" paragraph now says retired, not an input.
- Q and config-split: stated in sec:status as open; config-split does NOT imply Q.

Already in main.tex before this round (not redone): R2* range (rem:r2star-status, r95/r100) and A0(Y) <= 1.2 Y^5 (r139).

NOT done / caveats
- rate-1/3 sandwich derivation untouched (another worker refereeing); only flagged as unverified in the abstract and sec:status. Many lines still say "process-optimal"/"rate-1/3" without the flag (e.g. thm:selection-reduces proof, sec 9).
- Prop kappa34 proof is a compressed version of the note: the type-count list and the sympy certificates are pointed to, not written out. Lemma S (a),(b) and T proofs are complete.
- Lemma S/T are not used by any theorem in the paper; they are recorded reductions.
- The earlier long remarks (r36-r41 sketches, r67-r86 status list) were not trimmed.
- r143 housekeeping item "re-label thm:long-from-*, thm:window as Proposition (conditional)" not done.
- Not checked: I did not re-verify any proof; the prior-art table is from r148 (introductions only).

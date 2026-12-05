# r206: status edit in main.tex (outcome: done)
Edits to v2/paper/main.tex, nothing else:
1. Sec. status: new paragraph "Proved conditional on IM25 Thms 1.2/1.3 only": thm:matching-linear-rate, cor:long-step-all-L and the long-step part of S1. IM25 is an unrefereed preprint; constants existential, not explicit; error uniform over the four hosts (r205). r204 checks (r=3,4) are numerical evidence only: T=0, r=3 to n=40, r=4 only to n=16.
2. rem:long-step-window: replaced the stale "window would follow ... conjecture reduces to lem:matching-cumulant" (lemma proved in r200) by the proved statement.
3. Stale "the window L~sqrt n is open" (near the deletion remark, ~l.1351) now says closed under IM25 by cor:long-step-all-L.
Left unchanged on purpose: unconditional-method remarks (range sqrt n/omega <= L < C0 sqrt n open for thm:mllt-sparse, thm:long-step's own range, cor at l.3655), since they describe what holds without IM25 Thm 1.2/1.3.
Build: pdflatex x3, 0 errors, no undefined refs.

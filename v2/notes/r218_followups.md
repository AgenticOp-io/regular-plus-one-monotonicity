# r218 follow-ups (2026-12-05)

## 1. Growing-degree statements downgraded
- New `hyp:d2phi` (Hypothesis): `L^2|d^2_abar Phi_0| <= 4D` for `1<=L<=D/2`. Numerical only (r216, `v2/scripts/r216_d2.py`, four digits to D<=1000). No closed form.
- `thm:growing-degree-factor` is now a Proposition, conditional on `hyp:d2phi`. Its proof cites the hypothesis instead of the old "true numerically" sentence.
- `thm:growing-degree-gao` is now a Proposition, conditional on `hyp:d2phi` (its proof follows the factor proof, so it inherits the bound). Its seven-triple enumeration was NOT the proof. The identity has a short counting proof, now written out: both sides equal `N(g,X) prod g_v! / (Dn-2|X|-1)!!` (pairings of the remaining points; a simple graph with degrees g is realised by exactly prod g_v! pairings). The r114 enumeration is kept only as a check.
- Hypothesis statement had a `\ref` to the factor theorem, which created a ledger cycle (the DFS removed the edge). Removed the `\ref`; the ledger now has no back-edges.
- Updated: intro bullet (now "Conditional"), the remark on scope, and `program.tex` (status paragraph, exact-degree sentence). `program.tex` already listed the `d^2Phi` bound in its open inputs (r216 item), so no new item was added.
- Abstract: no mention of the growing-degree result; unchanged.
- Status table: regenerated (`v2/paper/status_table.tex`).

## 2. Appendix B scripts under `python -I`
- `r189_status.py`, `r189_status_table.py`: argv defaults added (paper/main.tex, notes/r180_ledger.json, notes/r189_status.json; output paper/status_table.tex). Run from the repo root: exit 0.
- `residual/r2_worker1_tv.py`: inserts its own directory into `sys.path` before the sibling import. Not run in full (the script takes 1-2 min, Part R). Import check only.
- `r129b_switch.py`: exit 0 from the repo root, prints "r129b asserts passed". No assertion failure. The earlier exit 1 was not reproduced. The run takes about 2 minutes.

## 3. Ledger and build
- `python -I v2/scripts/r180_ledger.py`: 189 nodes, 0 unresolved refs.
- Build (clean temp copy, pdflatex x3): main.tex 134 pages, 0 errors, 0 undefined refs. program.tex 7 pages, 0 errors, 0 undefined refs.

### Spine check: NOT satisfied
Two unconditional spine nodes still carry a numerical step in their proof:
- `lem:contain-short` (S1, S2): "the numeric check in the r183 referee note shows that n times the difference ... stays bounded" supplies the 1/n coefficient in the displayed expansion.
- `lem:residual-window-means` (S5, S6): "verified numerically ... in v2/scripts/residual/residual_window_means.py" for the formal identity `log(N(d+2)/N(d)) = n log(n/d) + O(...)`. The leading term is a Stirling computation; the numerical check covers the error term.
Not changed here. Each needs either an analytic proof of the coefficient or a downgrade to conditional. Decision left to the author.

### Ledger gap found (not fixed)
`conj:residual-factor-sharp` moved to `program.tex` in r190, but `main.tex` still cites it in plain text ("Conjecture~residual-factor-sharp"), which the ledger does not follow. So `prop:residual-nearly-regular-matching`, `prop:residual-to-peel-weight` and `thm:residual-factor-fixed` (the r217 downgrades) now show as **proved** in the ledger and status table. Fix: make those citations `\ref`s to a label that exists in main.tex, or teach the ledger to read the name.

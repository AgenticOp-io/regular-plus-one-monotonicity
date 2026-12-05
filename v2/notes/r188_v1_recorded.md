# r188: soundness of the recorded v1 theorems (Step 9)

## Result
Nothing is imported into v2/paper/main.tex. The recorded theorems stay cited-only and their consumers are marked conditional. Reason: the companion chain is about 4700 lines of v1/paper/main.tex, and this round only spot-read its proofs. Full refereeing was not done, so "not sound-verified" is the honest status, not "unsound".

## Recorded items and verdicts

| v2 label | v1 counterpart | verdict | consumers marked |
|---|---|---|---|
| `thm:plus-one-recorded` | `thm:plus-one` (v1 l.147, proof l.2091) | conditional on Gao20 Thm 6; not imported | `thm:long-step` (title) |
| `thm:third-step-recorded` | `thm:third-step` (v1 l.2715) | not verified; not imported | `thm:linear-below-sqrt` (title), `thm:deletion-below-sqrt` (title) |
| `thm:free-chernoff-recorded` | `thm:free-chernoff` (v1 l.4172) | not checked this round; not imported | none cited in a proof |

### thm:plus-one-recorded
- v1 proof (l.2091) is a case split: `d=o(n)` by thm:sublinear, `n-d=o(n)` by thm:dense, `min(d,n-d)=Theta(n)` by thm:middle.
- thm:sublinear assumes Gao20 Thm 6 (l.1547). Gao20 states only asymptotics, with no O-constant and no uniformity over H_1 or D (r147 caveat a; r178 caveat). The uniform sequence form is a reading. So even this black box is conditional.
- thm:sublinear's proof uses thm:laplace-degree (v1 l.1465), which is not refereed here.
- thm:middle (l.2086) cites thm:band and prop:middle-reduction. Neither was read in full. thm:dense cites Gao21 Thm 10 and Thm 19 (Gao21 not read here).
- Gao20 Thm 6 was read at source in r147 and r178. The statement is quoted in v2/notes/r147_citations.md, not re-read this round.

### thm:third-step-recorded
- v1 proof (l.2720) uses thm:factor-third (l.2386) for `Var Z/(EZ)^2=o(1)` at degree d+L and n-1-d, then the argument of thm:long-from-moment (l.2698).
- thm:factor-third's proof uses "the integral outside the saddle box is exp(-c n^{1/10})" and a determinant bound. This is the same kind of step r181 found to be a formal expansion with an o(1) error, not a proof. It is not verified here.
- Consequence: `thm:third-step-recorded` (and so the L=o(n^{1/3}) part of v2) is unverified, not just unimported.

### thm:free-chernoff-recorded
- Exists in v1 (l.4172). It was not refereed this round, so it stays cited-only. Its v2 consumers are only the remark at l.216 and a remark at v2 l.1371. No proof depends on it.

## McK85 Thm 4.6
Not available locally. The repo has only the bibliography entry (`\bibitem{McK85}`, Ars Combin. 19 (1985) 15-25). A filesystem search for McKay PDFs (AgenticOps tree, Downloads, Documents) found no copy. r147 also found no online copy. The v2 uses of McK85 are therefore not checked at source. This matters for the McKay factors in the peel and growing-degree sections.

## Edits made (v2/paper/main.tex)
- Status paragraph after `thm:plus-one-recorded`: the companion's proof is not verified, nothing is imported, results using it are conditional.
- Titles of `thm:long-step`, `thm:linear-below-sqrt`, `thm:deletion-below-sqrt` now say "conditional on Theorem~ref{thm:plus-one-recorded}".
- Build: pdflatex, 137 pages, 0 errors, 0 undefined references (two passes; logs in the system temp dir).

## Open
- Consumer list is grep-based (`ref{...-recorded}` and the labels in r180 / r183), not a full dependency walk. `thm:long-sparse-near-complete` and `thm:half-below-sqrt` may also depend on the companion and were not checked.
- Referee of v1 `thm:plus-one` chain (thm:sublinear, thm:dense, thm:middle, thm:laplace-degree, thm:band, prop:middle-reduction, Gao21 Thm 10/19) is needed before any import.
- thm:factor-third box step: same gap class as r181. Needs the box expansion written out.

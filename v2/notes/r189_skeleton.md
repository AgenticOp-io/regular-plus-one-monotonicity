# r189: skeleton of v2/paper/main.tex (PLAN.md Step 10)

Build: pdflatex 0 errors, 0 undefined references, 137 pages after every stage.
Inputs: r180 ledger (regenerated on the final text), r189 conditional classification,
r212-r217 referee notes (their open items are unchanged; see below).

## Line counts
- before (commit bf10e60): 11241 lines
- after (final): 11142 lines in main.tex; plus `status_table.tex` (generated) and `appendix_scripts.tex` (generated)
- labels: 266 before, 269 after (none lost); statement environments 248 before and after; `\begin{proof}` 182 before and after.

## Where things moved (stage 1, `v2/scripts/r189_restructure.py`, commit be3214c)
Lines assigned to a group; node groups come from the ledger spines. Each moved block keeps its order.

| Group | Lines (final file) | Content |
|---|---|---|
| Front matter | 1-~200 | abstract, introduction (main results by status), prior art, status table |
| Tools | `\section{Tools...}` | quoted IM25 Thm 1.2/1.3 inputs (moved from the r193 section), recorded companion results |
| S1 | 1673 lines | matching variance and long step |
| S2 | 997 lines | factor second moments at linear hosts |
| S3 | 748 lines | growing degree |
| S4 | 216 lines | exact-marginal nestings |
| S5 | 2317 lines | ordered peel |
| S6 | 331 lines | side results (residual, kappa, cycles) |
| Appendix A | 3506 lines | obstructions and remaining results (S7) |
| Appendix B | generated | script-to-statement map (42 script paths, all exist on disk) |
| Open problems and program | 762 lines | old Open problems, Program, What would close each statement, Conjecture Q and config-split |
| Acknowledgements | end | unchanged |

Assignment rule: a node with a `recorded-v1` own status goes to Tools; a conjecture goes to
Open problems and program; a node in a spine goes to its first spine (S1..S6, seeds first);
any other node goes to Appendix A. Text follows the node it belongs to. Old `\section` headers
inside moved text became `\subsection` (and `\subsection` became `\subsubsection`).
Appendix A holds 82 statements, most of which are not obstructions (proved non-spine results
and blocked-route results). Splitting it further is left for r190.

## Status (stage 2, `v2/scripts/r189_status.py`, commits b7e1771 and the rerun)
A statement is **conditional** if its own citations or its dependencies (ledger deps) cite
PlusOneV1 or IM25, or it depends on a recorded, conjecture or outline node, or its title says
"conditional" / "assumes". Result: 107 of 192 nodes conditional, 85 unconditional.
Conditional theorem and corollary environments are now `proposition`, with the inputs named in
the title, and `Theorem~\ref{X}` / `Corollary~\ref{X}` for them became `Proposition~\ref{X}`
(58 environments renamed, 0 build errors).

Unconditional headline results (Theorems): long Hamilton cycle in every Dirac host and in every
degree at least 3 (`thm:long-hamilton-dirac`, `thm:long-hamilton-wide`), matching into every Dirac
host (`thm:long-matching-into-dirac`), growing-degree concentration of L-factors
(`thm:growing-degree-factor`, `thm:growing-degree-gao`), the multi-colour local limit at linear
densities (`thm:mllt`), moments of the matching count (`thm:uniform-moments`), the second moment of
the peel count at polynomial length (`thm:peel-second-moment`).

Conditional headline results (Propositions): the long step (`thm:long-step`, on PlusOneV1 and
IM25), the matching variance O(1/n^2) (`thm:matching-linear-rate`, on IM25), the factor moment past
sqrt n (`thm:factor-moment-sparse`, on IM25), the factor rate (`thm:factor-rate`), the peel
second moment up to n^{1/3} (`thm:peel-second-moment-third`), and the recorded companion results
(`thm:plus-one-recorded` and two siblings, cited only).

Open: Conjecture Q (`conj:Q`), `conj:config-split`, `conj:residual-moment-bim`,
`conj:residual-factor-sharp`.

The introduction and abstract were rewritten. The old introduction and the status section
(about 230 lines) were replaced. Their content is restated in the new front matter, and every
label they defined still exists.

## Stage 3: narration (`v2/scripts/r189_remarks.py` lists candidates)
- Deleted: nothing that contains a proof or a proved statement.
- Renamed (removed round tags from titles): six remark titles ("Rounds r32--r38 ...", etc.), one
  section ("Results merged from rounds r129 and r140" became "Further cumulant and size-bias
  lemmas"), and "Gap found and closed", "Correction (r185)", "Proof status after r74--r86".
- Why not deleted: the round-titled remarks contain proved claims (for example S1 and the
  growing-degree statement in the r32-r38 remark). Deleting them would drop proved content, which
  the brief forbids.
- Still present: `grep -i` finds 94 lines with a round tag, such as "(r181 ...)" in-line tags and
  correction paragraphs with numerical history. These need a manual pass; they are not deleted.

## Open items (not fixed here)
- Plural references `Theorems~\ref{A} and~\ref{B}` were not converted when A or B became
  conditional; the text still says "Theorem" in those places.
- `thm:factor-moment-conditional` is unconditional under the classification, despite its name.
- Gao20 Theorem 6 is not quoted in Tools. The quotation was not available from the source in this
  session. The Tools section quotes IM25 Theorems 1.2 and 1.3 only.
- BIM25, McK85, Gao21 and Hamiltonicity results are cited in prior art but not quoted.
- Referee items open from r212-r217 (contiguity vs TV in `thm:long-sparse-near-complete`,
  `thm:linear-below-sqrt` K-tail, the nearly-regular matching error term) are unchanged. Their
  statements are now conditional or marked, but the mathematics was not reworked.
- Status table counts statements, not pages; "Appendix A" is a catch-all as noted above.

## Scripts added
- `v2/scripts/r189_restructure.py` (stage 1, reorder)
- `v2/scripts/r189_status.py` (stage 2, conditional classification and renaming)
- `v2/scripts/r189_status_table.py` (generates `v2/paper/status_table.tex` from the ledger)
- `v2/scripts/r189_script_map.py` (generates `v2/paper/appendix_scripts.tex`)
- `v2/scripts/r189_remarks.py` (lists round-titled remarks)

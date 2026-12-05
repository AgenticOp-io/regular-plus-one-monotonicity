# r190: program document (PLAN.md Step 11)

Output: `v2/paper/program.tex` (standalone article, same preamble and theorem environments as `main.tex`).

## What moved
- From `main.tex` "Open problems and program" (old lines 10278-11041), now in `program.tex`:
  Conjecture Q and the config-split conjecture with its remark (canonical peel, what is known), the
  residual-moment-BIM conjecture and its status remark, the sharp residual-factor conjecture, the Program
  subsection (Workstreams A and B), and "What would close each statement".
- Added to `program.tex` as new text (summaries with pointers to the round notes; no new theorem):
  reductions to Q (process-to-Q, the r154 Q <= (U_k)+(L_d) reduction), the (L_d) program with F2/M3, G1, G2, G3,
  (CV) window and M1 named, config-split status, the open inputs of r207-r217, and the retired routes
  (KP on the slot graph r134, Rouche r103, S-gas/(Lam) r102/r106, Ursell r91b, stable polynomials r119).

## What stayed in main
- Statements that `main.tex` cites in the body (thm:residual-moment, thm:factor-moment, thm:factor-rate,
  prop:mid-window-residue, thm:long-step, rem:long-step-window, prop:chain-budget, cor:window-criterion,
  cor:long-step-all-L and their proofs) stay in `main.tex`, under a new heading "Conditional propositions on
  factor moments and long steps". Nothing is deleted.
- `main.tex` keeps a short "Open problems" section (with label `sec:open-problems`) that points to `program.tex`.
- Refs in `main.tex` to the four moved conjectures were rewritten as plain text (`Conjecture~Q`,
  `Conjecture~config-split`, `residual-moment-BIM`, `residual-factor-sharp`, about 42 places). `program.tex`
  refers back to `main.tex` labels with the `M-` prefix via `xr` (`\externaldocument[M-]{main}`, 128 refs).

## Checks
- Counts before/after (HEAD vs working tree): proof environments 182 -> 182 (main 182, program 0);
  statement environments 245 -> 245 (main 239, program 6); labels 269 -> 270 (one new label `sec:open-problems`).
- Build in a clean temp copy: `main.tex` pdflatex twice, 0 errors, 0 undefined references, 133 pages.
  `program.tex` pdflatex twice after `main.aux` exists (needs it for `xr`), 0 errors, 0 undefined references, 7 pages.
- Bibliography: `program.tex` carries its own entries for PlusOneV1, BIM25, Gao20, Gao21, IM25, McK85.

## Not done / caveats
- The "retired routes" and "open inputs" lists in `program.tex` are summaries written this round from
  `v2/notes/STATUS.md` and the cited notes; they were not re-derived. Ursell (r91b) cites STATUS.md only.
- `main.tex` keeps about 340 lines of conditional statements under its new heading rather than moving them,
  because `main.tex` cites them.
- Cross-file refs rely on build order: compile `main.tex` before `program.tex`.

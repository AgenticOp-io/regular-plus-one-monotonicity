# r219: numerical steps in S1-S6 proofs

Status: **PARTIAL**. The two named lemmas are downgraded and propagated; the build is clean. The final confirmation
(no unconditional Theorem/Lemma in S1-S6 with a numerical step) is **not met**: 21 proofs still contain flagged wording.

## 1. lem:contain-short (S1, S2): downgraded

- Numerical step: "the numeric check in the r183 referee note shows that n times the difference from this coefficient
  stays bounded" (the 1/n coefficient of the per-step expansion). The r183 note is itself a numerical check.
- Proof replacement: not possible this round. The per-step expansion of Gao20 Thm 6 to relative error O(1/n^2) with its
  1/n coefficient is not written out in the paper, so there is no derivation to substitute.
- Action: new `hyp:contain-expansion` (Hypothesis, conditional). The lemma is now a `proposition` titled
  "(conditional on hyp:contain-expansion)". Its statement and proof refer to the hypothesis with `\ref`.
- Also replaced three "was checked" claims with the actual argument (all analytic):
  - the limit L^2(1/L-(1-e^{-1/L})) -> 1/2 by Taylor's expansion of e^{-x};
  - h'(1/2) = log(3/2)-1/3 > 0 since e < 27/8;
  - -log(1-x)-x <= x^2 on [0,1/2] from g(x)=x^2+x+log(1-x), g(0)=0, g'(x)=x(1-2x)/(1-x) >= 0.

## 2. lem:residual-window-means (S5, S6): downgraded

- Numerical step: "is verified numerically to relative error O(1/delta + delta/n) in residual_window_means.py". Removed.
  The Stirling computation of the prefactor ratio (n log(n/delta) + O(n(1+1/delta))) is analytic and stays in the proof.
- Unproved step: "the sum over M is a common factor times a ratio bounded away from 0 and infinity" was asserted. It is now
  `hyp:residual-prefactor` (Hypothesis, conditional). The lemma is a `proposition` titled "(conditional on hyp:residual-prefactor)".
- The residual script is labelled an illustration only and is not used.

## 3. Propagation (ledger)

- `python -I v2/scripts/r180_ledger.py`: 190 nodes, 0 unresolved refs. The ledger now also treats a title containing
  "conditional" as conditional (it previously read only the env and the proof refs, so titled-conditional nodes were
  counted as proved). Own/effective counts: proved 178 -> 173 effective; conditional 2 -> 2 own.
- Newly conditional through these two hypotheses (effective status): lem:stub-wedge (now a conditional proposition, with
  its statement referring to hyp:contain-expansion), cor:residual-matching-window (already a conditional proposition in
  the text), and the two hypotheses. Downstream of those, the ledger also downgrades cor:long-step-all-L,
  prop:peel-budget, prop:chain-budget, thm:matching-linear-rate, thm:peel-moments and others (see the ledger for the current count); the r189
  classifier (`python -I v2/scripts/r189_status.py`) reports 6 changed classifications versus the previous run.
- `r189_status.py` now treats own status `conditional` (hypotheses) as conditional and as an input.
- Status table regenerated from the ledger: `v2/paper/status_table.tex`. Differences from before: S1 and S5/S6 counts
  change; the four conjectures moved to program.tex in r190 are no longer in the table.
- Intro: the main-results list does not name these two lemmas, so it is unchanged.
- program.tex: two new open inputs (hyp:contain-expansion, hyp:residual-prefactor) appended to the "Open inputs from rounds r207--r217" list.
- Stale references: `Corollary~\ref` and `Lemma~\ref` to converted items are now `Proposition~\ref` (about 8 places).

## 4. Confirmation scan (not met)

Scan: proofs of unconditional (effective proved / cited-published / recorded-v1) theorem-like nodes in S1-S6, from the
statement line to the first `\end{proof}`, for: numeric, grid, Monte Carlo, MC, checked, four digits. The scan is
`/tmp` only (not committed). Result: **21 nodes** (after merging origin/master, which included r218; r218 removed thm:growing-degree-gao and thm:growing-degree-factor from the list).

Numerical-evidence wording (should be downgraded or reproved; not done this round):
- `lem:cumulant-constant` (S1, S2): "It vanishes at all 49 points of the grid" (a finite grid check).
- `prop:peel-cubic-cancels` (S5): "the bound on the remainder is also checked in floating point at n=400".
- `lem:avoid-overlap` (S5): "The displayed bounds were checked by exhaustive enumeration, script ...".
- `lem:factor-one-dim` (S6): "checked against an exhaustive count of all pairings".

Algebra or symbolic wording (needs the identity written out, or the word changed):
- `lem:edge-cumulants` (S2), `lem:mismatch-shift` (S1), `lem:two-factor-identities` (S1, S2, 3 hits),
  `thm:mllt` (S1, S2), `lem:factor-one-dim`, `prop:overlap-not-weight` (S6), `thm:growing-degree-factor` (S6),
  `thm:long-hamilton-dirac`, `thm:long-hamilton-wide`, `thm:long-matching-into-dirac` (S4; "was checked" for index identities),
  `lem:decomp-overlap`, `prop:aligned-peel`, `prop:im-containment`, `thm:peel-second-moment`, `thm:uniform-moments` (S5),
  `lem:containment-ratio` (S5, 4 hits), `prop:overlap-mass` (S5, S6), `prop:peel-first-not-free`, `prop:cycle-first-order` (S6;
  "constants are checked symbolically", cites a note), `thm:residual-matching-mean` (S5, this file's proof has no hit on
  residual-window itself), `thm:plus-one-recorded` (recorded, not proved here; "not re-checked in this audit").

Not in the list but in the narrower S1-S6 "defers to notes/scripts" flag from the ledger: about 20 further proofs cite
scripts. They do not use the words above, so the confirmation does not count them. A script citation in a proof is still a
pointer to a numerical step if the step is load-bearing; that needs a separate read.

## 5. Build

pdflatex three passes in a clean temp copy (aux/toc/out removed): main.tex 133 pages, 0 errors, 0 undefined refs;
program.tex 8 pages, 0 errors, 0 undefined refs.

## Next

1. Downgrade the five numerical-evidence nodes above with named hypotheses (hyp:cumulant-grid, hyp:peel-floating,
   hyp:avoid-enum, hyp:gao-enum, hyp:one-dim-enum), propagate with the ledger, rebuild.
2. Replace the algebra "was checked" wording with the identity, or downgrade where the identity is not shown.
3. Re-run `/tmp`-style scan (script to be committed as v2/scripts/r219_scan.py if the round continues).

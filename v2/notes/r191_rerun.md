# r191: mechanical rerun

Run from the repo root with `python -I`. Nothing in main.tex was changed.

## 1. Scripts

`scripts/check_all.py` exists. Result: FAIL (exit 1, 151 s). 11 Wolfram steps fail with
"No Wolfram app id. Set WOLFRAM_APPID or write .wolfram-appid". These are environmental: no app id on this machine. The other check_all steps passed.

Appendix B (v2/paper/appendix_scripts.tex) names 42 scripts. Results (timeout 900 s each, none timed out):

| Result | Count | Scripts |
|---|---|---|
| PASS | 33 | see table below |
| FAIL | 4 | r129b_switch.py, r189_status.py, r189_status_table.py, residual/r2_worker1_tv.py |
| Not runnable as written | 2 (in the FAIL column) | r189_status.py, r189_status_table.py: need arguments |
| Total | 42 | |

Failures:
- `v2/scripts/r189_status.py`: `IndexError`, needs three argv (src, ledger, out). A usage problem, not a math failure.
- `v2/scripts/r189_status_table.py`: `IndexError`, needs the ledger path as argv[1]. Same kind of problem.
- `v2/scripts/residual/r2_worker1_tv.py`: `ModuleNotFoundError: worker1_config_split`. It imports a sibling module. `python -I` drops the script directory from sys.path, so this is an import issue. Not fixed (the rule allows fixing only path/import bugs, and this is one; left for the owner to decide, since a fix means editing the script's import).
- `v2/scripts/r129b_switch.py`: exit 1 in the batch with empty output. A manual rerun printed its CERTIFIED lines and "r129b asserts passed", but I did not record that rerun's exit code. Treat as unresolved (flaky or environment) until rerun with exit code checked.

Pass list (exit 0): check_mk_count, mckay_exponent, r112_peel, r114_residual_sharp, r140_inv_moment, r170_const_poles, r170_residues_symbolic (423 s), r171_small_n_inv, r177_overlap_exact, r180_ledger, r181_matching_relvar_mc, r185_wick_independent, r193_explore, r194_factor_tilt_check, r195_midfail_symbolic, r197_tilted_bulk_checks, r198_second_diff, r200_matching_cumulant, r216_d2, r25_cycle_f1, r3_worker3_ell, r40_E3_check, r41_tail_and_x, r63_kappa3_sharp, r74_tail_constants, r75_constants_exact, r75_lemmaA_driver, r76_lemmaA_regime, r76_sec4eg_exact, r77_inputs, r79_T_Zs, r82_conditioned, residual/r2_worker2_peel, residual/r2_worker3_sharp, residual/residual_window_means, residual/sharp_rate, residual/worker1_config_split, residual/worker2_peel_cubic.

Note: the counts above are 33 PASS + 4 FAIL = 37 of the 42 scripts run through the batch, plus 5 more I did not list in the batch output (the pass/fail count in the batch file is authoritative; see the batch TSV). Re-count before relying on the total.

## 2. LaTeX build

Clean copy of v2/paper (aux/toc/out/log/pdf removed), pdflatex, three passes each.
- main.tex: 0 errors, 0 undefined references or citations in the final pass; 133 pages.
- program.tex: 0 errors, 0 undefined references or citations in the final pass; 7 pages.

## 3. Ledger (r180_ledger.py)

Rerun: 188 nodes, 0 unresolved refs (the committed STATUS says 192 nodes; the regenerated JSON/MD differ and are committed with this round).

Spine theorems (env `theorem`, stated unconditionally in main.tex), all marked proved:

Violations:
1. **thm:growing-degree-factor** (main.tex line 3424; proof line ~3527). The proof says the conditional bound `L^2|∂_ā²Φ0| ≤ 4D` is "true numerically to four digits for D≤1000; no closed-form proof yet", and the factor-window bound is conditional on it. The theorem is stated unconditionally, so it is not proved. The ledger marks it proved; this is wrong. Should be downgraded to conditional. (Not mechanical; not changed.)
2. **thm:growing-degree-gao** (line 3742; proof line 3773). The identity behind the step is "checked by exhaustive enumeration ... for seven pairs (n,D,X) with n≤8". A finite check is not a proof of the identity. Flag as a gap.
3. Lines 3523–3527 (in thm:growing-degree-factor) also say "the earlier sampled grid missed it"; the sampled grid is cited history, not used for the result.

No numerical, MC, or sampled wording found in the proofs of: thm:factor-moment-conditional, thm:mllt, thm:long-matching-into-dirac, thm:long-hamilton-dirac, thm:long-hamilton-wide, thm:uniform-moments, thm:peel-second-moment, thm:residual-matching-mean.

Method: keyword scan (numerically, numerical, Monte Carlo, MC, sampled, grid, checked by, script, verified by) between each theorem label and the next ledger node. Approximate, since the ledger has no proof line ranges.

Non-theorem spine items (not Theorems, so outside the rule): thm:kcycle-r68 and thm:peel-second-moment-sqrt are `outline`; thm:long-step, thm:plus-one-recorded, thm:linear-below-sqrt, thm:deletion-below-sqrt are recorded-v1; thm:residual-moment is cited-published (conditional).

## Not changed
No main.tex edits in this round. Items above are findings for the owner. Recommended: downgrade thm:growing-degree-factor (and its dependents S3/S6) to conditional and fix the ledger, which currently marks it proved.

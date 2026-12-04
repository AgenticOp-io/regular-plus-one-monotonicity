# r133a: rerun of r100, r119-r125 scripts (2026-12-03)

Each run: `python -I <script>`, timeout 900s, exit code + last log lines checked.
Logs: `%TEMP%/r133a/*.log`. PASS = exit 0 and the script's own final PASS/asserts line.

| script | result | time | evidence |
|---|---|---|---|
| scripts/r100_ally.py (write-up: scripts/r100_ally.md; no v2/notes file) | PASS | 2s | "ALL r100 CHECKS PASSED"; P3 max ratio 0.949 <= 1 |
| v2/scripts/r119_zr_stable.py | PASS | 45s | PASS; rho*L/n does not collapse for L=2,3,4 |
| v2/scripts/r120_kappa_stein.py | PASS | 70s | "r120 asserts passed" |
| v2/scripts/r121_zero_scaling.py | PASS | 9s | PASS |
| v2/scripts/r122_z2_ssc.py | PASS | 4s | PASS |
| v2/scripts/r123_residual_lw.py | PASS | <1s | PASS |
| v2/scripts/r124_bim_mc.py | PASS | 230s | PASS (MC, numerical only) |
| v2/scripts/r125_peel_n0.py | PASS | 1s | PASS |

No FAILs. This only shows the scripts run and their own asserts hold; it does not re-check the mathematical claims in the notes.

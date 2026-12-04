# Plan: cash in (R2*) and attack the remaining conjectures (r112–r115)

Done: r88–r111 (previous plan, in git history). (R2*) is proved for fixed c,
2 <= L <= sqrt(n)/(3w), n >= n0(Y); L=1 exact (main.tex rem:r2star-status).
Gap 4 (kappa_k, k>=3) stays open and is not needed; not scheduled here
((Z_R) at radius n/L^2 would only reach L=o(n^{1/3}), r103).

All scripts: exact `fractions.Fraction` where possible, run with `python -I`,
asserts pass. Each step appends one line to `v2/notes/STATUS.md`.
Honest outcomes only: "proved", "partial (what is missing)", or "refuted".

## Step 1 (r112): peel past n^{1/3} as an unconditional theorem -- DONE r112+r116 (thm:peel-second-moment-sqrt; IM25 uniform)
The proposition ending at main.tex ~line 2726 says: if (R2*) then
Var P_L/(E P_L)^2 -> 0 throughout L=o(n^{1/2}). (R2*) is now proved.
Audit every other input of that proof (eq:peel-upper, Lemma containment-ratio,
the cubic cancellation, the y-range lambda^{-1}(1+O(L/n)) lying in [1/2,Y]),
fix or prove what is only checked numerically, and promote it to a theorem
with explicit hypotheses. Then state what this gives for the ordered peel
(PROGRAM.md workstream B item 5).
Output: `v2/notes/r112_peel.md`, `v2/scripts/r112_peel.py`, main.tex edit.

## Step 2 (r113): Conjecture config-split (main.tex conj:config-split) -- PARTIAL r113+r117 (CS-can <= (iii'_D)+(Z2)+(A2), all open)
Prove it, prove a weaker range, or find the obstruction. PROGRAM.md lists
what is blocked; do not retry those routes.
Output: `v2/notes/r113_config_split.md`, `v2/scripts/r113_config_split.py`.

## Step 3 (r114): Conjecture residual-factor-sharp, m > 1 -- PARTIAL r114 (thm:growing-degree-gao; large L* barrier)
The open part is the simple-graph transfer of the exact 1-D pairing sum for
delta -> infinity (PROGRAM.md item 3; Theorem growing-degree-factor closes
relvar -> 0 for delta^3=o(n)). Extend toward delta=o(n^{2/5}) or show the
barrier.
Output: `v2/notes/r114_residual_sharp.md`, `v2/scripts/r114_residual_sharp.py`.

## Step 4 (r115): Conjecture residual-moment-bim -- r115 refuted (Bernoulli residual); r118 peel law open
Relative variance o(1) for m-factors of the residual at m=Theta(sqrt(d log n)).
Prove, prove a partial range, or identify the obstruction.
Output: `v2/notes/r115_bim.md`, `v2/scripts/r115_bim.py`.

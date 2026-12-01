# Plan: close thm:kcycle-r68 completely (r84–r86), then R2* gaps (r87)

r78–r83 are done (see `v2/notes/STATUS.md` tail). Per r82, the only parts of
thm:kcycle-r68 (k>=3, 3<=D<=n/(10k), n>=100k^2+1000k) not yet re-audited are:
the two-switch identity, r77's other sec 4(f) steps, and the sec 4(e),(g)
bookkeeping as a whole. Steps 1–3 close those; step 4 is the next barrier on R2*.

All scripts: exact `fractions.Fraction`, run with `python -I`, asserts pass.
Each step appends one line to `v2/notes/STATUS.md`.

## Step 1 (r84): prove the corrected two-switch identity for all n
r65's identity was corrected in r66b to P(B)=P(A)rho+z_w (z_w=P(B,K=d_v)),
checked only by brute force n<=8 (997 triples). Prove it for all n as used in
sec 4(f) of thm:kcycle-r68, including on the conditioned laws of r82.
Output: `v2/notes/r84_two_switch.md`, `scripts/r84_two_switch.py` (proof
check + brute force n<=8). No dependencies.

## Step 2 (r85): re-audit r77's remaining sec 4(f) steps
Every sec 4(f) step that r77/r82 did not re-derive (r82 lists them as "r77's
other (f) steps"): re-derive each constant exactly, on the laws r82 proved the
hypotheses for. Output: `v2/notes/r85_sec4f.md`, `scripts/r85_sec4f.py`.
No dependencies.

## Step 3 (r86): end-to-end assembly of thm:kcycle-r68
One exact script that chains every proved input (r76, r77, r79, r80, r81,
r82, r84, r85) through the sec 4(e),(g) bookkeeping to the theorem's
|eps|<=(0.36k^4+9.6k^3+365k^2+1.4e4 kD)/n^2 (or the corrected r73/r75
coefficients), flagging any input still taken as given. Fold into
`v2/paper/main.tex` (proof of thm:kcycle-r68), recompile with 0 errors,
and mark the theorem fully proved (unrefereed) in STATUS.md only if nothing
is left as given. Output: `v2/notes/r86_assembly.md`,
`scripts/r86_assembly.py`. Depends on steps 1 and 2.

## Step 4 (r87): R2* gaps 1, 3, 4 of r36
Gap 2 is assembled (r63, second proof r83). Remaining for (R2*) past n^{1/3}
toward L=o(n^{1/2}): gap 1 (overlap tail for linearisation; r41 sketch only),
gap 3 (recursion error propagation; r45/r46 numerics), gap 4 (kappa_k, k>=3).
Prove at least one with explicit constants or show a barrier is intrinsic.
Output: `v2/notes/r87_R2star.md` (+ script if numerics). No dependencies.

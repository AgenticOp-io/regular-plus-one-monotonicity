# Plan: close (R2*) toward L=o(n^{1/2}) (r88–r90)

Done: r84–r87 (thm:kcycle-r68 assembled in r86, proved modulo hand proofs in
r77/r82/r84/r85, unrefereed; r87 proved gap 1's overlap tail, reducing gap 1
to Hypothesis R). See `v2/notes/STATUS.md` tail and `v2/notes/r87_R2star.md`.

All scripts: exact `fractions.Fraction` where possible, run with `python -I`,
asserts pass. Each step appends one line to `v2/notes/STATUS.md`.

## Step 1 (r88): prove Hypothesis R
r87 reduced gap 1 to Hypothesis R: for all m<=nL/2 the linearisation
remainder of ln Z_j satisfies |eps_j(m)| <= A L m/n^2 + B m^2/n^3. Prove it
with explicit A, B (it is a gap-2-type cluster-expansion statement about the
dependence on the overlap F∩U; reuse r63/r83). Or show it fails and give the
correct pointwise form and whether r87's argument still closes.
Output: `v2/notes/r88_hypR.md`, `scripts/r88_hypR.py`. No dependencies.

## Step 2 (r89): gap 3, recursion error propagation
Prove the r36 backward-recursion error stays O(L^4/n^2) (r45/r46 have only
numerics, given second-order gamma), with explicit constants.
Output: `v2/notes/r89_gap3.md`, `scripts/r89_gap3.py`. No dependencies.

## Step 3 (r90): gap 4, kappa_k for k>=3 -- BYPASSED by r95+r100 (R2* proved for fixed c, L<=sqrt(n)/(3w)); (Lam) refuted r102; (Z_R) only for L=o((log n)^{1/4}) r92c
Bound the higher cumulants kappa_k (k>=3) needed by R2* (r48 did k=3 only),
uniformly enough for L=o(n^{1/2}), or show the barrier is intrinsic.
Output: `v2/notes/r90_gap4.md`, `scripts/r90_gap4.py`. No dependencies.

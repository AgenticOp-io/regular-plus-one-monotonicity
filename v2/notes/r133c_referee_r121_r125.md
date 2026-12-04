# r133c: referee of r121-r125
Method: read the five notes, recomputed every table entry arithmetically (rho L/n, rho L^2/n, Var/(|C|q(1-q)), S(D), n0 formula), grepped the scripts' asserts, ran r125 (PASS, output matches note). Did not re-run r121 full/r122/r123/r124. main.tex: no edits by these notes found (notes only).

## r121 (zero scaling) - verdict: PARTIAL justified, one prose error fixed
- Table arithmetic all correct. Fixed: "rho L/n flat to ~2%, <3% drift" was false (L=1: -17% over n=8..64, -7% n=16..64; L=2: -5%). Corrected in note. Conclusion "n^1 not sqrt n" survives; a slow log-type loss at L=1,2 not excluded.
- Asserts (lines 61-77) cover the DP-vs-brute check and only loose bounds (0.25<rho L/n<0.6, >0.4 at (32,2),(24,3), L^2 growth at n=16); they do not test the flatness claim. The full table is not checked by `python -I` default run.
- Flag: conclusion is about f_CM only; the f_CM-tracks-f step is tested at n<=10 (<=20%) - already stated in note. "No sign of n/L^2" rests on L<=6 with L^2/n up to 1.5 for L=5,6 (stated).

## r122 ((Z2) SSC) - verdict: PARTIAL justified
- Recomputed exp(S(D)): D=3 1.0347, 4 1.0083, 5 1.0032, 10 1.00025; config limit (1-x)^-1/2 = 1.4142 (D=3), 1.2247 (D=4); S*D^3->1/6. All match. delta_k=mu^k from eigenvalues {1,-1/(D-1)} is correct (trace of transfer power = 1+mu^k).
- Janson SSC is correctly stated as fixed-D only and the D->inf extension is flagged unproved. OK. Note "refuted as stated only for fixed D" is fair.
- Weak spot: nu_3 MC (n=8, 400 hosts) "within noise" of 1.0347 is not asserted tightly (assert line 109 is 2% of pred on a different quantity); treat as illustration only.

## r123 (residual LW) - verdict: PARTIAL/negative justified
- LW formula use is within hypotheses (counts on K_n, near-regular). Ratios .954/.969/.976 give 1-ratio x n = .37/.31/.29, consistent with "~1/n". Asserts: exact count(10,3^10)=11180820, ratio->1, C6 != two triangles, gap shrinking n=10->12. Backs the claims.
- Minor: "3/4 relative-error figures n<=12" - only d=3 ratios are listed in the note; d=4 not shown. The 3.9e-4 / 1.2e-4 gap values are printed by the script, not asserted numerically (only inequality). "No way from LW alone" is an inability claim, not a theorem; fine as stated.

## r124 (peel-law MCMC) - verdict: PARTIAL, but evidence is thinner than the note's reading
- Recomputed Var k/(|C|q(1-q)) with q=Ek/|C|: .73/.73/.76/.88/1.08 - matches.
- Flag: single chain, 6000 single-edge Metropolis steps, no ESS; Var k at n=16 (|C|=96, ~5500 correlated samples) is plausibly off by 20-30%. Assert is only ratios>0.4 and last>first. The statement "no downward trend" is true but the ratio RISES (.73->1.08), which, if real, is super-binomial and not a statement about pinning at all. "sd(k)~sqrt(n delta)" is asserted without derivation. Treat as weak numerical hint only; do not cite as evidence against the conjecture without multi-chain ESS.

## r125 (explicit n0) - verdict: PARTIAL justified
- n0(Y)=max(1e6,6e4 w^2,4000 Y^3) values recomputed for all six c: match. Ran script: PASS; C'_max list and "n_*(1/3)<=1.92e8 at C'=1e8" match output. Honest that IM25 constant C' is not bounded; conclusion is conditional. The 1.92e8 value is printed, not asserted (the only assert is at C'=1e2). Inherited r88/r95 caveats stated.

## Flags (not fixable locally)
1. r121 L=1,2 decline of rho L/n with n not understood (could be finite-size or log loss).
2. r124 needs multi-chain ESS before use.
3. IM25 explicit constant (r116/r125) open.

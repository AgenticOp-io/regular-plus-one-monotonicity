> **SUPERSEDED (r185/r195):** every quote of the residue 287/216 (and 5/3, -131/108, 3/8) in this file is wrong; it came from a diagram list without disjoint-edge links. The exact value is 0 (Delta_2 == 0 identically, see r195_midfail_constant.md, main.tex prop:mid-window-residue).

# r170: repair of thm:mllt-sparse and the lambda-dependence lemmas (audit r165, Issue 1-2, 12)

## Proved / fixed in main.tex
1. **s and ell_0 (Issue 1).** s=10 gave n*alpha^{s+1}=O(n^{-3/8}), not n^{-1}. Now s=16:
   alpha <= C n^{-1/8} omega^{-1/2}, n*alpha^{17} = O(n^{-9/8} omega^{-17/2}) = o(n^{-1}a^{-1}).
   (Any s>=15 works.) The old ell_0=8s+48 was ALSO too small: q <= C n^{-5/24}, so
   n^2 a q^{ell_0+1} <= n^{-2s-10} needs 5(ell_0+1)/24 >= 2s+12, i.e. ell_0+1 >= 9.6s+57.6.
   New ell_0=10s+60 (=220). The truncation error per cumulant is O(n^{2(s-1)} n^{-2s-10}) = n^{-12}
   (text said n^{-8}; still true, now stated sharply). Tilt step "s=10" -> 16.
2. **omega cap (Issue 2).** The conclusion depends on a only, so the statement now has no cap:
   for a >= omega n^{-1/2} use omega' = min(omega, n^{1/4}). The cap is what makes
   n^{eps-1/4} omega^{1/2} -> 0 (rho_s < beta); it is harmless. thm:factor-moment-sparse
   (omega = L/sqrt n) is now covered as written.
3. **lambda-dependence (lem:phi6-varw-delta, c35-delta, k3xxw-delta, k4-delta,
   sparse-package-residues).** New script `v2/scripts/r170_residues_symbolic.py` computes the
   second differences Delta d over m=1,2,3 EXACTLY in Q(a,lambda) (sympy fraction field;
   Wick sums by memoised Isserlis recursion; same weights/diagram sets as the old scripts
   beta_*.py). Output in `r170_symbolic_output.txt`. Result, with beta = residue:
   - p64:  (1-l)/(2 a (l-a)) - (1-l)(13l-1)/(8 l^2)
   - c35:  5(1-l)/(3 a (l-a)) - P35/(6 l^2 (1-l)^2),  P35 = 12l^4+32l^3-49l^2-14l+21
   - k3:   -131(1-l)/(108 a (l-a)) - P334/(432 l^2 (1-l)^2), P334 = 510l^4-3244l^3+2942l^2+598l-927
   - k4:   3(1-l)/(8 a (l-a)) + P4/(1152 l^2 (1-l)^2),  P4 = 662l^4-2824l^3+2172l^2+608l-727
   All four match the previously stated lambda=1/2 closed forms. Residues are exactly
   (1-l)/(2l), 5(1-l)/(3l), -131(1-l)/(108l), 3(1-l)/(8l) for every l in (0,1); the sum is
   287(1-l)/(216 l). Persistence as l->0 with a/l->0 is an identity: a*Delta d = beta (1+O(a/l)).
   Each Delta d has only a simple pole in a (this is the a^{-2}-cancellation of
   lem:sparse-second-diff for these packages).
4. **Constants.** `v2/scripts/r170_const_poles.py`: second differences of K4, T3, T1 are
   -2(l-1)/l, 0, -2(l-1)/l (no a-pole) and K4/4 - T3/12 - T1/4 has second difference 0 for all
   (a,l) (lem:cumulant-constant, symbolically). Consequence: the finite-n 1/n corrections to the
   weight-(-1) terms (E W has n/(n-1), Var X has exact gamma factors) contribute only O(1/n) to
   Delta Re h, not to the 1/(na) residue. (This was an unstated gap in the old argument.)
5. **lem:a-minus-two-class** completeness is now argued: ell_i>=3 and sum ell_i = 2r+4 force
   r<=4 and the multisets {6},{3,5},{4,4},{3,3,4},{3,3,3,3} -- exactly the five packages.
6. **thm:factor-rate-mid-fail** error term corrected to O(n^{-1} + n/L^3) (was "+L^{-2}", which
   is not implied; n/L^3 = n^{-2}a^{-3} is the weight -3 bound). Dependencies stated in the text.

## Not done / still open (be honest)
- **IM25 quotation.** Theorem 2.6 / Lemma 2.7 are used in a specialised form (complex g, product
  of intervals, hat-Delta_t). I could not check it against the source here. thm:mllt-sparse and
  everything downstream (factor-moment-sparse, factor-rate at n^{3/4}, mid-window failure) is
  conditional on that form being correct. Unchanged; text now says so for the mid-window theorem.
- **Diagram weights.** The Wick formulas/weights (1/31104, 1/10368, 1/1296, 1/1152, ...) and the
  covariances gamma_eq, gamma_share, gamma_dis are the ones in the old scripts; I made the
  lambda-dependence exact but did NOT re-derive these constants independently of the scripts.
  A bug there would pass all my checks (they reproduce the old numbers by design).
- **d_1 convention.** For c35/k3/k4 the scripts set d_1=0; the true host-only term is a-independent
  (zero at lambda=1/2), so residues are unaffected, but the stated general-lambda regular parts
  are for that convention.
- **Truncation constants.** I re-did the exponent bookkeeping for s=16, ell_0=220 by hand
  (above), not by a separate check; the rest of the proof (annulus, far region) is unchanged and
  uses only omega<=n^{1/4} and eps=1/24.
- thm:factor-rate-mid-fail remains a "failure" result only for n^{1/2}<<L=O(n^{3/4}), conditional as above.

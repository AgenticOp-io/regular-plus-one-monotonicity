# r107: do we need lambda -> 0 / 1 in (R2*)?

**Status: NOT NEEDED.** Nothing to extend; no Y(n) tracking done (and none claimed).

Script: `v2/scripts/r107_hyp.py` (`python -I`), prints the hypotheses quoted below straight from main.tex; asserts the long-step hypothesis is still Theta(n).

## Why
- (R2*) lives only in Prop `peel-cubic-cancels`, whose only consumer is the conclusion Var P_L/(E P_L)^2 -> 0 for L = o(n^{1/2}) (the ">n^{1/3}" peel flatness).
- That proposition sits in the chain `thm:peel-second-moment-third` / `cor:peel-flat-third` / `thm:successive-peel`, all stated "Fix c in (0,1/2]", with min(e, n-1-e) >= cn (printed by the script, l.1445, 2593, 2637). So lambda = e/(n-1) is in [c, 1-c] by hypothesis, c constant.
- The theorem this feeds is `thm:long-from-peel` / `conj:long-step` (l.351, 1105): hypothesis min(d, n-d, d+L, n-d-L) = Theta(n). Theta(n) means >= c n with c a constant along the sequence, so the fixed-c chain applies directly. (Pass to a subsequence if one wants c literally constant; the claim is for every sequence, and every sequence has some c > 0.) The peeled degrees e_j = n-D+j-1 stay in [cn/2, (1-c/2)n] (cor l.2647-2650).
- Sparse/dense-edge regimes (d = o(n) or n-d = o(n)) are handled by other theorems (Gao20-conditional, complementary/near-complete factor theorems, l.178-184, 413-440, 551-557), not by the peel chain. They never call (R2*), so lambda -> 0/1 never enters it. Complement symmetry is therefore not needed either.

## Consequence for r101's caveat
r101 s3 "Residual conditions: if main.tex claims lambda -> 0 or 1 with n, that is NOT covered" -- main.tex makes no such claim; (R2*) is stated for fixed c only in effect (the "uniformly for y = lambda^{-1}(1+O(L/n))" is within fixed c). Only wording fix suggested: add "c fixed" explicitly to the (R2*) item at l.2723 (not edited here; round rule: only this note + r107 scripts).

## Not done / risk
Did not attempt the lambda(n) -> 0 extension; r100's constants are polynomial in Y=2/c so it would give some Y(n)=n^{small} range, but nothing needs it. Open items from r101 (Lemma Psi at x>3 symbolic, r88 A0 monotonicity, r63 refereeing) are unchanged.

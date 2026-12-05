> Parallel to r181_matching_rate.md, which landed first on master and downgrades the theorem to a conjecture. This note only adds exact checks of the algebra; main.tex edits were superseded by that downgrade.

# r181: referee of thm:matching-linear-rate (S1 linchpin)

Outcome: **partial** (arithmetic of the reduction proved exactly; one imported input not re-derived).

## What was proved (scripts/r181_reduction.py, r181_c2.py; python -I, asserts pass)
- prop:origin-linear: exact series of f(2s-k)+f(0)-2f(s) (eta = natural binary entropy, f(e)=(E0-e)eta((m0-e)/(E0-e))): order-1 term 0, 1/n coefficient equals the stated one; the quoted numerator is the zero polynomial. 1/n^2 coefficient has weighted degree <= 4 (L weight 1, k weight 2), consistent with R = O((L^4+1)/n^2) for k <= kappa L^2.
- L=1 reduction: coefficient is -gamma + gamma k = gamma(k-1).
- W(k) = (4a^2k-2a^2-2ak+1)/(2a^2): exact series of -(n-1)/2 [log w(n-k)+log w(0)-2 log w(n/2)].
- Traces: first = -k/(n-1), second combination formula and its limit 1/2 exact.
- Final cancellation: c(k) = (a-1)(2ak+a-1)/(2a^2); at k=1/(2a) equals -(1-a)/(2a), cancelling the Poisson-tilt excess. Exact.
- lem:mismatch-shift: ||delta||^2/(2w) = gamma k at leading order is immediate (2k(1-a)^2/(2a(1-a))); the rest is a standard bound; sound.
- lem:matching-step-l1: re-derived by hand; the L1 identity sum|P-nu| = E|Z/EZ-1| is correct; sound given the theorem (uses relvar of Z at degree n-1-d and Y at d+1 only).

## What is not proved
The proof takes from PlusOneV1 that, apart from the determinant, trace, radius-shift and origin terms, the three hosts' Gaussian integrals (cubic/quartic cumulants, phase) give no further host-dependent 1/n term. Not re-derived in r181. Evidence for it: the cancellation holds identically in a (a nontrivial polynomial identity) and matches V1's half-rate result at a=1/2. main.tex now says this explicitly.

## Literature
Search found no published O(1/n^2) relative-variance result for perfect matchings in dense linear-degree random regular graphs. Related: Gao, arXiv 2104.11850 (asymptotic normality, d = O(n^{1/7}/log^2 n)); Gao-Isaev, arXiv 2510.21472 (second moment in a configuration-model setting). Hypotheses do not match the linear band; nothing cited as proof. Not read at source in r181.

## Verdicts
- prop:origin-linear: sound. lem:mismatch-shift: sound. lem:matching-step-l1: sound (given the theorem).
- thm:matching-linear-rate: sound with fixes (arithmetic now proved; "checked" replaced by explicit statements); depends on the V1 input above, flagged in the proof. thm:long-step not made conditional.

# r187: S5 ordered peel, referee of the peel-sqrt outline

Verdict: **GAP for promotion; the outline stays a deferred outline.** No main.tex edit (its status paragraph already says so). The internal algebra was not re-derived line by line (see "Not checked").

## Scripts re-run (python -I)
- v2/scripts/r116_im25_uniform.py: ok (cycle-type R values; T-only is not enough).
- v2/scripts/r125_peel_n0.py: PASS. n_0(Y) explicit; n_IM enters only through C'.
- v2/scripts/r139_a0.py: PASSED. A0(Y) <= 1.2 Y^5 for Y>=3, interval-certified over 76 pieces (this is the r110/r139 interval check, which uses the r88 steps as input).
- v2/scripts/r177_overlap_exact.py: PASS (n=6,8; L<=2 only).
- v2/scripts/r112_peel.py: all asserts pass.
- scripts/r88_hypR.py (repo root, not v2/): part1 ok (312 brute-force instances), grid max A0 = 266.00 <= 420, claim 270.
- scripts/r100_ally.py: ALL CHECKS PASSED.
- v2/scripts/r105_psi.py: all asserts passed.
- Not re-run: r110_a0.py ran (A0 bound 266.11, interval). Nothing else.

## Findings
1. **Range of (R2*).** The outline needs (R2*) at y* in [1, Y], Y = 2/c >= 4 for c <= 1/2. r88 proves Theorem R for y in [1/2, 3] only. The range up to Y rests on r100 (polynomial constants in Y; script passes) and on r105 (Lemma Psi for x in (3,Y], a hand proof, PASS by script, unrefereed). So the outline's y-range depends on r105, which is not in the outline's inputs list (Remark rem:peel-sqrt-depends cites only r110 and the r88 steps). **Fix: add r105 to that list.** I did not edit the tex for this.
2. **r88 hand steps.** Theorem R's structure (exact identity, bounds on S, crude one-edge bound, x-bar, assembly) was read and is consistent with the script (brute force on n=10,12, identity exact in Fractions). Step 5 (the ln(1+(y-1)p) expansion with |t|<=2p_U) and the constant A0 come from a grid over n in {1e6,...,1e14} and L grid; r88 itself says the grid is not a symbolic proof for all n. So (R2*) remains conditional on that grid. This is the open item since r157 item 3, and nothing in this round closes it.
3. **IM25 Thm 2.5 uniformity (r116).** The argument is that each hypothesis is a fixed-X row-sum bound, so no host average is used. It holds given row sums O(L) for every X with max degree <= 2L (lem:containment-ratio). The IM25 proof itself was read, not refereed. n_IM(c) is still not explicit (r125).
4. **r177 overlap lemma.** Not on the outline's path. The outline cites lem:containment-ratio, eq:peel-upper and prop:peel-cubic-cancels. lem:decomp-overlap appears in the converse (prop:peel-cubic-gap, lines ~3159-3163), which the outline does not use. The exact check at n<=8 cannot test an O(L^3/n) claim (L^3/n is 1 at n=8, L=2), and the Jensen constant is not explicit. The lemma is sound as far as it goes, but it does not feed the outline. The prop:peel-budget recurrence it was meant for is still OPEN (r177 part a).
5. **Outline logic.** Lower bound is Cauchy-Schwarz (correct). Upper bound: the cubic-term cancellation A + B/(2 lambda) - (1-lambda)^2/(2 lambda^2) = 0 is asserted in the sketch, and r112 says it is checked exactly; I did not re-derive it. The n_*(c) bookkeeping is consistent with r125.
6. **Statement scope.** Corollary cor:peel-flat-sqrt says "rate O(n^{-1/2}) at L = c' sqrt n", which follows from the L^2/n bound with L <= sqrt(n)/(3w'). Consistent. Its content adds nothing beyond cor:long-step-all (r143), so promotion has low payoff.

## What would make it a theorem
- A refereed read of the r88 hand steps, plus a symbolic (not grid) proof of the A0 bound for all n >= 1e6.
- An explicit C' in IM25 Thm 2.5 (or an explicit n_IM(c)).
- r105 added to the input list, and refereed.

## Not checked
- The sketch's algebra for the L^3/n cancellation (only asserted via r112).
- The IM25 Thm 2.5 proof itself.
- r110/r139 interval arithmetic beyond the script's PASS.
- pdflatex build: no tex edit made, so not run.

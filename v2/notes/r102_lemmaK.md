# r102: replacement for Lemma K -- NOT proved (blocked); one new numerical fact

Script: `scripts/r102_pairzeros.py` (`python -I`, a few seconds, asserts pass). main.tex untouched.
Read first: r90, r92 (5, 6), r98. Labels: PROVED / NUMERICS / OPEN.

## Verdict
**No Lemma K' proved. (Z_R) is still OPEN for L beyond o((log n)^{1/4}).** I did not find a new argument; this note only records one
numerical fact and which statement I think is the right target. Nothing below is a proof.

## NUMERICS (new): per-pair zero radius
By the sigma-relabelling (r92 6.1), f(x) = E_{F,H} g_{F,H}(x) with g_{F,H}(x) = E_sigma x^{|sigma F cap H|}, a polynomial that depends
only on the pair (F,H) of L-regular graphs. Exact enumeration of all n! permutations, F,H independent from nu_L (random sampling):
nearest zero of g_{F,H} to x=1, in units n/L:  (n,L)=(8,2): min 0.389, median 0.421 (12 pairs); (8,3): 0.375 / 0.390 (12);
(10,2): 0.416 / 0.416 (3). Compare exact f: ~0.44 (r92 3). So even for a FIXED pair there is no zero closer than ~0.4 n/L: the radius n/L is a
property of the sigma-average itself, not produced by averaging over (F,H). Tiny n, few samples; supports but does not prove it.

## Why this matters for the target (OPEN, stated precisely)
r92c's Lemma M bounds E_sigma C(T,k) uniformly in (F,H) but only up to e^{O(k^2/n + L^4 (k/L^2)^{3L/2}/n)}, which is additive and caps R at ~log n/L^2.
A route to n/L would be: (Pair) for every L-regular pair (F,H), g_{F,H} has no zero in |x-1| <= c n/L and
|arg g_{F,H}(1+u) - u kappa_1| <= pi/4 there (uniform sector). Then f = E g_{F,H} is zero-free by convexity of the sector (average of numbers in a
sector of opening < pi is nonzero). (Pair) makes no use of nu_L (so no disjointness conditioning, no Lemma K, no switching), but needs a zero-free
theorem for sigma-sums E_sigma Prod_{e in F}(1+u 1[sigma e in H]) with a sector bound; the exponent is Sum over e in F of an indicator of a *permutation*,
which is a partition function of a bijection model, not a permanent, so Barvinok's permanent machinery does not apply directly. I did not prove it.
Note the sector requirement is what the circular step (b) of r92 2 demanded; the per-pair numerics at least show no obstruction at small n.

## Not done
No proof of Lemma K', of (Pair), of any step beyond r92c 6.3. Radius statement unchanged: PROVED only for L = o((log n)^{1/4}) (and L=1 to n/10).

# r166: fixes after the r165 audit, and the strongest unconditional theorem (2026-12-04)

## 1. Fixes in v2/paper/main.tex
Sandwich rate 1/9 means delta = eps0*d = d^{8/9}(log n)^{1/9}. Replaced every stale d^{2/3}(log n)^{1/3} (prop:bim-residual-scale, rem:residual-unconstrained, prop:residual-sublinear and proof, BIM-range computation, prop:switch-not-bulk and neighbours, residual-nearly-reg remark, prop:free-not-residual, prop:residual-sharp-bim, rate-1/3 in thm:selection-reduces proof, thm:window wording).
Derived consequences, recomputed:
- Range: delta(d+delta)^2 = d^{26/9}(log n)^{1/9} = o(n)  <=>  d = o(n^{9/26}(log n)^{-1/26}). Log power was -1/3, now -1/26 (4 places).
- prop:residual-sublinear: delta = o(n) iff d = o(n^{9/8}(log n)^{-1/8}) (was n^{3/2}(log n)^{-1/2}); still holds for all d <= n.
- m^2/delta^3 = Theta((log n)^{2/3} d^{-5/3}) (was claimed Theta(1/d)); still ->0 for d/log n -> inf.
- m/sqrt(delta) = Theta(d^{1/18}(log n)^{4/9}) (was d^{1/6}(log n)^{1/3}).
- BIM-range check: D^3 = O(d^{8/3}(log n)^{1/3}), L^7/(D^2 n) = O(d^{31/18}(log n)^{59/18}/n); both o(1) at d = o(n^{9/26}) (exponents 12/13 and 31/52 < 1).
Not fixed here (need math, listed in r165): the wrong proof steps (aligned-peel-square, avoid-overlap, peel-budget range, host-switches, iii-as-tail Markov direction, triangle-proxy, switch-not-bulk Jensen, peel-from-factor, factor-rate hypotheses, mllt-sparse remainder, etc.). None feeds Theorem U below. thm:window text still says 1/9; the "process-optimal" label now only appears as the name of the unverified 1/3 rate.

## 2. Theorem U (main.tex Sec. "An unconditional nesting theorem", thm:unconditional-matching-gap-all)
Statement. n even, 1 <= d <= n-4, dn even. There is a coupling (G,H), G ~ mu_d exactly, H ~ mu_{n-2} exactly, P(G not subset H) <= eps_n, eps_n -> 0 independent of d, and = 0 if d <= n/2-1. Deletion length L = n-2-d (>= n/2-1 for d <= n/2-1).

Dependency chain.
1. D := n-1-d in [3, n-2], Dn even. C ~ mu_D (complement of G ~ mu_d; complement is a bijection of d-regular and (n-1-d)-regular graphs).
2. Perfect matching M in C, uniform among matchings of C, chosen S_n-equivariantly.
   - D >= n/2: Dirac => Hamilton cycle => perfect matching (n even). PROVED, failure 0.
   - 3 <= D < n/2: P(C Hamiltonian) = 1-o(1): CITED (Robinson-Wormald 1994 for bounded D; Cooper-Frieze-Reed 2002 up to c0 n; Krivelevich-Sudakov-Vu-Wormald 2001 for D >= n^{1/2} log n). On the complement event M is an independent uniform matching of K_n.
3. Marginal of M exactly mu_1: law of (C) is S_n-invariant, the event {Y>=1} is S_n-invariant, S_n transitive on perfect matchings => mixture exactly uniform.
4. H := complement(M) ~ mu_{n-2} exactly; G ∩ M = ∅ on {M ⊂ C} gives G ⊂ H.
5. Uniformity in d: the o(1) is a statement over sequences D_n; sup over D in [3,n/2) of the failure probability tends to 0 else some sequence violates it.

Explicit ranges: all d in [1, n-4]; failure exactly 0 for d <= n/2-1; o(1) beyond (quantitative rate is not tracked by the cited results as used here).

Scope limits. Upper degree is n-2 (not Conjecture Q; not four linear margins). Hamilton-cycle analogue gives no exact mu_{n-3} marginal (complement of a uniform Hamilton cycle is not uniform among (n-3)-regular graphs); the section says so.

## 3. Citation check
Not re-read at theorem level (papers not retrievable offline). Secondary sources actually read this round:
- Frieze, Hamilton cycles in random graphs: a bibliography (arXiv 1901.07139), Sec 3.1: G_{n,r} Hamiltonian whp for 3<=r<=n^{1/5} (Frieze, unpublished), improved to r<=c0 n by Cooper-Frieze-Reed; KSVW proved the same result for r >= n^{1/2} log n. Bounded r: Robinson-Wormald. Matches what main.tex uses.
- Condon-Espuny Diaz-Girao-Kuhn-Osthus (arXiv 1903.05052): CFR02 and KSVW01 together give Hamiltonicity for d allowed to grow up to n-1.
NOT verified: the exact constants quoted in thm:long-hamilton-wide (10^7 <= D <= c0 n in CFR Thm 1(b); KSVW "Theorem 2.4" with D <= n-4). The qualitative statement (3<=D<n/2 Hamiltonian whp, uniformly over sequences) is confirmed by two independent surveys; the theorem numbers/constants should be checked against the originals. Dirac's theorem and the S_n argument are self-contained.

## 4. What is proved / not proved
Proved (given the cited Hamiltonicity): Theorem U; Dirac-range couplings (matching-gap d<=n/2-1; matching and Hamilton cycle into every mu_D, D>=n/2) with exact marginals and zero failure; the wide matching/cycle couplings.
Not proved: Conjecture Q, config-split, BIM-length residual, anything at rate 1/9/1/3, the sublinear and growing-degree theorems (companion / hyp:gao6), thm:selection-reduces (item (iii) expected to fail). The long step at linear length is not new (BIM25).
Also not done: the listed wrong proof steps in r165 remain unrepaired; main.tex was not re-audited after this round beyond the edits above.

Outcome: PARTIAL. No new range proved. The window n^{2/5}(log n)^{-1/5} <~ d = o(n) stays open; this note fixes why each proposed route fails and states the exact missing estimate.

# r136: closing the (Z2) growing-D window

Analysis only, no script (nothing numeric would discriminate; the barriers are structural). Inputs: r123, r130, main.tex thm:growing-degree-gao, rem:growing-degree-gao-scope, thm:mllt-sparse, thm:factor-moment-sparse.

## Setting
E Z^2/(E Z)^2 = exp(S(D))(1+o(1)) is known for D^3=o(n) (McKay), L*D^2=o(n) (Gao, Hyp gao6), and for linear hosts (MLLT). In the peel regime L*=m~sqrt(d log n), the gap is d in [n^{2/5-}, o(n)].

## Routes checked
1. **Liebenau-Wormald / McKay sparse-to-dense (degree-sequence counts).** Dead (r123, re-checked against the proof structure). The four-pairing decomposition needs P(X subset G(n,D)) for X the union of two m-factors, i.e. counts on K_n minus X. LW covers K_n only. The correction beyond degree sequence is structural (C6 vs 2 K3 differ at relative 1e-4 at n=10), so a degree-only formula cannot supply it. LW's error is also an unspecified n^{-c}, while we need o(1) after summing over nm edges.
2. **Isaev-McKay complex martingales.** Same obstruction: they give integrals for counts with forbidden/prescribed edge sets only with error terms again polynomial in D/n per edge; I found no statement with forbidden edges of size nm in the sparse regime, and I did not find a way to derive one without redoing Gao's switching with the cancellation described in route 4.
3. **Interpolating from the linear-host theorem.** thm:mllt-sparse requires lambda-a >= c and 1-lambda >= c (error O(1/(n a^2)), weights, Sigma >= c^3 D_a all use lambda bounded below). For lambda=d/n->0 the Gaussian domain |chi(u)|<=exp(-c1 sum w_i|u_i|^2) still holds, but the cubic/quartic cumulant terms grow like 1/lambda, and the cancellation c3+c1-2c2=0 (lem:cumulant-constant) is only proved at fixed lambda. Interpolation in lambda has no mechanism: Z^2/(EZ)^2 is not monotone or analytic in D, and the two ends (D^3=o(n) and D=Theta(n)) are separated by a polynomial window, not a compact set. A genuine sparse MLLT would need the whole saddle-point expansion carried to order (1/(n lambda))^{O(1)} with lambda-explicit constants, i.e. a new theorem of the length of the existing linear one.
4. **Cancellation in Gao's error (the only route that looks plausible).** rem:growing-degree-gao-scope notes the per-edge error D^2/n^2 of Hyp gao6 is attained at the empty host, but X and 2F have nearly equal edge counts, so a smooth second-order error cancels in the ratio P(X)/P(2F)^... . Making this rigorous needs the next term of Gao Thm 6: P(X subset G) = prod(...)exp(Phi(X)+Psi(X)+O(err_2)) with Phi, Psi explicit functions of degree sequence and edge count of X, and err_2 = o(1/(nm)) per edge-sum. With err_2 of order (D^3/n^3)*|X|-level one gets the threshold m D^3/n^2 = o(1), i.e. d^{7/2}(log n)^{1/2}=o(n^2), d=o(n^{4/7}) (heuristic, assuming such a second-order Gao expansion holds uniformly).

## Exact missing estimate
(M) A uniform second-order subgraph probability: for X of max degree <= m with |X|<=nm, delta=D,
P(X subset G(n,D)) = prod_{v}(D)_{x_v}/(n-1)_{x_v} * exp(Phi_2(X)) (1 + O(m D^3 / n^2 + m^2 D/n^{...})) with Phi_2 explicit (edge-count and degree-sequence quadratic form), uniformly in X, and Phi_2 evaluated on X=union of two m-factors cancels against the corresponding term for 2F in the second-moment ratio.
Given (M) the existing proof of thm:growing-degree-gao goes through with L*D^2/n replaced by L*D^3/n^2, extending the range to d=o(n^{4/7}(log n)^{-1/7}) under mu_D. Beyond n^{4/7} the window up to o(n) would still need either (M) at higher order or a sparse MLLT (route 3).

## Status
- Nothing new is proved here; the n^{4/7} figure is conditional on (M), which I did not derive.
- Retired for this problem: LW degree-sequence enumeration (r123), interpolation from linear hosts.
- Still open independently: the nu_D transfer (UI, r130/r135).

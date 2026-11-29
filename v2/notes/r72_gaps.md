# r72: ledger of remaining open items (statements, dependencies, attacks, dead ends)

Source: STATUS.md (through r69), PROGRAM.md, v2/paper/main.tex (Sec. Open problems), notes r6*, r25-r69, memory notes. Nothing new proved here; this is a reading of the state. Labels: [P] proved, [S] sketch/numerics, [F] false/closed. Where I could not locate the statement verbatim I say "reconstructed".

Notation: G ~ G(n,d) uniform d-regular; D host degree; L or m factor length; delta residual degree; Z = number of L-factors of a D-regular host; N(d) = number of simple graphs with degree sequence d; Y = a/abar = d nu_D/d mu_D.

## 0. Dependency map (what implies what)

```
L1' (uniform-in-D local variation of ln P(simple), O(D/n^2)) --Stein/Janson/Bethe (r47)--> (R2*) past n^{1/3}
(M) [4th-cumulant form of L1'] --> L1'            (but r67c bypasses (M) for the cycle statement only)
R2* (+ gap 2/3/4 of r36) --> factor second moment past n^{1/3} on sublinear hosts --> peel past n^{1/3}
residual-moment-bim --(+ residual-law comparison, "avoid-G-host" repaired)--> exact +1 / Chernoff chain d+m, m=Theta(sqrt(d log n))
config-split  <=>  d_TV(nu_D, mu_D) -> 0 (iii')   --> Q (Theorem process-to-Q, also needs BIM Conj. 1.3)
Q: conditional on (config-split) AND BIM Conjecture 1.3 (external, not provable here)
```
Independent clusters (no known implication between them): {L1', (M), R2*, peel-cubic}, {residual-moment-bim, residual-factor-sharp, delta-large}, {config-split, Q}, {lower tail of Y}.

## 1. Lemma (M) and L1'

**Needed statement (L1').** For degree sequences d, d' differing by a local move (B=2: d' = d + e_u - e_v, and M-changing moves, i.e. the edge total changes) with all d_i <= D <= n^c:
ln N(d')/N(d) = Phi(d,d') + O(D/n^2), with Phi the explicit McKay-Wormald G0+G1 main term, uniformly in D (not only D<=c(ln n)^{1/4}). (M) = the same stated as a 4th-cumulant / ratio-of-ratios bound.

**Proved.**
- r62 [P]: B=2, M-preserving, on a D-regular base, all D<=n/(16e), error <= C D/n^2, via the exact switching identity N(d+e_u-e_v)/N(d)=E_d[(d_v-K)/(d_u+1-K)], K=codeg(u,v)+1{uv}, plus factorial-moment bounds on K. Fixed-D constant -(D+1/2-1/D) (r59's -(13D-1)/12 only right at D=3,4).
- r64: the bijection is degree-sequence-free (checked on 2 non-regular bases).
- r65 corrected by r66b: one-step identity is P(B)=P(A)rho+z_w; one regular-base M-changing step has error ~1000/n crude.
- r66: with G0+G1 the one-step error is O(D/n^2+D^3/n^3), modulo r65 constants.
- r67b [P, hand constants, DP check n<=32]: (M)/L1' on near-regular bases D/2+1<=d_i<=D, 12<=D<=n/600, via Euler identity d_u N(d)=sum_v N_d(uv) + corrected 2-switch. M-changing step = Phi+O(D/n^2).
- r56 [S]: exact DP to n=40, error ~n^-2, linear in D.
- S1 (r32) [P]: Bonferroni/collision bound uniform in D; limited to D<=sqrt(ln n) by absolute-value Bonferroni (r40).

**Not proved.** Non-regular bases with low-degree vertices (z-term blows up for degree-1/2 vertices, r67b); M-changing step on non-regular base (r66b: base marginal only to relative 1/n, true -0.7/n gap); D>>n^{1/4} on arbitrary bases; the direct 4th-cumulant form of (M) is bypassed, not proved (r61b: no derivation of r59 closed form).

**Attack.** Extend r67b's Euler-identity route to bases with d_i in [1,D]: handle the z-term by conditioning on the low-degree vertices (peel them off, they are O(1) switches each). Needed lemma: P_d(uv)=p_hat(1+O((1+sbar)D/n^2)) with no lower degree bound. Alternative: differentiable Isaev-McKay (r34). 
**Dead ends.** All-edge zero-free interpolation (r47: false at D=2 and D=n-3 Hamiltonian-cycle host, r49); plain Kotecky-Preiss (r44: q_k not product-form); absolute-value Bonferroni (sqrt(ln n) intrinsic); r65 two-switch identity without z_w; r61 strong log-concavity rate (too weak, r63).

## 2. Cycle theorem status (not an open gap, but where the constants sit)

thm:kcycle-r68 [P modulo hand arithmetic]: E C_k=(D-1)^k/(2k)(1+f1/n+eps), k>=3, 3<=D<=n/(10k), n>=100k^2+1000k. T=129.6, Zs=66.355 proved closed form (r69). Lemma A' brute-forced (148 instances). **Residual non-rigor:** section 4 constants are single-pass hand arithmetic; needs an independent re-derivation or machine check (interval arithmetic). Independent of everything else here. It settles k=4 of (R2*) for D<=n/(10k) only in the cycle-count sense; it does NOT give the factor second moment.

## 3. (R2*) past n^{1/3}

**Statement.** With w=y-1, T=|F1 cap F2|: log E[y^T] = sum_k w^k kappa_k/k! + o(1) is controlled for n^{1/3}<L<=o(n^{1/2}), i.e. the second moment of the L-factor count equals the product-formula prediction to 1+o(1). Reduction (r6_R2star): equivalent up to constants to (B*): |kappa_k|<=C^k k! L^{k+1}/n^{k-1} for all k>=4, L<=n/4; tail then 2(Cw)^4 L^5/n^3, o(1) up to L=o(n^{3/5}); k<=3 terms o(1) exactly for L=o(n^{1/2}).

**Proved.** kappa_1..3 exact (r2, r4). t3=O(L^3/n^3) (r35). r57: tail t>2/n of gap 2 [P], explicit constants. r61: pure-case Gamma step for L=o(sqrt n), error O(L^3 n^{-3/2}) (too weak, r63). r63: sharp tilted |kappa3|<=4205 n^-5 by integration by parts on J=[3/(4n),5/(4n)]; gap 2 assembled |ln Z-F2|<=(125w^3+50w^2e^{2w^2})Lam^3/n^2, Lam<=sqrt n, n>=6e4 w^2, per-factor form only, hand constants, not refereed, quoting Penrose/Mayer. r41: a-priori tail P(m_j>=CL^2)<=e^{-cL^2} one-step switching only. r45/r46/r48: gap 3 contractive; slope error 0.083 L^4/n^2 for k<=2 clusters; k=3 clusters o(1) at L=o(n^{1/2}) numerically. r50: cumulants c_k~n^{-(k-1)} through k=4 numerically.

**Open (r36 gaps).** (1) overlap tail for linearisation (r41 sketch only); (2) signed KP constants / cluster remainder k>=4 and overlap fluctuations (r55 fixed t<=2/n only); (3) backward map error propagation (numerics only); (4) kappa_k, k>=3 in rigorous form. Still only L=o(n^{5/12}) plausible via 4th order (r57).

**Implication.** L1' (uniform D) is what Stein/Janson/Bethe reduce (B*) to (r47). So R2* depends on section 1; gaps 1-4 are additionally independent of L1'.

**Attack.** (a) Prove (B*) for k=4 only, as the 4th cumulant of the pair-overlap, via r67c-style product-of-conditioned-edge-marginals (it bypassed (M) for cycles; factor overlaps are unions of cycles/paths, so the same marginal expansion may give kappa_4 directly). (b) Crude bound beyond K0 via r41 tail + log-concavity of N_j (numerics D=3..5, n<=10, r51).
**Dead ends.** Switching bounds p_S<=(n-4|S|-4L)^{-|S|} (relative error O(L^3/n), one-sided, blind to connected part n^{-(k-1)}); Gaussian decoupling (r44); no route closes gap 2 (r51); zero-free interpolation (r47/r49, section 1).

## 4. Exact nesting for d = omega(sqrt n) (reconstructed)

I did not find a single named statement; reconstructed from abstract and r40-r41 + Dirac material: exact +1 (and Chernoff +m) nesting G(n,d)<=G(n,d+m) for sublinear d past sqrt n **without** assuming Gao's conditional edge probabilities, and with matching/L-factor chains past sqrt n.
**Proved.** v1: +1 nesting at every growing degree, assuming Gao Thm 6 for min(d,n-d)=o(n) [conditional]. v2: matching nesting into every Dirac host (d>=n/2) and every growing degree (thm:long-matching-growing, w.p. 1-o(1)); Hamilton cycle d>=3 via regular-graph Hamiltonicity; one-deletion Theta(n) from d<=n/2-1 to n-2; long-step (every L=o(n), two linear margins); factor-moment for n^{1/2}=o(L)=o(n) on linear hosts; co-length-one on sublinear hosts.
**Open.** Factor moment on sublinear hosts for n^{1/3}<L<=n^{1/2}... and generally L=omega(n^{1/3}) with D=o(n): this is R2* (section 3). The Gao hypothesis is external.
**Depends on:** R2*, plus the residual container (section 5) for the Chernoff increment m=Theta(sqrt(d log n)).

## 5. Residual container / residual moment at BIM length

**Statement (Conj. residual-moment-bim).** In the matching-peel setting, m=Theta(sqrt(d log n)), the number of m-factors of R=G0* minus G, conditionally on G, has relvar o(1) (exact-degree-conditioned form: Var(Y|G,deg R=g)/E^2 -> 0).

**Proved.** Matchings m=1 on McKay scale delta(d+delta)^2/n=o(1) (Thm residual-moment, exact g). Fixed delta>=3, every 1<=m<=delta-1 (fixed-degree-factor, exact 1-D hypergeometric sum). Unconstrained (regular host) every m with delta^3=o(n), min(m,delta-m)^7=o(delta^2 n), min(m,delta-m)<=(1/2-c)delta (growing-degree-factor) -- covers the BIM range on the McKay scale. Window conditioning (not exact g) DIVERGES.

**Open.**
- (i) residual-factor-sharp: rate O(m^2/delta^3), m=o(delta^{3/2}), incl. withdrawn 1<m=o(sqrt delta): needs Laplace at overlap K~nm^2/(2delta); switching bound accumulates exp(O(nm^3/delta^2)) (switching-sparse-mode); uniform overlap fails (overlap-mass).
- (ii) delta->infinity simple-graph transfer of the exact pairing sum to relative o(delta^-3).
- (iii) the band m~delta/2; nearly regular hosts (the residual degree sequence is near-regular, not regular: this is where r4w2 bites, section 8).
- (iv) residual-law comparison (residual-two-gaps) / sparse MLLT: linear-margin weights degrade to Theta(lambda) as lambda->0 (mllt-vanishing-margin), so mllt-sparse does not transfer.
- (v) repaired avoid-G-host: the form Z/E[Z|G,deg R=g]->1 is FALSE (r37: Lambda shift sqrt K, TV->1); repaired target Z/E[Z|G,g,Q(H)] untouched. residual step 2 (m-factor host avoidance) never redone (limit-killed worker).
- Formal package scale Theta(n/(delta m)) (bim-residual-scale) conditional on residue persistence; package-not-persist: cannot persist at m=1.

**Attack.** Condition on a host statistic (assortativity sum y_i y_j, r4 Sec 8, unproven); or a config-model substitute for MLLT; or run the 1-D hypergeometric sum with the McKay weight lambda(sum (a_v-abar)^2) (Prop overlap-not-weight) and Laplace at K~nm^2/(2delta).
**Dead ends.** Uniform-overlap factor 1+O(K/delta); window-only conditioning; MLLT weights at lambda->0; sprinkle/hybrid.

## 6. Near-regular second moment (r4w2) [F, closed]

For host h_v=hbar+y_v, E_pair Z^2/(EZ)^2 = E_pi f(S) exactly; the pi-mean of sum r^2/h exceeds f's minimiser by ~D^2 sum y^2/hbar^3 (~n for G(n,p)), so log ratio K~n/(2 eps^2 D)>>D^2. (A) plain second moment given degrees is FALSE for typical G(n,p) hosts; (B) concentration closed. Do not retry. Consequences: items 5(iii) and 7 must condition on a further statistic, or use a different method. r67b/near-regular L1' (D/2+1<=d_i<=D) is a different object (cycle counts / N ratios, not Z second moment) and is unaffected.

## 7. config-split and host-restricted TV

**Statement.** (iii'): TV(nu_D, mu_D)->0 where nu_D is the planted law of the D-regular graph obtained by peeling an m-factor from the rate-1/3 residual, m=Theta(sqrt(d log n)); equivalently Y=a/abar->1 in mu_D-probability, with nu_D(G0)=p^{Dn/2}E[1/N|G0 subset G].
**Proved.** Only single orbits D in {1,n-2}. iii-two-sided: a-c_n=I_low-I_surv; n=6 two-sided 0.019c_n (C6) vs pointwise 1.15c_n; n=8 MC: C5 u C3 still ~0.09 c_n below the mean (exact finite counterexample-like gaps: pointwise flatness not the right target). Edges under nu_D match mu_D; triangles need flat class weights. iii requires TV, not N/EN->1 (r6_iii_requirement).
**Open.** Y->1 in probability. Heuristic [H]: log-normal obstruction (sd log N = sqrt K -> inf) is harmless since the conditional law of the host statistic S given G0 depends on G0 only via 4-cycle and higher cycle counts, effect K*O(D^a/n)->0. Unproved.
**Implied by:** nothing proved; depends on 5 (residual container) and on a flatness-of-1/N-conditional-on-containment statement.
**Attack.** Use the r67c/r69 cycle-count theorem to control G0-dependence of E[1/N|G0 subset G] through cycle counts (small subgraph conditioning), i.e. show log Y = sum_k c_k (C_k(G0)-EC_k)+o(1) with C_k concentrated. This is the first place the k-cycle theorem is plausibly an input. Tilt comparison under mu_D / orbit-flat inverse counts (STATUS Next 2).
**Dead ends.** Target c_n contain-first mean biased; switches (N->inf, log bound D^{O(1)}); BFS depth D exp(O(D log D)); second moment of N (pairwise p^-(K12-K012)); Bernoulli residual diverges; regular-plus-sprinkle TV positive; exact n=6,D=2 ratio across iso-types in [1.07,1.16] so literal Z_1 not flat.

## 8. Peel second moment past n^{1/3}

**Statement.** Theorem peel-second-moment-third is exp(+-C(L^3+1)/n); needs exp(+-o(1)) for L up to n^{1/2}: cancel the averaged cubic after quadratic cancellation (peel-cubic-gap), or show D(F) multiplicatively flat on the mu_L-bulk (peel-transfer-threshold; FJS insufficient). **Proved:** two-sided sandwich below n^{1/3}. **Depends on** R2* (section 3), probably L1'. **Dead end:** one-sided bounds.

## 9. Other open pieces

- **Q (Conj. Q)**: C*, d>=C log n, eps>=C sqrt(log n/d): needs config-split AND BIM Conj. 1.3 (external); not provable here. Binomial thinning, hybrid, sprinkle: dead.
- **Lower tail of Y (matching count)**: blocked, no route.
- **Residual moment past McKay scale** delta(d+delta)^2/n not->0: depends on L1'-type uniform-D estimates.
- **factor-rate below n^{3/4}**: the order-1/(na) second difference, mid-window fails (Thm factor-rate-mid-fail).
- **growing-D cycle f1 error**: now covered by r67c/r69 for 3<=D<=n/(10k); r29's missing L1' no longer needed there.
- **Gap 2 referee**: r63 constants (125, 50, 4205) hand-computed, quote Penrose/Mayer; r57 constants checked numerically; none externally refereed.

## 10. Suggested order

1. Machine-check section 4 constants of thm:kcycle-r68 (finishes a theorem; independent).
2. Try (B*) for k=4 via r67c-style edge-marginal product (attacks R2*, section 3; avoids (M)).
3. Extend r67b to low-degree vertices (finishes L1' for arbitrary bases, unlocks Stein/Janson route).
4. Use cycle-count theorem for config-split TV (section 7).
5. Residual: Laplace at K~nm^2/(2 delta) with McKay weight; do not retry second moment on G(n,p) hosts.

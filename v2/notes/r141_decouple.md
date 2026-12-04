Outcome: PARTIAL (no proof, no clean refutation of the route). Script `v2/scripts/r141_decouple.py` (`python -I`, ~1 min, asserts pass).

Goal: write omega(S)^2 in g_Psi as a mixture over one variable so the Gamma-gas decouples (as r92c 6.4 did for L=1), then conclude (G_Psi).

## Exact test (n,L) = (6,2),(8,2),(6,3)
Candidate decoupling with the edge count k=|S| as the mixture index: omega(S) = H(k) prod_C w(C). Then for vertex-disjoint S = S1+S2 the ratio R = omega(S)/(omega(S1)omega(S2)) depends only on (|S1|,|S2|).
- (6,2): R is constant per (k1,k2) class, but n=6 has too few vertices to separate shapes (degenerate).
- (8,2): spread max/min within a (k1,k2) class up to 1.29 (e.g. (2,4): 1.256..1.615; (2,3): 1.13..1.31).
- (6,3): spread 1.20 at (1,3).
So H(k)*prod w(C) is false exactly. The shape dependence is not noise: the simplicity factor of the remaining configuration is about exp(-a(S)/(N-2k)) with a(S) a sum over vertices of S of local terms, so the right form is omega(S) ~ H(k) prod_C w_{k}(C), where the local weights themselves depend on k through 1/(N-2k). Decoupling only holds conditionally on k, with k-dependent activities (consistent with the spread, not verified in closed form).

## Why this does not close (G_Psi)
1. Mixture variable is k, not a continuous theta. g_Psi = sum_k lambda^k H(k)^2 Z_k[w_k^2], a canonical-ensemble coefficient of a gas whose activities change with k. Zero-freeness of a Hadamard-weighted sum is exactly what GWS handles only when the other factor is a fixed polynomial with a known disc; here Z_k[w_k^2] is not the k-th coefficient of one gas.
2. A continuous mixture exp(-a/N) = E exp(i theta sqrt(2a/N)) (Gaussian) gives unimodular but complex activities. KP survives complex activities, but a mixture of zero-free functions is not zero-free: log Z_theta ~ N*lambda*L^3 has argument spread >> pi on the target disc, so the mixture can vanish. r92c's L=1 mixture is positive and coefficientwise (moments), a different mechanism, and L=1 has omega = 1 so it was not needed for the interaction.
3. omega on connected S is not near 1 (r134: [1.13, 10.6] at (6,3)), so even conditionally KP needs the cycle-rank decay that r134 found unsupported at small n.

## What is missing, exactly
A positive, coefficientwise representation g_Psi(lambda) = E_theta[ Hadamard-type composition with a fixed polynomial of known zero-free disc ] where the integrand is the Gamma-gas with k-independent local weights, i.e. a factorisation omega(S)^2 = A(k) * prod_C w(C) with A(k) a moment sequence and w(C) = 1 + O(KP-summable) uniformly. The exact data show the remainder is k-dependent at relative size 1.2-1.3 for n=8, so this must be shown to vanish as n grows (not testable at n<=8; n=10 needs ~10^5 graphs for L=2, feasible but not run). Not proved, not refuted for large n. (Z_R) and gap 4 stay open. Retired routes not used.

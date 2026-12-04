# r122: (Z2) by small-subgraph conditioning. Outcome: PARTIAL (limit computed exactly, flatness not refuted; D->inf proof missing)

Script `scripts/r122_z2_ssc.py` (`python -I`, asserts, PASS, ~4 s). Setting: F uniform D-regular, Z_d(F) = #d-factors, m = D-d.

## Result
Edge states of a d-factor around a k-cycle of F: vertex joint law q(a,b)=C(D-2,d-a-b)/C(D,d), edge marginal p=d/D.
Transfer matrix Q Pi^-1 has eigenvalues 1 and mu = -1/(D-1) (asserted exactly, Fractions, all d<D<=8; it is the covariance of two
indicators of a uniform d-subset). So delta_k = E[Z|k-cycle]/EZ - 1 = (-1/(D-1))^k, and with lambda_k=(D-1)^k/(2k):
  lambda_k delta_k^2 = x^k/(2k), x = 1/(D-1).
- Configuration model (k>=1): limit (1-x)^(-1/2). VERIFIED against the exact config-model second moment (overlap types 11/10/01/00,
  n=50,100,200): D=3,d=1: 1.4441,1.4273,1.4205 -> 1.4142; D=4,d=2: 1.2267 -> 1.2247; D=5,6 agree to 4 digits.
- Simple graphs (k>=3): E Z^2/(E Z)^2 -> exp(S(D)), S = -1/2 ln(1-x) - x/2 - x^2/4 = x^3/6 + x^4/8 + ...
  D=3: 1.0347, D=4: 1.0083, D=5: 1.0032, D=10: 1.00025; S*D^3 -> 1/6.
- Small n sanity (D=3,d=1, not asymptotic): mu_3 exact n=6: 1.0267, n=8: 1.0330; nu_3 (exact n=6, p=1/2,2/3: 1.0260/1.0261; MC n=8, 400 hosts: 1.035)
  are within noise of exp(S(3))=1.0347 and of mu.

## Verdict
The sum is NONZERO at every fixed D, so at fixed D the ratio does not tend to 1 (consistent with r117: Z_d is not concentrated at fixed D).
But it is O(D^-3) -> 0 as d -> inf. So the cycle mechanism does NOT refute (Z2) in the regime d -> inf: the short-cycle contribution to relvar(Z_d) is 1/(6 D^3).
"Refuted as stated" would only apply to a fixed-D reading.
NOT proved: (1) SSC (Janson) needs fixed D; for D -> inf (even dense D~pn) one needs the second moment of Z_d over ALL overlaps, i.e. that
cycles of every length plus other subgraphs (K_4 etc.) add nothing beyond S(D)+o(1); thm:factor-moment gives relvar -> 0 under mu_D but with no cycle-sharp rate here.
(2) Transfer to nu_D: nu_D(F) ∝ E[1/N_D(X) | F ⊂ X] reweights by a function of F's cycle structure (the cycle effect on E_F' p^{-|F∩F'|} is again a
transfer matrix with |mu'| = O(1/D)); this would change delta_k only by O(D^-k) factors, so cycle part stays O(D^-3), but a TV-to-L^2 upgrade
is exactly (iii'_D) and is open. Numbers at n<=8 cannot see nu_D vs mu_D.

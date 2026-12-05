# r199: independent check of r195/r198 (second difference, weight -1/-2)

**Verdict: CONFIRMED.** No change to main.tex.

Script: `v2/scripts/r199_independent.py` (`python -I`, written from main.tex definitions only, before reading r195/r198 scripts).
Method: Phi_l = sum_P (i^l/l!) kappa^(l)(u_P), Gaussian Theta with cov Sigma_m^{-1} (x) Q_n^{-1}. Joint cumulants of the
edge sums = sum over edge tuples x connected Wick pairings. Positions: exact set-partition enumeration of vertex slots giving
falling factorials in n times gamma_eq/share/dis, exact in n (sympy). Colour part: full einsum of kappa tensors
(computed from moments by the set-partition formula, Fractions) against full Sigma_m^{-1}.

Checks (all asserted, exact rational arithmetic, 4 rational points (a,lambda), m=1,2,3):
- weight -1 ({4},{3,3}): n->oo limit equals K4/4 - T3/12 - T1/4 = c_m exactly; c_3+c_1-2c_2 = 0.
- weight -2 ({6},{4,4},{3,5},{3,3,4},{3,3,3,3}): no n^0 part, n^-1 coefficient = -1/4, -1/2, -3/4 for m=1,2,3. Delta_2 = 0.
- Pattern counting vs explicit enumeration of all edge tuples with gamma read from the explicit Q_n^{-1}: n=4 (m=2) packages
  {4},{3,3},{4,4},{3,5},{3,3,4}; n=5 (m=3) {4},{3,3},{4,4},{3,5}. Equal as rationals.
Limits: the identity in Q(a,lambda) is checked at points (4 random rationals), not symbolically; the {3,3,3,3} and {6} packages
are not brute-forced at small n (only through the shared pattern code). The mapping h_m -> these packages (weights, odd-l
imaginary) is taken from main.tex, not re-derived beyond the weight count w=r-sum(l)/2.

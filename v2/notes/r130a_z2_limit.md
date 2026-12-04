# r130a: D -> infinity limit of the short-cycle ratio. Outcome: PARTIAL (cycle part proved with rate; SSC at growing D not proved)

Script `scripts/r130a_z2_limit.py` (`python -I`, asserts, PASS, ~4 s). Builds on r122 (delta_k = (-1/(D-1))^k, lambda_k = (D-1)^k/(2k)).

## What is proved (exact, Fractions)
- delta_k = mu^k with mu = -1/(D-1) for every d<D<=40 (asserted).
- Cycle sum S(D) = sum_{k>=3} lambda_k delta_k^2 = sum_{k>=3} x^k/(2k), x=1/(D-1). Rigorous, uniform in D>=3:
  x^3/6 <= S(D) <= x^3/(6(1-x)) = 1/(6(D-1)^2(D-2)) (checked D<3..400 with explicit tail bound; D^3 S <= (1+7/D)/6 for D>=10).
  So exp(S(D)) = 1 + 1/(6D^3) + O(D^-4), uniformly in d. Every k-term is x^k/(2k), so no single cycle length dominates once D is large;
  k=3 gives all but a factor (1+O(1/D)).
- Exact config-model ratio (all overlaps, lambda_1, lambda_2 included) equals (1-x)^(-1/2) + c(D)/n: at D=4,8,12 (d=D/2), n=40,80,160 the
  relative error is exactly ~ c(D)/n (err*n = +0.34, -0.027, -0.029 at D=4,8,12; halves as n doubles). So for the config model, the cycle
  prediction is exact in the limit with O(1/n) error for these D; no extra non-cycle contribution is visible there.

## What is NOT proved
Simple graphs with D = D(n) -> infinity: the statement E Z^2/(E Z)^2 = exp(S(D)) + o(D^-3) (or even = 1+o(1)) needs small-subgraph conditioning
with growing D. Janson's theorem (1995) and Robinson-Wormald are fixed-D. I could not verify from memory which published growing-degree version
(Kim-Sudakov-Vu 2007 for subgraph counts; Gao 2020 Thm 6 for subgraph probabilities) gives the conditional second moment of Z_d, and I did not
look them up; do NOT cite them as covering this until checked. Known obstructions/scale (heuristic):
1. Cycle counts stay approximately independent Poisson only while the k-cycle mean (D-1)^k/(2k) is small vs the switching error; for
   k with (D-1)^k >~ n the Poisson picture is gone, but those terms carry x^k/(2k) <= D^-k, negligible for k >= 4 once D^4 >~ n... the
   sum is controlled by x^k alone, so the tail is harmless in the *value* of S, but the *validity* of SSC for them is open.
2. Non-cycle subgraphs H (v vertices, e edges, e>=v): lambda_H ~ D^e n^(v-e), delta_H ~ D^-e (same transfer-matrix scaling), so
   lambda_H delta_H^2 ~ n^(v-e) D^-e <= D^-e. For K_4 (e=6) this is D^-6, far below D^-3. Heuristic only; delta_H not computed for K_4.
3. The subgraph-probability error of Gao20 Thm 6 is ~ m delta^2/n (cf. r114); it adds to relvar at order D^2/n-type terms, so the
   cycle prediction is the leading term only for D^2 = o(n) at best.
Under mu_D, relvar(Z_d)->0 already follows from thm:factor-moment; r130a adds the sharp rate: the cycle (configuration-structure) part of
relvar is 1/(6D^3)(1+O(1/D)), i.e. (Z2) is not threatened by cycles in any range D->inf, and uniformly sum lambda_k delta_k^2 -> 0.

## Verdict
PARTIAL. Proved: uniform bound sum_k lambda_k delta_k^2 <= 1/(6(D-1)^2(D-2)) -> 0 (rate D^-3, exact tail control). Missing: a growing-D
small-subgraph-conditioning theorem (identification of the full second moment with exp(S)); r130b (transfer to nu_D) not touched.

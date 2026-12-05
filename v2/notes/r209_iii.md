# r209: (iii'_D) dTV(nu_D, mu_D) -> 0

Outcome: PARTIAL (reduction proved; the two remaining inputs are not proved and no new estimate was computed).
No script was run for this round, so nothing here rests on numerics. The data in r131 and r137 are cited only as context.

## What is proved (from r140 sec 2, rechecked on paper)
Condition the paper's host G(n,p) on its degree sequence s. Then nu_D = sum_s w_s nu_s, with Q_s the uniform host of degree s, and
  dTV(nu_D, mu_D) <= sum_s w_s [ (1/2)(rv_s + sqrt rv_s) + (1/2) E_{mu_D} | Y_g(F) - 1 | ],
where rv_s = Var_{Q_s} N_D / (E_{Q_s} N_D)^2 and Y_g(F) = N_g(K_n \ F) / E_mu N_g(K_n \ F), g = s - D.
The proof is Lemma S(c) (size-bias TV bound) applied per s, plus the triangle inequality through mu_D. No inverse moment appears.

## What is missing (exactly)
(H1) rv_s -> 0 on a set of s of w-mass -> 1. This is a second-moment bound on D-factor counts of a uniform host with a prescribed,
non-regular degree sequence. No lemma in v2/notes covers non-regular s. The regular-host results (thm:growing-degree-factor, thm:growing-degree-gao,
thm:factor-moment) do not apply, since the Q_s host is not mu_D-like.
(H2) E_{mu_D} |Y_g - 1| -> 0: concentration of g-factor counts of the complement K_n \ F for a uniform D-regular F, with g = s - D non-regular.
This is the same kind of statement as the weak-host input of r154 (L_d, U_k). It is not proved here.

Also missing: the r137 chi^2 route is not a substitute. It gives only a bound on TV through chi^2 with a rate, and chi^2 at n <= 8 is tiny
but the data do not reach the regime of the theorem (r137 sec A/B).

## Ruled out in this round
- No new route: the splitting by degree sequence is the one already in r140 sec 2, so it is not repeated as new work.
- Replacing the degree split by the M-only split (conditioning on e(X) alone): the r140 table shows rv_M is exponentially large at
  p = (1+eps) D/n, so it fails.

## Next worker
Prove (H1) for s in a typical set (degree sequences with max deviation O(sqrt(log n)) from D+ (np-type) ) or state the exact range.
Prove (H2) via the Gao/McKay factor-count route for non-regular complements; otherwise state the range d = o(n^{2/5}) as in r154.

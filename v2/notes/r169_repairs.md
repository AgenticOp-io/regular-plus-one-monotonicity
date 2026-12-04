# r169: repairs of four r165 defects (2026-12-04)

main.tex rebuilt with pdflatex: 0 errors, 121 pages.

## Fixed (proved)
1. **prop:aligned-peel-square.** Claimed eps_L <= C L^2/n^2, false for C>1. Correct: s_j = sqrt(eps_j) satisfies s_{j+1} <= s_j + C/n, s_1 <= sqrt(C)/n, so eps_L <= max(C,C^2) L^2/n^2. Statement and proof replaced; still tends to 0 for L=o(n).
2. **lem:avoid-overlap, two-sided display.**
   - The exact count m_k(U_2) = l^k prod((n-2i)/2)/k! is true only for l=1 (n=4, l=2, k=2: true 2, formula 4).
   - Replaced by a greedy count: N^k/k! * prod(1-4i/n) <= m_k <= N^k/k!, k<=n/8, N=ln/2. Checked by exhaustive enumeration (`v2/scripts/check_mk_count.py`, 8 graphs, n<=20, 0 violations; worst -log(m/up)*n/k^2 = 1.76 < 4).
   - Combined with P(S in M)=(n-1)^-k e^{phi_k}, the k-th term is exactly mu^k/k! * e^{O(k^2/n)}, mu=(x-1)|U_2|/(n-1); Poisson average gives error O(mu^2/n) = O(L^2/n) (upper bound directly, lower by Jensen).
   - **New finding:** the two-sided claim is FALSE without U_2 disjoint from U_1 (take U_2=U_1: no x-gain). Hypothesis "U_2 edge-disjoint from U_1" added.
3. **min(D,n-D-1) >= n/(15 log n) at l.2104.** Hypothesis of eq:mckay-hit at a=1/5 is n/(3a log n)=5n/(3 log n). Now: min(D,n-D-1) >= cn-1 >= 5n/(3 log n) for large n (true for linear degrees).
4. **prop:peel-budget.** Recurrence hypothesis range now {d<=D<=d+L} union {n-1-d}, which the conclusion needs; filler sentence about "(L/m)(m^2/n)" removed; closing remark no longer says single-matching variance implies the increment bound.

## Consequences of (2), also edited
- lem:decomp-overlap second claim is now an UPPER bound only. Its proof used the two-sided case with U_2=F_1, which meets U_1 in a random set, so the lower bound is not proved. (Jensen with E|F1 cap F2| = L^2 n/(2(n-1)) exactly gives exponent log x instead of x-1; weaker by O(L^2).)
- thm:peel-second-moment, thm:peel-second-moment-third: only the upper bound is used; the lower bound in the third is the trivial E[P^2] >= (E P)^2. Statements unchanged and still true.
- prop:peel-cubic-gap: "two-sided sandwich" -> upper bound; the "exactly when" converse is no longer claimed.

## Still open
- Two-sided decomp-overlap (needs control of |U_1 cap F_1| inside the conditional exposure).
- prop:peel-budget recurrence itself (unproved, as before); base case still the unchecked companion.
- All other r165 issues (rate 1/3 vs 1/9 residue, prop:host-switches, prop:iii-as-tail, etc.) untouched.
- Not independently reviewed by a second reader; Poisson/Jensen step in (2) is written tersely.

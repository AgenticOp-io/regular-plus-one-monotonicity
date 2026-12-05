Outcome: PARTIAL (no new math). The window n^{2/5}(log n)^{-1/5} <~ d = o(n) for (Z2) stays open. Nothing in r208 is proved beyond r142.

# r208: (Z2) window

Read: PLAN r208, STATUS, r136, r123, r142 (full). r122/r130/r135/r178 and main.tex thm:growing-degree-factor / thm:growing-degree-gao were NOT re-read this round; their content is taken from r136/r142 as quoted. No published paper (Isaev-McKay, Liebenau-Wormald, Gao20) was opened at source this round, so nothing here cites them beyond what r123/r136 recorded.

## State, unchanged from r142
- Proved: d^3=o(n); d=o(n^{2/5}(log n)^{-1/5}) via Hyp gao6; linear d.
- Reachable range by route (all conditional, none proved):
  - (M) alone (second-order Gao switching, exp form, kappa=0 exactly): n^{1/2}/log n. Binding: B-step L^2 D/n and class sums L^4/n.
  - (M)+(T) (large-overlap truncation, max_v a_v <= q + O(log n) up to o(e^{Phi_0}) weight): n^{4/7}(log n)^{-1/7}.
  - + smooth D^3/n^3 part: n^{2/3-o(1)}. Wall n^{2/3} for the four-pairing/McKay method.
  - n^{2/3} <~ d = o(n): needs a sparse MLLT (a new theorem of the length of thm:mllt-sparse).
- Routes retired: Liebenau-Wormald (K_n only, no forbidden edges, error n^{-c}, degree-only formula misses structural terms: C6 vs 2K3), Isaev-McKay (no forbidden-edge statement known), interpolation from linear hosts (no mechanism in lambda).

## Why nothing moved
(M) is a new switching estimate with second-order terms in the form e^{-A-B}(1+O((1+Delta^2)/n^2 + D^3/n^3)). The only evidence is r142's exact 2-edge table (D-free through n^-3). A proof needs redoing Gao Thm 6 with the next term; (T) needs a local Lipschitz bound |Phi(a)-Phi(a')| <= C sum|a_v-a'_v| L/D. Neither was attempted in a way that would produce a checkable proof, and I will not claim either.

## Exact missing estimates (to brief a future round)
1. (M): uniformly in H1 with max degree <= 2m, |H1| <= mn: P(uv in G | H1 in G) = (dt_u dt_v/Mt) exp(-A-B)(1+eta'), |eta'| <= C((1+Delta^2)/n^2 + D^3/n^3).
2. (T): configurations with max_v a_v >> q + log n carry o(e^{Phi_0}) weight (needs the local bound above).
3. Routine, safe to do: replace crude Var f(a) <= L^4 by O(q^3) in the class-sum step (needs L^6 = o(D^3 n)).

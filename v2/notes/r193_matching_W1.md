# r193: matching relvar at linear degree (W1)

Outcome: **partial.**

- **Proved, new:** relvar = O(1/n) (`thm:matching-rate-one-over-n`), assuming IM25 Thm 1.2/1.3.
- **Proved:** an exact reduction of the conjecture, and of o(1/n), to one estimate on explicit Gaussian
  cumulants (`hyp:matching-cumulant`, `cor:matching-rate-reduction`).
- **Not proved:** O(1/n²) itself, and o(1/n). So the window L ≍ √n stays open.

## Literature (read at source)

Isaev–McKay, arXiv:2508.18731 v1 (HTML), "Asymptotic enumeration of graph factors by cumulant expansion":

- Thm 1.2 gives N(G,d) for dense hosts with relative error O(n^{-p}) for every fixed p, using cumulants of
  R_{ℓ0}(Y). The constants depend only on (p,B,C,σ,τ_Q,ε), so they are uniform over hosts.
- Thm 1.3 gives an explicit β with bounds on δ.

Both are quoted in main.tex §"The matching variance from the cumulant expansion". Neither the read part of the
paper nor its summary contains a corollary on perfect matchings or on regular graphs containing a subgraph.
The IM25 preprint is not refereed here; everything below assumes Thms 1.2 and 1.3.

## The argument

1. relvar + 1 = E exp(Δ² log N). Here N(X) = #D-regular graphs ⊇ X = N(K_n − X, D − x), and Δ² runs over
   the four hosts ∅, F1, F2, U = F1 ∪ F2. Notation: T = |F1 ∩ F2|, λ0 = D/(n−1), z = 1/λ0, q = z − 1.
2. `lem:r193-hosts`: Assumptions 1.1 hold uniformly with σ = 1.
   - ∅, F1, F2, and U when T = 0, are regular hosts: β is constant, δ = 0, and η = 0.
   - For U with T ≥ 1: |η| = O(1/n) on the 2T shared vertices and O(T/n²) elsewhere.
   - Σ g_j η_j = 0 exactly, because Q1 = 2g.
3. `prop:r193-explicit` (rigorous): Δ²[log M − ½ log|W|] = T log z − q/2 − q/(2n) + O((1+T)²/n²).
   - Pieces: f(m) = (N0−m)H(λ(m)), with f' = log λ exactly. log|Q(K_n − X)| is expanded in
     tr(K0 S_X)^k, where S_X is the signless Laplacian of X. Then n log Λ_X, and the local correction
     −qT/n in log M_U.
   - The T-terms at order 1/n cancel exactly. The constant −q/2 cancels against the overlap law,
     E z^T = e^{q/2}(1 + q/(2n)) + O(n^{-2}) (`lem:r193-overlap`).
4. `lem:r193-cov`: Σ_X = Σ_∅ + O(n^{-2}) in operator norm, which gives entry bounds. With these, each O(1)
   cumulant term (κ1 quartic, κ2 cubic) satisfies K(X) = K(∅) + O(1/n). So Δ²K_1 = O(1/n), and with p = 1
   that gives relvar = O(1/n).
5. With p = 2: relvar = e^{−q/2} E[z^T e^{−q/(2n)} e^{Δ²K + O((1+T)²/n²)}] − 1.
   - If Δ²K = O((1+T)^k/n²), then relvar = O(1/n²).
   - If Δ²K = o(1/n)·(1+T)^k, then relvar = o(1/n).

## What is missing

Hypothesis (K): Δ²K = O((1+T)^k/n²) for the full IM25 cumulant term with p = 2, which is κ1..κ4 of R_6.

- The crude covariance bound fails. For disjoint edge pairs, an O(n^{-2}) error in Σ_ef is the same size as
  Σ_ef itself.
- What is needed is the structured Neumann expansion Σ_X = a I + b J + S_X/(Λ(n−2)²) + O(n^{-3}), carried
  diagram by diagram. Global dependence is smooth in m/N0, which gives Δ² = O(n^{-2}). Local dependence is
  linear in S_X, which gives Δ² ∝ S_shared = O(T/n²).
- This is a finite, explicit computation and the next step. It is purely about Gaussian moments; no counting
  is left.

## Checks (illustration only)

`v2/scripts/r193_explore.py`, run as `python -I`; it needs `OPENBLAS_NUM_THREADS=1`, because numpy.linalg
crashes on this ARM64 box, so the script uses its own Gauss–Jordan. Grid: n ≤ 60, D/n ∈ {0.3, 0.5},
T ∈ {0, 2, 5}.

- n(Δ²Ψ0 − A0) → −q/2 at rate O(1/n), independent of T. There is an assert on this.
- n²Δ² of the O(1) cumulant parts lies in [−12, 9], roughly linear in T.
- n²Δ² of the δ-terms lies in [−15, 0].

This is consistent with (K), but it does not prove it.

## main.tex changes

- New subsection `sec:matching-rate-r193` after `rem:matching-linear-rate-heuristic`. It contains:
  - the quoted IM25 input;
  - `lem:r193-hosts`, `lem:r193-overlap`, `prop:r193-explicit`, `lem:r193-cov`;
  - `thm:matching-rate-one-over-n`;
  - `hyp:matching-cumulant`, `cor:matching-rate-reduction`, `rem:r193-status`.
- `rem:long-step-window` now points to these.
- Repaired a broken `\ref` (stray CR) and two `\texttt` (stray tab) in the r181 heuristic remark.
- The conjecture stays a conjecture.
- Build: 128 pages, 0 errors, 0 undefined references.

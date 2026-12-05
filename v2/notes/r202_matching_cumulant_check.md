# r202: referee of r200 (lem:matching-cumulant, cor:long-step-all-L)

Verdict: **SOUND**, conditional on IM25 Thm 1.2 (p=2, sigma=1) and Thm 1.3. No change to main.tex needed.
Re-derived from main.tex without using r200's script.

## (1)-(2) lem:matching-cumulant and the counting lemma
- Step 0: K(X) = Wick functional at (a^X, lambda^X, delta^X). Leonov-Shiryaev for a Gaussian = connected pairings
  incl. self-pairings. chi = r - L <= -1 for s=0 (r=1 needs l>=4; r>=2 gives L>=3r/2). Checked.
- Claim A (entries): only the infinity-norm Neumann series is used, ||E||_inf <= 2C1, no positivity. Entries of
  Sigma: O(1/n) diagonal, O(n^-2) off-diagonal, via Sigma - (L0 Q_n)^-1 = -(L0 Q_n)^-1 E Sigma. Checked. It holds
  along the whole interpolation path a(s,t) (|a_e| <= 1, at most two modified edges per vertex).
- Claim B: re-derived the path induction A_i(q) <= C^i n^{-1-[e∩q=∅]}. All four cases (p meets e / q / both /
  neither), for both e∩q=∅ and e∩q≠∅, give the stated powers. Non-tree links: 1-chi' of them, each C/n; leaf cost
  sup_g sum_h |Sigma_gh| <= 3C2; root n^2 (M=∅). Gives n^{chi'+1}, n^{chi'-1}, n^{chi'-2-[disjoint]}. Checked.
  Vertex-disjoint pairs are the delicate case: the extra n^-1 comes only from the one path link between the two
  marked nodes, and the crude bound is enough because no host comparison is made.
- Claim C: d/da_e and d/dlambda_e either fix a factor or insert a node into one link, so chi' is unchanged; marks
  add the Claim B savings. e=f: one marked node, bound n^{chi-1} <= n^-2. Second a-derivative of a factor is 0.
  Mixed derivatives of Sigma (chains, same link or different) are covered. Checked.
- Step 1: delta types need 2L >= 3(r-s)+s, giving L >= r-s+1 in every case (r<=4), so <= C T n^-2. Lambda-path
  error = n^-2 sum|eta_j+eta_k| <= ||eta||_1/n <= CT/n^2 using lem:r193-hosts(ii). Checked.
- Step 2: the Taylor bookkeeping psi_U'(lam_U - lam_F1 - lam_F2 + lam_0) + sum (psi_U' - psi_Fi')(lam_Fi - lam_0)
  is algebraically exact. lam_U - 2lam_F + lam_0 = O((1+T)/n^2) (g(m)=m/(N0-m), checked). psi_U' - psi_F' =
  (n/2) * O(n^-2) = O(1/n). Checked.
- Step 3: the box integral and the pair count (T, <= n, <= n^2/4) give (1+T)/n^2. Checked.

## (3) thm:matching-linear-rate
Cor (i) algebra rechecked: E z^T = e^{q/2}(1 + q/(2n) + O(n^-2)) from factorial moments of T
(E(T)_k = 2^-k prod (1 + 1/(n-1-2i))), so (1-q/2n)(1+q/2n) = 1 + O(n^-2). Needs the T/n coefficient to
cancel (2qT - qT - qT = 0 in prop:r193-explicit) - consistent. Not re-derived here: prop:r193-explicit itself
(Delta^2 Psi_0 to O((1+T)^2/n^2)); it was not in scope.

## (4) window closure
cor:long-step-all-L = prop:chain-budget with k=L steps of length 1. Parities fine (n even), degrees D' satisfy
min(D', n-D') >= cn/2, E Z > 0 by 1-factorization, budget <= L sqrt(C)/n. Sound.

## Numerical sanity (independent script, v2/scripts/r202_referee_check.py, python -I, own Gauss-Jordan)
n^2 |Delta^2| for six diagram classes (r=1 l=4,6; c3c3 types; c4c4 types) at T=0, lambda=0.4, n=16..40:
no class grows (largest, the 9 s s Sigma type: 434 -> 338; it decreases). Asserts pass. Not a proof.

## What is NOT proved / caveats
- Everything rests on IM25 Thm 1.2 and 1.3, an unrefereed preprint; the O(n^-p) error is taken uniform over
  the four hosts as quoted.
- prop:r193-explicit not re-derived; only the coefficient consistency was checked.
- Constants non-explicit (n0(c) from Claim A). Numerics only T=0 and only some diagram classes (no r=3,4).
- numpy's np.linalg.inv segfaults on this ARM64 build: use own solver.

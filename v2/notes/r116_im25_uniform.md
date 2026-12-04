# r116: is the IM25 Thm 2.5 cumulant comparison uniform over (F1,F2)?
Script: `v2/scripts/r116_im25_uniform.py` (python -I, exact Fractions; passes). Paper: arXiv:2508.18731v1 (Isaev-McKay), read Thm 2.4, 2.5 and proof.

## Verdict: (a) YES, already pointwise. Status: PROVED (reading), no new theorem needed.
- In Thm 2.5 the hypothesis is (1/n!) sum_{g in S_n} |Sigma_{g(j1)g(k1),g(j2)g(k2)} - Sigma~_{...}| <= mu (mu/n for disjoint pairs): the average is over RELABELLINGS g of the indices of one fixed pair of covariance arrays, not over a random host. Likewise the coefficient hypotheses are sup / l1 sums. The proof telescopes (2.5), notes that permuting all indices maps each term to a term with the same permutation-invariant sup bound on the other factors, so the average of the one differing factor is <= mu times its bound.
- So for a FIXED host X (any L-regular F, or U=F1 u F2) the hypothesis needs only: mean over (j,k) of |Delta_X(j,k)| <= (1/n^2) sum |Delta_X| <= r/n when every row of Delta_X has l1-norm <= r. lem:containment-ratio already proves row sums O(L) for every X with max degree <=2L (weights change O(L/n), |gamma|<=O(L/n)). That is exactly the "density O(L/n)" step, which holds for every X, not on average over X. No host averaging occurs. Hence eq:peel-upper's use over every pair (F1,F2) is legitimate.
- Wording fixed in main.tex: the lemma sentence "Averaged over S_n ... since X has density" -> averaged over index relabellings for fixed X, via row sums; the r112 remark now records uniformity as resolved.
- Scale check: Y_jk covariances are O(1) (shared vertex) / O(1/n) (disjoint); Delta contributions are n*a^2*Delta ~ Delta/n, so mu = O(L/n) pointwise suffices; the lemma's mu=O(L^2/n) is conservative.

## Numerics (n=8, D=4, all 19355 labelled 4-regular graphs)
P(F in G) identical for all 105 perfect matchings (symmetry). R=P(F1uF2)/(P(F1)P(F2)) depends only on the cycle type of F1uF2: (2^4) 7.309, (2,2,4) 1.844, (2,6) 1.088, (4,4) 0.6901, (8) 0.6846. T=0 types (4,4),(8) differ by 0.8%, a finite-n O(L^3/n)-size effect, not a T-only law; consistent with (b) being stated up to C(L^3+1)/n. Illustration only: n=8 cannot test asymptotics.

## Not done
- n_IM(c) explicit: IM25 gives only O(.) constants in Thm 1.2/1.3/2.4/2.5; extracting them means redoing their Fourier-inversion proof. Not feasible here; still not explicit.
- Remaining external inputs: [IM25] Thm 1.2 (log N), Thm A.1(a); the proof of Thm 2.5 is a short averaging argument, read and accepted, not independently refereed.

# r113: Conjecture config-split — outcome: PARTIAL (no proof, no refutation)

## What is established
1. **The conjecture is coupling-dependent.** L_{d,m} is the law of G∪H where
   (G, X=G*_0) comes from the sandwich coupling (G ~ mu_d, X ~ G(n,p), G ⊂ X) and
   H is uniform in Omega_m(X\G). The sandwich coupling is a black box (BIM25), so
   the law of G | X is not specified. TV(L, mu_D) is therefore only determined
   once G | X is fixed; the paper's reductions (thm:selection-reduces iii/iv)
   implicitly take G | X uniform on D-factors of X, i.e. the nu_D side.
2. **Canonical model is not the sandwich model.** Take G uniform in Omega_d(X)
   (X ~ G(n,p)), H uniform in Omega_m(X\G). Exact K_6 computation
   (`scripts/r113_config_split.py`, Fractions, PASS) gives the marginal of G
   at TV 0.040 (p=1/2), 0.025 (p=2/3) from mu_d for d=2, and 0.143 for d=3
   (exactly 1/7). So this model does not satisfy G ~ mu_d; flatness of
   1/N_d(X) is itself the item-(iii) problem. Any proof for it cannot reuse
   G ~ mu_d.
3. **Exact small-n values of TV(L, mu_D)** in the canonical model, K_6:
   (d,m)=(1,1): 0.14286 (=1/7, both p); (1,2): 0.0302 / 0.0343; (2,1): 0.0546 /
   0.0496 (p=1/2, 2/3). D=4 gives exactly 0 (single S_6 orbit; L is
   S_n-invariant), consistent with cor:iii-one-orbit, and is not informative.
   Only D in {2,3} (two orbits) test anything; the values are nonzero and
   decrease with m, but n=6 says nothing about the n->infinity limit.

## What is NOT done (honest)
- No proof of TV -> 0 on any range, and no counterexample. n=6 is the only size
  where exact enumeration of all hosts (2^15) is cheap; n=8 needs 2^28 hosts.
- Blocked routes (PROGRAM.md) were not retried: inverse-count flatness
  (item iii), contain-first, switches, Bernoulli residual, sprinkle.
- The d=o(n^{1/7}) range from the archive chat (G(n,d+m) ~ G(n,d) ⊕ G(n,m)) was
  not re-derived; main.tex does not record it as a theorem, so it is unchecked here.

## What a proof still needs
(a) a specified coupling for G | X (or a statement for the canonical one);
(b) dTV(nu_D, mu_D) -> 0 (item iii, lower tail of N);
(c) dTV(L, nu_D) -> 0, i.e. asymptotic flatness of Z_d on D-factors of X
    (prop:zd-not-flat shows literal flatness fails; the c6/2C3 split is
    re-asserted in the script).
main.tex unchanged.

# r115: Conjecture residual-moment-bim

**Verdict: REFUTED for the Bernoulli-residual reading (rigorous, exact); NOT DECIDED for the true peel law (statement not well-posed as written).** Nothing edited in main.tex.

## 1. Exact obstruction (any host, any m)
Let C be a host with N edges, R a Bernoulli(p) subgraph of C, Z the number of m-factors of R, F(C) the number of m-factors of C, j=nm/2, k=|E(R)|.
Given k, R is uniform among k-subsets, so each m-factor of C survives with probability (k)_j/(N)_j:
  E[Z | G, k] = F(C) (k)_j/(N)_j   (exact; enumerated in the script).
Law of total variance: Var(Z|G) >= Var(E[Z|G,k]), hence with k~Bin(N,p) and (k)_a(k)_b = sum_r C(a,r)C(b,r) r! (k)_{a+b-r}:
  Var(Z|G)/(E[Z|G])^2 >= sum_r C(j,r)^2 r! (N)_{2j-r} p^{-r}/((N)_j)^2 - 1  =: LB,
  log(1+LB) ~ j^2(1-p)/(Np) = Theta(n m^2/delta) (Np = n delta/2).
In the BIM range m=Theta(sqrt(d log n)), delta=Theta(d^{2/3}(log n)^{1/3}): n m^2/delta = Theta(n d^{1/3}(log n)^{2/3}) -> infinity.
So relvar(Z | G) -> infinity; the conjecture fails when R|G is Bernoulli(p) on C. Mechanism: E[Z|k] ~ k^{nm/2}, and sd(k)/k ~ 1/sqrt(n delta) makes log E[Z|k] fluctuate by m sqrt(n/delta)/... >> 1.
Same for m=1: Thm residual-moment needs exact g (k pinned) and says so ("conditioning only on the window diverges"); this identifies the divergence mechanism cleanly (edge count of R, not the n log(n/delta) prefactor of residual-bim-host-obstruction.md, which compares different constant degree sequences).
Needed for any true statement: sd(k | G) = o(delta/m) (m sd(k)/delta -> 0), i.e. the edge count of R essentially pinned.
Script check: exact enumeration n=6, C=K6 minus perfect matching, p=1/3: m=1 relvar 4.00 >= LB 2.08; m=2 relvar 71.68 >= LB 42.98; E[Z|k] identity holds for every k as exact Fractions; LB formula = brute-force binomial sum; large-parameter log(1+LB) tracks n m^2/(2 delta) (ratio ~0.7 at n<=2000, finite-size).

## 2. Well-posedness
In the paper's setting G*_0 ~ G(n,p), G a uniform D-factor of G*_0 (nu_D), so P(G=F, R) ∝ Bern_p(R)/N(F ∪ R). Law of R given G is the 1/N(F∪R)-tilt of Bernoulli, NOT Bernoulli (the "Bernoulli residual" of Thm residual-moment is the null model; Thm selection-reduces only shows the *normaliser* is flat if (iii) holds). Whether the tilt pins k to within o(delta/m) is open; heuristic: log N(F∪R) has k-slope ~ d/(d+delta) ~ 1 and curvature ~ 1/(nd) << 1/Var(k) = 2/(n delta), so the tilt shifts the mean of k but does not narrow it, i.e. sd(k|G) stays ~ sqrt(n delta) >> delta/m. This is a heuristic, not a proof; I would expect the conjecture also fails for nu_D.
If instead G*_0 has fixed edge count (G(n,M)), k is pinned and the obstruction is the degree-sequence statistic of r4w2/r37 (K ~ n m^2/(2 delta^3) per exact-degree window -> infinity, pairing-level only; simple-graph transfer unproved). Both readings: literal conjecture has no proof route; the exact-degree form (g fixed) remains the only plausible true statement, and r37/r4w2 say even that needs conditioning on a host statistic.

## 3. Not done
Rigorous transfer to nu_D (needs lower bound on Var(k|G) under the 1/N tilt); simple-graph version of r37 Lambda-shift; anything on repairing the statement (target Z/E[Z|G,g,Q]).

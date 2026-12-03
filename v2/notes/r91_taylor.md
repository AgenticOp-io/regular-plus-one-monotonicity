# r91: Taylor route for (R2*) gap 4 (real y) -- identity verified; the L^4/n^2 bound is NOT proved

Script: `scripts/r91_taylor.py` (`python -I`, asserts pass). main.tex untouched. Context: r90_gap4.md §3.

## 1. Identity (PROVED, checked exactly)
Let m(x)=E_x T, v(x)=Var_x T, tilt ∝ x^T, f(x)=E x^T. Then (log f)' = m/x, m' = v/x, v' = κ3^{(x)}/x, so
(log f)'' = (v−m)/x² = κ_[2]^{(x)}/x²,  (log f)''' = (κ3−κ2)/x³ − 2(κ2−κ1)/x³ = (κ3−3κ2+2κ1)/x³ = κ_[3]^{(x)}/x³,
where κ_[3] = μ3 − 3μ1μ2 + 2μ1³ is the 3rd factorial cumulant (μ_k = E_x (T)_k). Taylor with integral remainder at 1 gives
R_tail(y) = ∫_1^y (y−x)²/2 · x^{−3} κ_[3]^{(x)} dx, exactly the stated identity (the κ_k of r90 are factorial cumulants,
log f(1+u)=Σκ_k u^k/k!). NUMERICS check: (log f)''' vs κ_[3]^{(x)}/x³ at x=1,1.7,3 (<1e-12) and the integral identity at
y=2,3 (<1e-15) on exact ν_L⊗ν_L for (n,L) = (6,2),(8,2),(8,3),(10,2),(8,1),(10,1).

## 2. Small-n data (NUMERICS)
sup_{x∈[1,2]} |κ_[3]^{(x)}| / (L^4/n^2) = 5.5, 6.7, 5.1, 6.9, 5.9, 3.3 for the six cases (bounded, no blow-up), and x=1 values
κ3(1)/(L^4/n^2) = 1.5, 1.2, 2.6, 1.1, 0.4, 0.9. At y=3 the sup grows (≈ 2–3x), as expected from the x³ and tilted-mean growth.
n ≤ 10 is pre-asymptotic (r90 §4); this is consistent with, not evidence for, the C L^4/n^2 bound.

## 3. What is NOT proved (OPEN, sharpened)
No bound sup_{x∈[1,y]}|κ_[3]^{(x)}| ≤ C L^4/n^2 is proved. What Lemma P gives: for x ≥ 1 (so f(x) ≥ 1),
E_x C(T,k) = x^k f^{(k)}(x)/(k! f(x)) ≤ x^k Σ_j C(k+j,k)(x−1)^j E C(T,k+j) ≤ P(D)^{-1} x^k (eL²/2)^k e^{e(x−1)L²/2}/k!·(const),
i.e. each tilted μ_k is O(L^{2k}) up to the factor P(D)^{-1}e^{O(L²)}, hence κ_[3] = O(L^6)·e^{O(L²)}: the naive bound,
and it already loses the e^{O(L^2)} constant because Lemma P only has an upper bound on f.  The needed cancellation is the third
Ursell (connected) function of the shared-edge point process under the tilt:
  κ_[3]^{(x)} = Σ over ordered triples of distinct edges (e1,e2,e3) of the truncated correlation
  ρ3 − ρ2ρ1 − ρ2ρ1 − ρ2ρ1 + 2ρ1ρ1ρ1  (ρ_j = tilted j-point density of {e ∈ F1∩F2}),
and it is Θ(L^4/n^2) only if (i) pair correlations satisfy ρ2(e,e')=ρ1ρ1(1+O(L²/n)) for adjacent and disjoint pairs, and
(ii) the triple correction is of the same relative order uniformly in x∈[1,y]. At x=1 (i) is r67/r88-type input (exact pair
probabilities are forced by S_n-invariance, r90 kappa2_closed); the tilt makes ν⊗ν⊗(x^T) a Gibbs measure on pairs of graphs
with an attractive edge-overlap weight, and (i),(ii) under that weight are the new input. Using r88's one-edge weighted switching
would need a version with weight x^{|F1∩F2|} on the switched edges; not attempted here (no new switching proof in this round).
Also: (log f)''' bounded on [1,y] is implied by (Z_R) via r90 §1(b), and conversely sup_x κ_[3]^{(x)} = O(L^4/n^2) is a real-axis
statement strictly weaker than (Z_R), so it is the right target, but d/dx κ_[3]^{(x)} ∝ κ_[4]-type terms, so it cannot be
bootstrapped from x=1 data without a bound on κ_[4]^{(x)} (same difficulty one order up).

## 4. Status
(R2*) gap 4 remains OPEN. Reduced statement: (T3) sup_{x∈[1,y]} |κ_[3]^{(x)}(T)| ≤ C(y) L^4/n^2 for L=o(√n), equivalently
tilted pair/triple edge-overlap decorrelation with relative error O(L²/n) uniformly in the tilt x ≤ y.

## 5. r91b: tilted Ursell route for (T3) -- termwise route REFUTED; L=1 identity; (T3) still OPEN

Scripts: `scripts/r91b_ursell.py` (exact Fractions, all asserts pass, ~3 s), `scripts/r91b_L1.py` (exact, asserts pass).
Setting as §0 of r90: xi_e = 1{e in F1∩F2}, tilted joint law P_x ∝ nu(F1)nu(F2)x^T, x in [1,y]. P_x is S_n-invariant, so
rho1 is constant, rho2 depends only on pair pattern (adj/dis), rho3 only on triple pattern (disj3, P3+K2, P4, star, tri).

**(a) Exact pattern decomposition (PROVED, asserted exactly for n<=12 L=1, n<=10 L=2, x=1,2,3).** With E=C(n,2), N_pi the
number of ordered triples of distinct edges of K_n of pattern pi and u3(pi)=rho3−rho1(rho2(p12)+rho2(p13)+rho2(p23))+2rho1³:
  kappa_[3]^{(x)} = Σ_pi N_pi u3(pi) − 6 rho1 kappa_[2]^{(x)} − 4E rho1³,   kappa_[2]^{(x)} = Σ_p N_p(rho2(p)−rho1²) − E rho1².
(The last two terms are the coincident-index parts of mu1·mu2 and mu1³; the plan's "sum over edge triples" omits them.)

**(b) Step (1) as posed is FALSE for adjacent pairs (PROVED + exact numerics).** For L=1 two adjacent edges never lie in one
matching, so rho2(adj)=0: rho2/rho1²−1 = −1 for every x. For general L at x=1, P(e,f in F)=L(L−1)/((n−1)(n−3)) for adjacent
e,f, so the relative pair correlation is (1−1/L)²(n−1)/(n−3)−1 = −2/L+O(1/L²+1/n), not O(L²/n) (exact: −0.684 at n=10,L=2,
matches the table; tilted x=2,3: −0.62, −0.57). Disjoint pairs do satisfy relative O(1/n) in the data (n·r2_dis ≈ 4 for L=1,
≈0.55–0.7 for L=2), consistent with the O(L²/n) claim, but adjacency is a hard constraint, not a weak correlation.
Hence no tilted switching argument can give step (1) for all pairs: one-edge switching can at best give the
correct *main term* (1−1/L)² for adjacent pairs, with a relative error.

**(c) Step (3) termwise cannot work (NUMERICS + power counting).** |kappa_[3]| / Σ_pi|N_pi u3(pi)| (incl. diag term):
  L=1: n=8,10,12 → 0.040, 0.019, 0.012 (x=1); 0.093, 0.024, 0.015 (x=3).   L=2: n=8,10 → 0.066, 0.047 (x=1); 0.140, 0.105 (x=3).
For L=1 the relative Ursell function of P3+K2 triples is Θ(1) (−1.9, −1.3, −1.0 at n=8,10,12) and of disj3 is ≥1, so
|N_pi u3| ~ n^5·n^{-6} = 1/n for single patterns while kappa_[3] = Θ(1/n³) (see (d)): two orders of n cancel between patterns.
For general L the same count gives |N_{P3+K2} u3| ≈ n^5 (L/n)^6 · |relative u3|, which is ≤ L⁴/n² only if the relative
Ursell function is O(1/(L² n)); the adjacent pair inside a P3+K2 triple already has an O(1/L) defect. So bounding each
pattern's Ursell function separately (by switching or otherwise) loses at least a factor n·L; the L⁴/n² size of kappa_[3]
is a cancellation between patterns (and the diag terms), and a proof has to keep the exact identities that produce it
(S_n-invariance relations among rho2(adj), rho2(dis), rho1 such as Σ_f rho2(e,f) = E_x[T·xi_e]) rather than estimate termwise.
The one-edge weighted switching of r88 was therefore not carried out: its output (per-edge relative errors O(L/n)) is
exactly the termwise information shown here to be insufficient.

**(d) L=1 (PROVED identity, NUMERICS for the rate).** E(T)_k = (m)_k (2m−2k−1)!!/(2m−1)!!, m=n/2, hence with Z ~ N(0,1)
  f(1+s) = E(Z²+s)^m / E Z^{2m}   (exact; checked against enumeration n=6,8,10 at x=1,2,3).
Exact kappa_[3]^{(x)}·n² for n=50,100,200,400,800: x=1: .026,.011,.0053,.0026,.0013; x=3: .81,.33,.15,.071,.035;
x=5: 4.4,1.6,.71,.33,.16. So for L=1, kappa_[3]^{(x)} = Θ_x(1/n³) on [1,5]: (T3) holds numerically with an extra 1/n.
SKETCH (not completed): with W=Z², Q ∝ (W+s)^m dP, V=1/(W+s), (log f)''' = m³κ3^Q(V) − 3m²Cov_Q(V,V²) + 2m E_Q V³; Laplace at
W ≈ 2m gives each term O(1/m²) (so (T3) for L=1), and the 1/m³ rate needs one more order of the expansion. L=1 is not the
regime of interest (L→∞), so this is a consistency check, not progress on gap 4.

**(e) Status.** (T3) and (R2*) gap 4 remain OPEN. What r91b settles: the reduction "tilted pair/triple decorrelation with
relative error O(L²/n) uniformly in x" in §4 is not a correct reformulation of (T3) -- it is false for adjacent pairs and,
even corrected, insufficient by power counting. A viable route must control kappa_[3]^{(x)} through a quantity where the
cancellation is built in, e.g. (i) the L=1 Gaussian-moment representation generalised to L matchings (ν_L is a sequential
product of matching laws; whether a similar integral formula exists for E x^T is the open question), or (ii) bounding
(log f)''' on [1,y] from a zero-free region (Z_R), which r90 shows implies it.

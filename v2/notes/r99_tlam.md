# r99: (Tri) PROVED by edge-switching; (Lam) still OPEN; (T3) not yet assembled
Script: `scripts/r99_tri.py` (`python -I`, <5 min, asserts pass). main.tex untouched. Setting as r96: uniform ordered L-tuple of disjoint PMs, p(S)=P(S⊂F).

## 1. (Tri) — PROVED (new, no P(D), no Lemma P)
**Lemma.** For a triangle abc and n ≥ 4L, p(abc) ≤ L(L−1)(L−2) / ((n−1)(n−4L+2)²). Hence E_ν t(F) = C(n,3)p ≤ (2/3)L³ for n ≥ 8L (and ~L³/6 for L=o(n)).
Proof. The three edges lie in three distinct matchings (adjacent edges cannot share one), so p(abc) ≤ Σ over injective colourings (i,j,k) of
P(ab∈M_i, bc∈M_j, ca∈M_k); there are L(L−1)(L−2). Fix a colouring.
*Switch 1 (remove ab from M_i).* For T in A={ab∈M_i,bc∈M_j,ca∈M_k} pick an oriented pair (x,y) with xy∈M_i, x∉N_F(a)∪N_F(b), y∉N_F(a)∪N_F(b);
replace {ab,xy} by {ax,by} in M_i. Result is a tuple of disjoint PMs (ax,by∉F, so no clash with other colours), still containing bc_j, ca_k.
Count: |N_F(a)∪N_F(b)∖{a,b}| ≤ 2L−2, each kills ≤1 edge of M_i, so ≥ n/2−1−(2L−2) good edges, ×2 orientations ⇒ ≥ n−4L+2 choices.
Reverse: given the image, with a,b,c,i fixed, x=M_i(a), y=M_i(b) are determined, so the map (T,choice)→T' is injective. Thus
|A|(n−4L+2) ≤ |{bc∈M_j, ca∈M_k}|. *Switch 2* (remove bc from M_j with the same argument, forced vertex a ∈N_F(c)) gives
|{bc_j,ca_k}|(n−4L+2) ≤ |{ca∈M_k}|. Finally P(ca∈M_k)=1/(n−1) exactly (S_n-invariance, E|M_k|=n/2). Dividing by |Ω| gives the Lemma. ∎
Consequence: r96 §5's requirement E t ≤ C L²√n holds for L ≤ n/8, so **kappa_3(1)=O(L⁴/n²) is now PROVED for all L=o(√n)** (the formula of r96 §5 is itself
PROVED mod the pattern-count algebra it asserted; the t-dependent terms are ≤ 6τ²/n³ + 2L³τ/n³ ≲ L⁹/n³ ≤ L⁴/n² for L ≤ n^{1/5}… and for larger L
need τ²/n³≲L⁴/n², i.e. τ ≲ L²√n, true since τ≤(2/3)L³ ≤ L²√n when L ≤ (3/2)√n. OK for L=o(√n)).
The same switching, iterated k times, also gives p(S) ≤ L^k/∏_{j<k}(n−2(L+k)−…) for any S with a K-edge-colourable pattern — a P(D)-free Lemma P for k ≪ n/L
(NOT written out/checked; only the triangle case is used and asserted here).
NUMERICS (full-rejection MC of ν_L): E t = 1.11/1.08 (n=30/60, L=3), 4.26/4.09 (n=60/120, L=4), below the bound and near (L−1)³/6.

## 2. (Lam) — OPEN
Needed: sd(R) ≤ C c² where Λ = λ₀ − cN + R. This requires p(S+e)/p(S) = p(e)(1+Σ_{f∈S}φ_ef)(1+O((|S|L/n)²)) with *two-sided* error. Switching as above only
gives one-sided inequalities (forward count ≥, reverse ≤); a two-sided second-order statement needs forward and backward multiplicities matched to
relative error O(L²/n²) per forced edge, i.e. an asymptotic count, not a bound. I did not find a shortcut; not attempted beyond this assessment.
Only exact check made: L=1, where Λ(S)=u(n−2s)/(2(n−2s−1)) is a deterministic function of N=s, so R is deterministic with slope c~u/n²; there
kappa_[3](N)·n² (u=½,1,2; n=20..160) = 6e-4…5e-6 and decays fast (NUMERICS, exact rationals). Consistent with (T3) but L=1 is degenerate (c_pair∝(L−1)).
No larger-n numerics for L≥2 beyond triangle counts: kappa_[3] there needs p(S) tables or a precision beyond MC.

## 3. Status of (T3)
PROVED: x=1 (u=0) bound for L=o(√n) (§1). OPEN: u∈[u₀,y−1] (needs (Lam), Var(h)≤Cm², Cov(N,h)=O(m)) and small u<u₀. (T3) is NOT assembled.

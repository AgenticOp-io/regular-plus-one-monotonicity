# r88: Hypothesis R -- PROVED (in the form below, with B=0), explicit constants

Script: `scripts/r88_hypR.py` (python -I; asserts pass). Nothing edits main.tex.

## Precise statement (the one that is proved)
n even, U, F1 graphs on [n], Delta(U)<=L, Delta(F1)<=2L, y in [1/2,3], mu(M) ∝ y^{|M∩F1|} 1{M∩U=∅} on perfect matchings, Z(F1)=E_unif[y^{|M∩F1|}1{M∩U=∅}].
**Theorem R (one edge).** For e∉U∪F1: |ln Z(F1+e) − ln Z(F1) − (y−1)/(n−1)| <= A0 L/n², A0=270, for n>=1e6, 1<=L<=sqrt(n)/2.
**Corollary (Hypothesis R, with B=0).** Let F,U have max degree <=L, m=|F∩U|. Z(F,U)=Z(F\U,U) exactly (M avoids U). Let F0=(F\U)∪G, G a set of m edges outside U∪F, Delta(F0)<=2L
(exists: at least n/2 vertices have degree <2L; greedy). Telescoping Theorem R over the m added edges (all intermediate graphs have Delta<=2L):
 ln Z(F,U) = ln Z(F0,U) − m(y−1)/(n−1) + eps, **|eps| <= 270 L m/n²**, i.e. gamma=-(y-1)/(n-1), A=270, **B=0** (so any B>=0 works).
Uniform in y∈[1/2,3] (y may be history-dependent), valid for ALL m<=nL/2 (no truncation). Hypothesis R is TRUE and is a per-edge statement; no cluster expansion is needed.

## Proof (PROVED, elementary)
Fix e=uv∉U∪F1, f=1_{F1}, p=mu(e∈M).
1. **Exact identity.** For M∋e and ordered (a,b) with ab∈M−e, ua,vb∉U ("admissible"), M'=M−e−ab+ua+vb. (M,(a,b))->M' is a bijection onto {M'∌e in support : M'(u)M'(v)∉U} (inverse reads a=M'(u), b=M'(v)). Weight ratio w(M')/w(M)=y^{a'}, a'=f(ua)+f(vb)−f(ab). So
 p·E_mu[S | e∈M] = (1−p)(1−δ), S=Σ_adm y^{a'}, δ=mu(M(u)M(v)∈U | e∉M).  (exact; checked in Fractions, n=10,12)
2. **Bounds on S.** #adm ∈[n−2−2L, n−2]. Pairs with f(ua) or f(vb)=1: <=2·(2L)=2L1 (L1=2L), y^{a'}∈[1/4,9]; pairs with f(ab)=1: <=2X', X'=|(M−e)∩F1|, y^{-1}∈[1/3,2]. Hence
 n−2−2L−2L1−2X' <= S <= n−2+16L1+2X'.
3. **Crude one-edge bound (any edge g∉U, g may be in F1).** Same identity, a'∈[−2,2], y^{a'}>=1/9: p_g <= 9/(n−2−2L). Conditioning on g∈M gives the same type of law on n−2 vertices (U,F1 restricted), so P(ua,vb∈M)<=81/((n−2−2L)(n−4−2L)).
4. **x̄ = E[X'|e∈M] <= 9(n−2)L/(n−4−2L)** (<= (n−2)L1/2 edges, each prob <=9/(n−4−2L)). **δ(1−p) <= (#ordered (a,b) with ab∈U <= nL)·81/((n−2−2L)(n−4−2L)).**
5. Assemble: p=(1−δ)/(s̄+1−δ), s̄=E[S|e∈M] in [sL,sU] (linear in x̄). So p=(1+O(L/n))/(n−1) with explicit p_L<=p<=p_U; then |ln(1+(y−1)p)−(y−1)/(n−1)| <= 2|p−1/(n−1)|_max+ t²/(1−|t|), |t|<=2p_U. Script `A0(n,L)` evaluates n²/L times this in Fractions; max over n∈{1e6,4e6,1e8,1e10,1e14}, L∈{1,2,10,sqrt(n)/20,sqrt(n)/200,sqrt(n)/2}: **266.0** (asserted <=420; claim 270). Asymptotically the bound is c·L/n² with c≈131·2 (+4/L); worst case at L=sqrt(n)/2 for n=1e6.
   (The A0 grid check is a finite evaluation of an explicit monotone-in-n expression, not a symbolic proof for all n>=1e6; the dependence is rational in n,L and the large-n limit is attained from above-n decreasing.)
Brute force (Fractions, n=10,12, random U,F, y∈{1/2,1,2,3}, 312 instances): identity exact; every inequality in 2–4 asserted.

## What this does to r87's integration (checked by hand, NOT rerun)
eps̄(m)=A L m/n² is linear, so Σ_j|eps_j| <= A L² T/n² = cT, c=AL²/n²<=A/(4n)<<ln2/2. Using r87's T1 tail (P(T>=s)<=e^{aL²−s ln2}-type) and the split at s0=CL²+C''ln n:
|ln E e^{Σeps}| <= c s0 + (tail term) = O(A(L⁴+L² ln n)/n²) -- the L⁵/n³ term disappears. o(1) for L=o(sqrt n). r87's cutoff constants were sketch-level and remain so.

## Caveats (honest)
- The "m=0 reference" is ln Z(F0,U) for ANY admissible F0 with |F0|=|F|, Delta<=2L; Theorem R shows m-dependence is linear with error <=270Lm/n². It does NOT show ln Z(F0,U) is F0-independent (that is the second-order/cluster statement of r36 §2, r63; per swapped edge first-order terms cancel and the crude cost is 2·270 L/n² per edge, i.e. O(L²/n) total -- too weak; the r36 §2 O(L³/n²) F-independence is still the gap-2 input).
- gamma is exactly -(y-1)/(n-1); if r36's gamma_j has an extra O(L/n²) it is absorbed in A.
- Constants crude (p_g<=9/(n-2-2L) uses y^{a'}>=1/9). n0=1e6 chosen for (131.5·L/n)<=0.1 at L=sqrt(n)/2; smaller n0 possible with the same formulas.
- Gaps 3, 4 and the r41 §2 link untouched. Unrefereed.

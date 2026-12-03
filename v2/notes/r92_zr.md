# r92: (Z_R) -- NOT proved; reduced to the disjointness conditioning

Scripts: `scripts/r90b_zeros.py` (fixed, all asserts pass), `scripts/r92_perH.py`. main.tex untouched.
Labels: PROVED / NUMERICS / OPEN. (Z_R) itself is OPEN.

## 1. r90b_zeros.py checked
The interrupted script failed only on a float overflow/underflow in `closes(m)` (2.0**(1-m), exp(m/4) for m>~1000). Rewritten in
logs; now passes: q_k identity exact (m<30), e_m zero-free on |z|<=m/4, zeros of R_H(w)=sum nu_k(H)w^k/(m)_k have
|w|d/m >= 0.394 on 60 random H (claim 1/16), closing inequality for all m in [5,20000]. These are NUMERICS for the
"Theorem A" idea; no written proof existed, so I did NOT verify the proof (Szego composition with e_m, then averaging over
S~Beta in q_k=E(2S)^{-k}/(m)_k). Status of Theorem A: unrefereed sketch + checks.
What Theorem A would give if right: for ONE uniform PM M and ANY graph H of max degree d, E_M (1+u)^{|H cap M|} has no zero
for |u| <~ c m/d. It covers L=1 and F2 = single PM against a fixed L-regular F1. For F2 = union of L INDEPENDENT PMs (no
disjointness) and fixed F1=H it gives g_H(x)^L zero-free on |x-1|<=c n/L, uniformly in H.

## 2. Why this does not give (Z_R) (the real barriers) -- precise
(a) Disjointness conditioning. nu_L = independent M_1..M_L conditioned on D = {pairwise disjoint} = prod_{i<j} 0^{|M_i cap M_j|}.
So f(x) = E_indep[ x^{T} prod_{same side} 0^{|M_a cap M_b|} ] / P(D)^2: a multivariable overlap polynomial Z(y_ab) at
y_cross = x, y_same = 0. y_same = 0 is at distance 1 from the base point y=1, so no perturbation/Asano-contraction argument
around y=1 reaches it; the same-side weights 0^{...} are exactly the non-small part. P(D)=e^{-Theta(L^2)}.
(b) Averaging over F1. Even if every g_H(x) (F2~nu_L, H fixed) were zero-free on |x-1|<=R, f = E_H g_H is not: g_H(1+u) has phase
~ u kappa_1 with kappa_1 ~ L/2 independent of H but H-dependent corrections from kappa_2(H) u^2 etc.; a sector bound uniform in H
at |u| ~ eps n/L needs the H-dependence of log g_H controlled to o(1), i.e. the cumulant bounds one wants to prove (circular).
(c) The L=1 mechanism (Gaussian trick E(g^2+w)^m) has no analogue: p(S) for S in H is not a product of per-edge factors for
L>=2 (r9w2 sec 4); r47/r49/r51 dead ends (different polynomial P_H) not retried.

## 3. NUMERICS (new)
- L=2 exact for n<=36 (closed-form EGF, r90b part B, kappa1/kappa2 cross-checked): nearest zero of f(1+u):
  rho/n = .223,.219,.200,.198,.193,.193,.189,.190,.188,.188,.187,.187,.186,.186,.186 (n=6..36), zero is on/near the negative real
  axis (arg ~ +-pi). So rho L/n ~ 0.37 and still decreasing slowly, flattening ~0.185 n: consistent with rho = Theta(n/L), no O(L) barrier at L=2.
- Per-F1 radius (route 3), exact nu_L, 60 random distinct H: (n,L)=(8,2): min rho_H = 1.441, median 1.818 (averaged f: 1.754);
  (10,2): min 1.780, median 2.323 (avg 2.004); L=1: single value (2.753; 3.219) = averaged. So per-H zero radius is
  not smaller than the averaged one by more than ~20% on these tiny cases: supports "route 3 is true", not a proof.
- Kappa3 for L=2 decays ~ 1/n^2 (0.0102 at n=36), matching 5L^4/n^2 scale only asymptotically.

## 4. Sharpest open statement
(Z_R) follows from either of:
 (S1) [conditioning] For each fixed 2-regular-or-L-regular H, G_H(x)=E_{M_1..M_L indep} x^{sum|H cap M_i|} prod_{i<j}0^{|M_i cap M_j|}
      has no zero in |x-1|<=R=omega(L+(L^2 log n)^{1/3}) AND arg G_H(1+u)-L kappa_1 Im u varies by <pi/2 over H (sector bound); or
 (S2) the same for G(x)=E_H G_H(x) directly, via a representation as Z(y) with y_same=0 and a zero-free polydisc argument
      (Barvinok-type) that must tolerate the weight 0 on same-side pairs -- the missing idea.
Independent-matchings model (drop D): Theorem A would give zero-freeness of g_H^L at radius c n/L, but f=E_H g_H^L still needs (b).

## 5. r92b: Kotecky-Preiss and Barvinok routes (script `scripts/r92b_kp.py`, ~10 min; all asserts pass)

**PROVED (Mayer representation).** Since F,H are independent, expanding (1+u)^{|F cap H|} = prod_{e}(1+u 1[e in F]1[e in H]) gives
  f(1+u) = sum_{S subset E(K_n)} u^{|S|} p(S)^2,   p(S) = P_{nu_L}(S subset F).
Same-side disjointness is now inside p(S) (p(S)=0 unless S has max degree <= L), so the weight 0 is absorbed, not perturbed.
Checked exactly (Fractions) against direct enumeration at (n,L) = (6,1),(6,2),(8,1),(8,2),(8,3).
For L=1: p(S) = (n-2k-1)!!/(n-1)!! for a matching S, so f(1+u) = sum_k u^k m_k(K_n) [(n-2k-1)!!/(n-1)!!]^2 (asserted n=6,8).

**PROVED (the KP scale is n/L^2, not n/L).** p(e) = L/(n-1) exactly, so the single-edge activity summed over the edges at a
vertex is |u| L^2/(n-1) (script confirms exactly). Any KP/Dobrushin condition therefore needs |u| <= eps n/L^2.
The proposed "|u|L/n per shared edge" is per edge of a fixed H. There are L such edges per vertex, which gives L^2/n again.
Radius eps n/L^2 is still sufficient iff n/L^2 >> L + (L^2 log n)^{1/3}, i.e. **only for L = o(n^{1/3})**.
Exact zeros (NUMERICS): rho_u L/n ~ 0.43-0.45 for L=2,3 at n<=8, and rho_u L^2/n grows with L (0.88, 1.28). So the true
radius looks like n/L and KP loses a factor L. For L=1 (closed form), rho_u/n = 0.322, 0.302, 0.290, 0.284 at n=10,20,40,80.

**OPEN (why KP does not close).** p(S) is not a product over the components of S. Two vertex-disjoint edges already
interact: p(e,f)/(p(e)p(f)) - 1 = +0.40, +0.17, +0.089 at n=8, L=1,2,3 (L=1: exactly 2/(n-3)). This is a soft pair
interaction between ALL pairs of polymers, not a hard-core one, plus genuine k-body terms (L=1: log prod_j n/(n-1-2j)).
Plain KP does not apply. A soft-core/many-body cluster expansion (Fernandez-Procacci type) would close at |u| <= eps n/L^2,
given the following:
  (Lemma K, OPEN) for |S| = k <= k0 with max degree <= L, log[p(S)/prod_e p(e)] = sum_{T subset S, |T|>=2} Phi_T, where
  Phi_T = 0 unless T is "touching or short-range", and |Phi_T| <= (C L/n)^{|T|-1} after summation over T containing a given edge.
Pair activity check: sum over all edges of |u| p(e)^2 * C/n = O(|u| L^2/n). This is the same order as the hard-core
part, so Lemma K at that strength suffices. For L=1 Lemma K holds (explicit product), so **f is zero-free for |u| <= eps n
when L=1** follows from the closed form. I have not written the soft-core expansion in full, so this stays a sketch.
For L>=2, Lemma K is a statement about P(S subset F) for FIXED finite S under nu_L. That is local, unlike (S1)/(S2), and should be
reachable by r62/r67c-style switching (edge marginals conditioned on forced edges, relative error O(kL/n)). That is the
recommended next step.

**Barvinok (NUMERICS + OPEN).** The one-edge ratio f_H(1+u)/f_{H-e}(1+u) at |u| = 0.5 n/L^2 has |arg| <= 0.30 rad (n=8,L=2)
and <= 0.19 rad (n=8,L=3) over 20 H, all edges, and 49 angles. Small n only. The induction step needs
P(e in F | S subset F, T cap F = empty)/P(e in F) in 1 + O(L/n) uniformly in forced/forbidden sets of size <= k0. That is the
2-body form of Lemma K, so both routes reduce to the same lemma.

**Verdict.** Neither (S1) nor (S2) is proved. Both routes reduce (Z_R) to Lemma K, a local correlation-decay statement for
nu_L, at radius eps n/L^2. That radius is a full win only for L = o(n^{1/3}). For larger L a different idea is needed: the numerics
say the true radius is ~ n/L.

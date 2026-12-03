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

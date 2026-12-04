# r127: (Z_R) by polymer expansion + Kotecky-Preiss -- PARTIAL (KP at radius n/L is REFUTED; n/L^2 needs one unproved decoupling)

Script `v2/scripts/r127_zr_kp.py` (`python -I`, asserts pass, ~1 min). Nothing new is proved about (Z_R); the proved range stays r92c's L=o((log n)^{1/4}).

## 1. Polymer gas from sigma-relabelling (exact, checked)
For fixed L-regular (F,H): E_sigma x^T = sum_{S' subset F} (x-1)^|S'| inj(S',H)/(n)_{v(S')} (exact Fractions, n=6,8, k<=4, three (F,H) pairs).
Polymers = connected edge sets of F, incompatible if they share a vertex. A tree polymer gamma has weight <= |u|^k n^{-k} prod_v (L-1)_{c_v}
(c_v children; root (L)_c). Edge activity is |u|L/n as planned. Checked: inj <= n^c L^(v-c), and for several components inj(S') <= prod inj(gamma_i)
(images must be disjoint), which is the global soft coupling between all polymers.

## 2. KP at radius c n/L fails: the vertex entropy (REFUTED for the absolute-value gas)
Rooted-tree majorant: B = Phi(zB), z=|u|/n, Phi(y)=sum_c C(L-1,c)^2 c! y^c (all terms positive, so this IS the absolute-value gas; KP, Dobrushin and any
absolutely convergent cluster expansion need it finite). Critical z* = max_y y/Phi(y). Exact numbers: z*L^2 = 1.32, .90, .55, .45, .41, .39, .38 for L=3,4,8,16,32,64,128
(-> 1/e), z*L = .44, .22, .069, .028, .013, .006, .003. At |u|=c n/L, log Phi/L = .32-.35 (c=1/2): the sum is e^{Theta(cL)}. So the absolute-value KP radius is n/(eL^2) (asymptotically), a factor L
below the true zero radius ~0.4 n/L (r121). The per-edge activity L|u|/n is small, but the sum over the (L-1)_j orderings at a vertex is not; the truth needs the
cancellation of the alternating Laguerre-type vertex polynomials (r92 6.6), which positive-weight methods cannot see. Hence "all L<=sqrt(n)/3 via KP at c n/L" cannot work.

## 3. What radius, and what is missing
- KP radius n/(eL^2) would give (Z_R) with R=omega(L+(L^2 log n)^{1/3}) only for L=o(n^{1/3}) (r92), not L<=sqrt(n)/3.
- Even that is NOT proved: the polymers interact through (n)_v (injectivity), a pairwise 1/n coupling between ALL polymers, nonperturbative at |u|~n/L^2
  (expected polymer count ~ |u| kappa_1 ~ nL^{0}... Theta(n) >> sqrt n; r92c's additive comparison with e^{u kappa_1} caps at log n/L^2 for this reason). L=1 handles it with the Beta mixture
  f=E e_m(u Lambda) (r92c 6.4). A general-L analogue (mixture over the mean-field variable, then a polymer gas with vertex weights (L)_d) is the missing piece; I did not find it
  (1/prod(N-1-2i) is not a fixed-law moment, so the L=1 trick does not transfer verbatim).
- Retired routes not retried. Recommended: stop KP; the only route left that respects the n/L scale is cancellation-aware (Laguerre/HL on the vertex gas) plus a mixture for c_k^2.

Outcome: **partial** (radius n/L refuted for KP-type methods; n/(eL^2) is the ceiling and is unproved).

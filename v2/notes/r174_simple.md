# r174: r168 G2 + G3, pairing -> simple graphs and the McKay factors (2026-12-04)

Outcome: **PARTIAL.** One exact identity is new and machine-checked (loops excluded from the Gaussian field). The simple-graph
transfer is reduced to McKay's pairing-probability formula, whose factors are explicit; the range is stated. The double-edge
exclusion has no exact Gaussian form, and G1 (Laplace analysis) is still not done, so nothing about (F) is proved.
Script: `v2/scripts/r174_simple.py` (`python -I`, ~1.5 min, all asserts pass).

## 1. Where simplicity actually enters (exact, sec 1 of r163 unchanged)
E_mu R^2 = sum_{Y,Y'} P(Y)P(Y') N_d N_d(Y u Y') / (N_d(Y) N_d(Y')), N_d(W) = #simple d-regular graphs containing W.
P(simple) = exp(-Theta(d^2)) is not the issue: it cancels. The issue is the ratio of counts N_d(.), each of the form
N_d(W) = [(s)!/((s/2)! 2^{s/2} prod r_v!)] * P_pair(simple and avoids W), r = d - deg_W, s = sum r.
The combinatorial prefactor is exactly what the pairing model (r168 sec 2) already computes; so
**the transfer is the factor P_pair(simple, avoids W)**, nothing else. (G2 and G3 are the same object.)

## 2. Factor form (McKay 1985, quoted, not read at source; same citation level as r161)
P_pair(simple, avoids W) = exp(-lam - lam^2 - mu)(1+O(Delta^3/s)),  lam = sum r(r-1)/(2s),  mu = sum_{ij in W} r_i r_j / s.
Heuristic meaning: Poisson counts of loops, double edges, clashes with W.
**Checked by MC** (n=120, d=5, 4e5 pairings, two W: circulant 2-regular, random sparse): MC/formula = 0.916 and 0.921, se ~2%.
The 8% deficit is the O(r^3/n)-type error, same sign in both. The mu term is essential (dropping it changes the value by >e^0.5).
Uniform case: lam+lam^2+mu = (d^2-1)/4 - k^2/4, k = deg_W, so the exponent is exactly the d^2/4 constant minus k^2/4.
Hence the correction in sec 1 is exp((k_U^2 - k_Y^2 - k_Y'^2)/4) for uniform degrees: deterministic, absorbed in normalisation.

## 3. Loops excluded exactly (proved, brute-force checked)
Excluding same-vertex pairs sets the kernel to 0 inside each vertex block. Wick with that covariance = normal ordering:
sum over loop-free pairings of prod_v ... = E_t E_xi prod_v :<xi,phi(t_v)>^d:, with :x^d:_s = sum_j (-s)^j d!/(j!(d-2j)!2^j) x^{d-2j},
s = |phi(t)|^2 = 1 + lam t^2. Checked exactly (integer coefficients in lam) at (n,d) = (3,2), (4,2), (4,3). So lam (the loop term)
needs no McKay input in the Gaussian formulation: it is replaced by a Hermite vertex polynomial. Double edges are not pairwise
(kernel is between pairs of pairs), so the lam^2 term and mu stay as a multiplicative factor; I found no exact Gaussian form.

## 4. Size of the factors under the Gaussian field (derivation, one numerical check; NOT a proof)
Given xi, vertices are i.i.d. (the product E_xi prod_v of r168). So lam, lam^2, mu are functions of empirical moments of i.i.d.
vertex variables. With g ~ mean gb = eps d, M = n gb:
- sd(lam) ~ sqrt(gb/n); sd(lam^2) ~ 2 lam sd(lam) ~ gb^{3/2}/sqrt n. MC (Bin(d,1/2), d=60, n=4e3..6.4e4): both fall as n^{-1/2} with constants 0.35 of these predictions.
- A factor exp(c * empirical moment) is a per-vertex tilt exp(h(g_v)/n); its effect on log of the partition function is E h + Var(h)/(2n).
  For the lam^2 linear term h = g^2/(2n)*n, Var-term ~ gb^3/(2n). It is small iff **d = o(n^{1/3})**; for lam, mu alone iff d = o(n^{1/2}).
- Validity of McKay's formula needs Delta^3/s -> 0: d = o(n^{1/2}) for the dense counts N_d(Y u Y') (forbidden graph of degree ~ d).
So heuristic range of the transfer: **d = o(n^{1/3})**, below the (L_d) target n^{2/5}. Window n^{1/3}..n^{2/5} needs the linear lam^2
tilt resolved (it shifts the saddle, it does not just add noise), i.e. folded into the Laplace analysis G1 as a modified vertex law.

## 5. Not done / not claimed
- G1 Laplace analysis of E_xi Psi^n (the dominant pairs have overlap ~ 1-eps, so the saddle is not the typical-degree point of sec 4).
- McKay at source and its validity with a forbidden graph of degree ~ d; (S) of r163 not touched.
- Sec 4 uses the pairing-model i.i.d. structure; transferring it to the second moment over simple graphs is exactly the claim of sec 1+2, not proved.
- mu_Y of the original R involves Y = G \ Z edges (G-dependent through the host); in sec 1 it is hidden in the W-clash term for W = Y u Y' and is
  covered by the uniform formula only; its non-uniform part (sum over W-edges of r_i r_j) concentrates like lam but I did not bound it.

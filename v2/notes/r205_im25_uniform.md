# r205: IM25 Thm 1.2/1.3 at source: uniformity over the four hosts, explicit constants
Source: arXiv:2508.18731v1, pp.3-6 rendered to page images (pdftoppm), not text extraction.

## Verdict: uniform YES; explicit constants NO. Status: PROVED (reading).
- Quote check: Assumptions 1.1(a)-(e), Thm 1.2 (l0=2ceil((1+p)/sigma), r0=l0-2, R_l0, prefactor 2M/((2 pi Lambda n)^{n/2}|A|^{1/2}), O(n^-p)), Thm 1.3 (gamma=Lambda^-1 Q^-1 (d-lambda g), the d-lambda g bounds with n^{1+eps/2}, conclusion (1.3)) all MATCH main.tex. Sign of eta in lem:r193-hosts is consistent (d-lambda g = -(1-lambda)v).
- Only misquote/omission: IM25 p.4-5 fix the O-discipline: "for sufficiently small eps", there exist n0(p,B,C,sigma,tau_Q,eps), eps0(p,B,C,sigma,tau_Q), c-check, c-hat depending ONLY on those arguments. main.tex omitted "n>=n0, 0<eps<=eps0" and that the constants are existential. Fixed in main.tex (quote paragraph before the Setting).
- Uniformity: the error constant depends on (G,d,beta) only through (p,B,C,sigma,tau_Q,eps). lem:r193-hosts gives B,C,tau_Q depending only on c (Lambda_X>=c/4, |beta_j-beta_k|<=C/n, q(G_X)>=n-6 since Q=(n-2)I+J-S_X, S_X<=4I, Cheeger>=n/2-2; (e) with eps any fixed). So one n0(c) and one constant C(c,p) serve all (D,F1,F2) with min(D,n-1-D)>=cn, all T. Same for prop:im-hosts "uniformly in X".
- Explicit constants: NOT available. n0, eps0, c-hat are existential ("there are values"); proofs by Fourier inversion with unquantified constants. So n_IM(c) in main.tex stays a non-explicit threshold; any statement "for n>=n_IM(c)" is correct but cannot be numerically evaluated.

## Exact hypothesis main.tex needs
(H-IM) For fixed c in (0,1/2) there are n_IM(c), C_IM(c) such that for n>=n_IM, every D with min(D,n-1-D)>=cn, Dn even, every X of max degree <=2 on [n]: with G=K_n-X, d=D*1-x, beta=beta(X) from Thm 1.3, Assumptions 1.1 hold with sigma=1 and (B,C,tau_Q) depending on c; and Thm 1.2 gives log N(G,d) = log[2M/((2 pi Lambda n)^{n/2}|A|^{1/2})] + sum_{r<=4} kappa_r(R_6)/r! + E, |E|<=C_IM n^-2 (p=2, sigma=1: l0=6, r0=4). Uses: p=1 (l0=4,r0=2) at l.5485; p=2 at l.5536, 5708. Delta^2 of E is then <=4 C_IM n^-2, i.e. what lem:matching-cumulant and thm:matching-rate need.
Quantified only existentially; no dependence on T, F1, F2.

# r112: audit of prop:peel-cubic-cancels and promotion (thm:peel-second-moment-sqrt)
Script: `v2/scripts/r112_peel.py` (python -I, exact Fractions, Decimal-80 for logs; passes).

## Verdict
PROMOTED, with stated dependencies: Var P_L/(E P_L)^2 = O_c(L^2/n) for 1<=L<=sqrt(n)/(3w), n>=n_*(c), lambda in [c,1-c].
Not unconditional: it rests on [IM25] exactly as lem:containment-ratio does (see "Not proved").

## Proved here (hand proof + exact check)
1. psi(e)=(a+b)log(a+b)-a log a-b log b, a=m-e, b=N0-m (b constant). So psi'=log lambda(e), psi''=-1/a+1/(a+b)=-(1-lam_e)/(lam_e(N0-e)),
   psi'''=-a^-2+(a+b)^-2, psi''''=-2a^-3+2(a+b)^-3, all exact (script asserts with Fractions). psi'''(0)=-(1-lam^2)/(lam^2 N0^2).
   f(L)=s^2 psi''+s^3 psi'''+R, |R|<=(3/4)s^4 max|psi''''|=O_c(L^4/n^2). So A=-(1-lam^2)/(2 lam^2) is exact to O(L^3/n^2): no sympy needed.
2. Tilt: lambda(e)=lam(1-(e/N0)(1/lam-1)+...), e=Ln => 1/lambda(Ln)=lam^-1(1+BL/n+O(L^2/n^2)), B=2(1-lam)/lam. s^2 psi''(0)=-(1/lam-1)kappa_1 exactly.
3. Cubic cancellation: A+B/(2 lam)-(1-lam)^2/(2 lam^2)=(1-lam)[-(1+lam)+2-(1-lam)]/(2 lam^2)=0 (hand). The L^4/n^2 identity of rem:peel-kappa3 is a cubic polynomial in lam, checked zero at 16 rationals => identically.
4. kappa_2 closed form (any S_n-invariant L-regular law): E(T)_2=sum p_ef^2, p_adj=L(L-1)/((n-1)(n-2)), p_dis from the edge count; exact rational in script.
   kappa_2=-L^3/n+L^2/n+O(L^4/n^2): grid max constant 0.50 (n to 1e8, L to sqrt(n)/2). kappa_1=L^2 n/(2(n-1)) exact.
5. End-to-end: exact f(L)+(y-1)k1+(y-1)^2 k2/2 at y=1/lambda(Ln), lam in {1/3,1/2,2/3}, n in {1e4,1e6,1e8}, L up to sqrt(n)/2: |.|<=2.01(L^2/n+L^4/n^2). No cubic residue.
6. gamma^3 remainder in eq:peel-upper re-derived: Q^-1 bound 3/(n-2) (n-2>=12L), Lam|gamma_j|<=|t_j-tbar|/(n-2)+18L^2/(n-2)^2 (uses |v_j|<=L, not 2L), sum|t_j-tbar|^3<=4L^2T (text has 16, fine) => O(L^2T/n^2+L^6/n^4), T-linear with coeff O(L^2/n^2): absorbed in beta_n. Sign handling (drop psi''<0 term, drop -1/2 v'Q^-1 v, drop -delta'W^-1 delta/2) is right for an upper bound.
7. O(1/n) T-linear terms (determinant tau0 w0 T, |gamma|_1 term) and O(L^2/n^2): enter y*=lambda(Ln)^-1 e^{C'(1/n+L^2/n^2)}, a deterministic number; changes (y*-1)k1 by O(L^2/n+L^4/n^2). No tilt-derivative bound needed since R2* is applied AT y*.
8. y-range: 1<=y*<=Y=2/c for n>=n_0(Y) (lambda(Ln)>=c/2 needs n>=4/c^2; asserted with 0.1% slack on grid) provided n_IM(c) absorbs C'. Lower end 1/2 never used (y*>=1).
9. L=1 (was only "numerically O(n^-3)"): E(T)_k=prod_{i<k}(n/2-i)/(n-1-2i) verified by brute force n=4,6,8 (exact). Then E y^T=sum (y-1)^k E(T)_k/k! = e^{(y-1)/2}(1+O_y(1/n)): factors (1/2)(1+1/(n-1-2i)), k<=n/4 gives O(k/n), k>n/4 killed by 1/k!. So R2* at L=1 is PROVED (error O(1/n), enough). Series checked in script (n=1e3,1e6; y=1/2,2,6).
10. Quantitative: R2* gives C(Y)L^4/n^2+L e^-n, so with L<=sqrt(n)/(3w) everything is O(L^2/n): ratio<=exp(C_* L^2/n), not just o(1). Corollary: ordered peel flat at rate O(L/n) for L<=sqrt(n)/(3w'), w'=max(4/c-1,1) (thm:peel-bounded-to-flat with B=e^{C_*/(9w'^2)}-1), replacing n^{1/3}.

## Not proved (exactly)
- The cumulant part of lem:containment-ratio: Delta[kappa_1+kappa_2/2]=O(L^2/n+LT/n^2) uniformly over every L-regular pair F1,F2. The proof quotes [IM25 Thm 2.5], which is an S_n-averaged statement; eq:peel-upper needs it pointwise (or at least in E exp). Same gap is already inside thm:peel-second-moment-third and cor:peel-flat-third, so the new theorem is no weaker than those. Likewise log N formula [IM25 Thm 1.2] and A.1(a) are external; not re-derived.
- n_IM(c): constants of [IM25] application not made explicit, so n_*(c) is not explicit. The 4/c^2 part is explicit.
- Inherits R2* caveats: r88 steps 1-5 (A0 interval arithmetic r110 checks arithmetic only), r63 Chernoff exponent reading, unrefereed r94/r95 hand steps.
- lambda->0 or 1 with n; L>sqrt(n) (containment lemma no longer applies).
- The text sentences "sympy checks"/"float check n=400" in the proposition proof are now superseded by items 1-5 for A, B, kappa_2 and the cancellation; the floating check of the gamma remainder is replaced by item 6.

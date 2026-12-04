# r119: (Z_R) via stable polynomials / Heilmann-Lieb / Asano / GWS

**Verdict: REFUTED as a route to (Z_R).** None of the four tools gives a zero-free disc of radius ~n/L. Script `v2/scripts/r119_zr_stable.py` (`python -I`, asserts pass, ~30 s).

## 1. The generating polynomial (checked exactly, n=4,6 L=1; n=6 L=2)
E x^T = N^-2 sum_{F1} P(w^{F1}), P(w) = sum_{F2 in supp nu_L} prod_{e in F2} w_e (multiaffine, edge variables), w^{F1}_e = x on F1, 1 off F1. Equals r98 `exact_f_u` coefficientwise. Equivalently the Asano-type contraction of P(a)P(b) along a_e b_e -> x.

## 2. Why each tool fails
- **Real stability in edge variables: false.** A real stable multiaffine polynomial with 0/1 coefficients has matroid-basis support (Choe-Oxley-Sokal-Wagner). The support of P (PMs of K4, K6; 2-factors of K6) violates the basis-exchange axiom (asserted). Same finding as r98 (even the matching polynomial is not Rayleigh in edge variables).
- **Heilmann-Lieb (vertex variables):** works only with edge weight -1 and fixed vertex weights, i.e. for r98's g(u)=sum u^|S| prod ((L)_d)^2 (real-rooted). The x-dependence of f enters through c_k^2 (configuration-model factor), not through z_v, so HL says nothing about |x-1|<R. r98 §3: f_CM has non-real zeros, Stieltjes fails for L>=2.
- **Asano contraction:** needs P(a)P(b) non-vanishing on a product domain, i.e. stability of P. Fails by the previous item. Hence no Lee-Yang contraction to x.
- **Grace-Walsh-Szego:** needs a symmetric multiaffine polynomial; P is symmetric only under S_n acting on edges, not under the full edge permutation group. The only available "polarisation" is x^k -> x^k/C(h,k) (c_k = 2^-k/(h)_k, h=(N-1)/2), which does not preserve real-rootedness: (1+x)^h -> sum x^k has all zeros on |x|=1.
- **Positive-weight sector argument (no stability needed):** all terms x^T have T<=N/2, so f != 0 for |arg x|<pi/N. A sector of opening 1/N, never a disc of radius > pi/N. Useless (need n/L).

## 3. Predicted zero locations vs numerics
- **L=1 (exact, new):** f_1(1+u) = E_g (g^2+u)^m / E g^{2m}, m=n/2 (hafnian of J+uA, Gaussian mixture). Saddle analysis: saddles s^2=2m-u contribute (2m/e)^m e^{u/2}, the s=0 endpoint contributes u^m; zeros sit where |u|=a m with a e^{a/2}=2/e, i.e. **rho/n -> W(1/e)=0.27846**. Exact roots: rho/n=0.3019, 0.2897, 0.2840, 0.2821 (n=20,40,80,120), differences halving toward 0.2785; nearest zeros are a conjugate pair with arg -> pi (2.91, 3.02, 3.08, 3.10), never real at finite n. (A real-rooted/HL picture is therefore false already for L=1.) This is a closed-form rho for L=1 only; r90 had the numerics.
- **L>=2, f_CM (exact DP, larger n than r103):** rho L/n = .519,.466,.454,.447,.444 (L=2, n=8..40); .447,.450,.451,.452 (L=3, n=9..27); .392,.398,.401,.403 (L=4, n=8..20); .358 (L=5, n=10). Flat/slowly varying in n at fixed L. rho L^2/n instead grows with L (1.04 -> 1.35 -> 1.6 -> 1.8 at the smallest n), so no sign of rho ~ n/L^2 collapse, but n/L^2 is only 1.2-10 here, so this does not decide r103's n/L vs n/L^2 question (that is r121). f_CM only; exact f is available for n<=10.

## 4. What remains
(Z_R) stays open for L >> (log n)^{1/4} (r92c). Any proof must handle non-real zeros: no real-stability/HL/Asano/GWS argument can, since f_1 (the easiest case) already has nonreal nearest zeros. Remaining live routes: Rouche vs f_CM with an analytic |f-f_CM| bound (r103), or avoid zeros (r120).

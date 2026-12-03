# r98: stability of the vertex part of f; what it does and does not give for (Z_R)

Script: `scripts/r98_stability.py` (`python -I`, all asserts pass, ~170 s). main.tex and other rounds untouched.
Labels: PROVED / NUMERICS / OPEN. (Z_R) itself remains OPEN for L >> (log n)^{1/4}.

## 0. Setting
CM model: f_CM(1+u) = sum_k u^k c_k^2 W_k, c_k = (N-2k-1)!!/(N-1)!!, N = nL, W_k = [u^k] g(u),
g(u) = sum_{S in K_n, Delta(S)<=L} u^{|S|} prod_v ((L)_{d_v})^2 (r92 6.6). W_k computed exactly by a vertex-by-vertex DP over
degree-class counts (asserted equal to brute force, (n,L) up to (6,3)).

## 1. Does Wagner / Borcea-Branden cover g?  YES for the vertex weights ((L)_d)^2 (proof modulo one cited theorem)
**Wrong test to avoid.** Edge-variable multiaffine (Rayleigh) stability is the wrong formulation: even the plain matching polynomial
in edge variables violates it (first version of my script failed its own Heilmann-Lieb control). The correct object is the vertex-variable
polynomial P(z) = sum_S (-1)^{|S|} prod_v w_{d_v} z_v^{L-d_v}; edge weight is -1, as in Heilmann-Lieb. Positive edge weights give no stability.

**Claim (PROVED modulo BP; NUMERICS for the rest).** P is real stable (nonvanishing for all Im z_v > 0) for w_d = ((L)_d)^2, all n, L.
Proof sketch. (a) prod_{u<v}(1 - x_u x_v) is stable (x_u x_v = 1 needs args summing to 0 mod 2pi, impossible in H x H).
(b) Apply, vertex by vertex, the diagonal operator x_v^d -> w_d x_v^d on degree <= n-1 in x_v. By the Borcea-Branden Polya-Schur
master theorem (multivariate version of the Craven-Csordas finite criterion) this preserves stability iff the symbol
K(t) = sum_{d<=L} C(n-1,d) w_d t^d is real-rooted with roots of one sign. This is exactly r92's key polynomial; r92 argued real-rootedness
via the multiplier {(L)_k} on degree <= L and Schur-Malo with (1+x)^{n-1}. I re-checked it numerically (n in {4,8,30,100}, L in {2,3,5,8}; all roots real negative)
but did NOT re-derive the Schur-Malo step, and I quote the BB theorem from memory, not from the paper. (c) Reversal x_v^d -> (-1)^d x_v^{L-d}
(x -> -1/x preserves H, real coefficients) turns x-degree into z^{L-d}; prod_v (-1)^{d_v} = 1, so the sign stays (-1)^{|S|}.
**NUMERICS (independent of the proof):** random lines t -> P(a+bt), a in R^n, b in R_+^n, 60 lines each, K_5: always real-rooted for
L=1 (HL control), L=2 w=(1,4,4) and (1,2,2), L=3 w=(1,9,36,36), (1,3,6,6), C(L,d)^2, w=1/d!. The control w=(1,1,1) at L=2 FAILS (max |Im z|/|z| = 0.51),
so the test has power; stability is a property of the weights, not automatic.
**Consequence (PROVED given the claim):** g(u) is real-rooted with all zeros negative (set z_v = t, then u = -1/t^2 ... ). NUMERICS: confirmed by exact roots for
L=2 (n<=32), L=3 (n<=32), L=4 (n<=24); all imaginary parts 0 to 1e-20.
No obstruction for L > 2; the obstruction one might expect (perfect-matching polynomial, w=(0,1), is not stable) concerns different weights.

## 2. Zero location of g, and what real-rootedness buys (PROVED + NUMERICS)
Since g is real-rooted with positive coefficients and W_0 = 1, zeros -rho_i satisfy sum rho_i^{-2} = W_1^2 - 2 W_2 (exact), so
**rho_min(g) >= (W_1^2 - 2W_2)^{-1/2}** (PROVED given section 1; script asserts it). Higher power sums p_{2j} would give better bounds.
NUMERICS (zeros times N^2, in units of n/L): rho_g L/n = .319,.278,.240,.222,.204,.194 (L=2, n=6..32), .254..0.165 (L=3), .219..0.156 (L=4);
the power-sum bound is .293..0.106 (L=2) and decreases like sqrt(n)/L. So g alone has only a slowly decaying radius; the radius n/L of f is NOT a
property of g. This honestly cuts the optimism of r92 6.6 ("g's zero at ~0.25-0.3 n/L"): that was n<=7.

## 3. The Beta-mixture step for c_k^2 (item 2): FAILS for L >= 2 (NUMERICS) and the c_k^2 tilt destroys real-rootedness
- f_CM has non-real zeros: nearest zero of f_CM at rho L/n = .447 (L=2, n=32), .452 (L=3, n=32), .404 (L=4, n=24), flat in n, and the
  nearest zero's arg is 2.57-2.8 for L=3,4 (not pi; for L=2 it drifts to pi). max |Im|/|z| over zeros ~ 1. Exact f at (6,2),(8,2),(6,3),(8,3):
  rho L/n = .446,.438,.500,.426 vs f_CM .508,.519,.442,.446 (agree to <=20%, asserted <25%).
- L=1 mixture (r92 6.4) needs M_k = k! c_k^2 W_k to be a Stieltjes moment sequence (f = E e_D(u Lambda)). Exact Hankel test on M_k:
  PD for L=1 (n=6,10) but **not PD (neither H0 nor H1)** for (n,L) = (8,2),(12,2),(20,2),(8,3),(12,3),(16,4). So no positive Lambda
  exists for L >= 2, and the L=1 mechanism (r92 2(c)) genuinely has no analogue. (Truncated sequences, degree D = nL/2; non-PD is a clean negative.)
- Hence real-rootedness cannot be inherited by f: f_CM and f are only "near" the negative axis. A power-sum / Newton argument for f is unavailable.
  Note the principle that WOULD work if f were real-rooted: zeros -rho_i, p_{2j} = sum rho_i^{-2j} = 2j|kappa_[2j]|/(2j)! hence rho_min >= p_{2j}^{-1/(2j)};
  with |kappa_[k]| <= k!(CL/n)^{k-1} this gives n/(CL) with j ~ log n. Not applicable, because f is not real-rooted.

## 4. Items 3-4 (Lemma K', perturbation): OPEN, nothing proved
Precise statement to prove: for S with Delta(S) <= L and |S| = k <= k0, p(S) = p_CM(S) (1 + rho(S)), p_CM(S) = prod_v (L)_{d_v} (N-2k-1)!!/(N-1)!!,
with rho(S) = sum over local clusters of S (O(L/n) each, summed over a connected cluster at most (CL/n)^{|T|-1}) and p(S) = 0 (so 1+rho = 0, Mayer factor -1)
on S with no L-edge-colouring extending to F (odd cycles at L=2). Not attempted: switching proof needs r62/r67c identities for forced edges.
Even given K', the perturbation step needs a zero-free argument for the NON-real-rooted f_CM (section 3), e.g. a sector bound on f_CM, which is itself open.

## 5. What is established / what remains
- PROVED (modulo a cited BB theorem + r92's key-polynomial real-rootedness): g is stable, real-rooted, and rho_min(g) >= (W_1^2-2W_2)^{-1/2}.
- NUMERICS: radius of f_CM and exact f is ~ .40-.45 n/L for L=2,3,4 (n up to 32), argument of the nearest zero 2.6-3.1, i.e. 0.05-0.5 rad off the axis.
- OPEN (the real content): zero-freeness of f_CM(1+u) = sum c_k^2 W_k u^k on |u| <= c n/L. Stability of g gives no mixture structure for c_k^2
  (Stieltjes fails). Candidate next step: since g = prod(1 + u a_i) has an explicit positive structure, write c_k^2 W_k = e_k(a) c_k^2 and try a
  Grace-Walsh-Szego/Asano contraction in the a_i (apply the sequence c_k^2 as a composition of two real operators x^k -> x^k/(b)_k-type, each of which maps
  the real-rooted g into a sector-bounded polynomial). I tested only that the multiplier {1/(b)_k} corresponds to a 1F1 symbol (Laguerre type), whose zeros are NOT all real for D ~ b; not
  pursued further.
- OPEN: Lemma K', perturbation, y>3 consequences. (Z_R) is NOT closed by r98.

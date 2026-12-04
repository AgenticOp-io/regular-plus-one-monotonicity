Outcome: PARTIAL. (M) is not proved and is not derivable from published results. This round pins down what (M) has to say, corrects the range r136 claimed from it, and finds a wall at n^{2/3} for the whole four-pairing/McKay method.

# r142: the cancellation (M) in Gao's error term

Script: `python -I v2/scripts/r142_cancel.py` (about 1 s, asserts, ends `DONE r142`).
Inputs: r2 (`r2_worker3_sharp.txt`: Prop seq-gao, Conjecture B, section-5 model), r114, r123, r130, r136, main.tex thm:growing-degree-factor / thm:growing-degree-gao.
Setting: m = L* = Theta(sqrt(d log n)), D = d + m, X = B u F1 u F2 (two m-factors sharing K edges), F a single m-factor.

## 1. "Cancellation of a smooth error" is not enough past n^{1/2} (exact model, script B)
r2 section 5 and r136 suggest that an unknown smooth second-order error cancels between X and 2F. Take the per-edge relative error of the subgraph chain to have a smooth part kappa * dtilde^2/n^2, where dtilde = D - hbar t is the remaining degree at chain time t. Summing over the chain of X and subtracting twice the chain of F, at the typical overlap abar = m^2/D:

    sum_X - 2 sum_F = kappa * ( -(3/2) m^2 D/n + 3 m^3/n + O(m^4/(Dn)) )      (exact, sympy)

The D^2 m/n part does cancel, as r2 said. What is left is (3/2) kappa m^2 D/n ~ kappa d^2 log n / n, and that goes to infinity once d >> (n/log n)^{1/2}. So in the window, a D^2/n^2 error term that is smooth but unknown leaves an unbounded shift in log E Z^2/(EZ)^2. For relvar -> 0 to hold there, the effective kappa must be **zero**, not just smooth. "Structured error cancels" therefore holds only up to d ~ n^{1/2}, and n^{4/7} needs an exact second-order statement.
The same model at third order (kappa_3 dtilde^3/n^3) gives a residue of -2 kappa_3 m^2 D^2/n^2: the D^3 m/n^2 part cancels, and what remains is o(1) for d = o(n^{2/3}).

Concrete case: Gao's product form (1-A)(1-B) and the exp form e^{-A-B} differ by (A^2+B^2)/2 ≈ dtilde^2/n^2 per edge, which is kappa = 1. Hyp gao6 cannot tell the two apart (both lie within its D^2/n^2 error). Yet if the product form were the truth, the ratio would gain e^{+(3/2) m^2 D/n} and (Z2) would **fail** for d >> (n/log n)^{1/2}. So which form is correct is exactly the question in the window.

## 2. Exact evidence: the exp form has no D^2/n^2 term (script A)
For disjoint edges e1, e2, P(e1, e2 in G(n,D)) is exact, because the number of disjoint edge pairs of a D-regular graph is deterministic: C(Dn/2,2) - n C(D,2). This gives the second chain step exactly, with H1 = {e1}, which is a new case beyond r2's stars and empty host. Here is log(exact / principal) in powers of 1/n:

| form | n^-1 | n^-2 | n^-3 |
|---|---|---|---|
| product (1-A)(1-B) (Hyp gao6) | 0 | D^2 - D + 1 | -D^2 + O(D) |
| exp e^{-A-B} (Conj B) | 0 | 1/2 | -29/3 + O(1/D) |

So the exp form is D-free through n^-3 at this step. That is stronger than Conjecture B's D^3/n^3 allowance, and it agrees with the empty host (1/(2n^2), exactly D-free) and the star family (r2 section 4b). All three exact data points say kappa = 0 in exp form. This is evidence. It does not prove anything about general H1: exact formulas are not available beyond 2 edges (the 3-matching count involves the triangle count).

## 3. What (M) must state exactly
(M) [= Conjecture B of r2, sharpened]. Under Hyp gao6, uniformly in H1 with max degree Delta <= 2m and |H1| <= mn,

    P(uv in G | H1 in G) = (dt_u dt_v / Mt) * exp(-A - B) * (1 + eta'),   |eta'| <= C ((1 + Delta^2)/n^2 + D^3/n^3).

Given (M), Prop seq-gao runs with eps_2 = 0, and rho_X - 2 rho_F = O(m^3/n + m D^3/n^2 + 1/(Dn)). No cancellation between X and 2F is used, and none is needed. Proving (M) requires redoing Gao's switching with the second-order terms kept, i.e. a new switching estimate. LW (r123), Isaev-McKay (r136) and interpolation (r136) are retired and cannot supply it. If the D^3/n^3 part of eta' is also a smooth function of dtilde (section 1, third order), its residue is m^2 D^2/n^2.

## 4. Correction to r136: (M) alone gives n^{1/2}, not n^{4/7}
r136 says "given (M) the existing proof goes through with L D^2/n replaced by L D^3/n^2". That is not right. thm:growing-degree-gao has two further budgets that bind first in the peel regime (script C, d = n^a, logs dropped):

| budget (as written in main.tex) | size at m = sqrt(d log n) | sup a |
|---|---|---|
| R-step, Hyp gao6 (proved) | m D^2/n | 2/5 |
| B-step McKay error, crude Delta(g) <= L | L^2 D/n | **1/2** |
| class-sum log-mgf, crude Var f(a) <= L^4 | L^4/n | **1/2** |
| R-step under (M) | m D^3/n^2 | 4/7 |
| R-step under (M) + smooth D^3/n^3 | m^2 D^2/n^2 | 2/3 |
| rho: Delta^2 e/n^2 term | m^3/n | 2/3 |
| F1, F2, F McKay errors | L^3/n | 2/3 |
| pairing-sum concentration | L^7 = o(D^2 n) | 2/3 |

Both crude bounds are far from tight, because typical overlaps are a_v ~ q = m^2/D ~ log n and not L. Under the hypergeometric overlap law, Var(a^2) is about 4.6 q^3, against the bound L^4 (ratio 7e-7 at D = 6400, script D). Fixing the class sums is routine: use Var_h f(a) = O(q^3) in place of L^4, which needs only L^6 = o(D^3 n). The B-step is not routine. One needs (T): **configurations with max_v a_v >> q + log n carry o(e^{Phi_0}) weight**. The uniform bound Phi <= Phi_0 + C'L^2 used outside the window is too weak for this, because Q(a_v >= A) ~ (eq/A)^A cannot beat e^{C' d log n} for A <= L. So (T) needs a local bound |Phi(a) - Phi(a')| <= C sum_v |a_v - a'_v| L/D (or similar). It has not been done.

## 5. Honest reachable range for (Z2) under mu_D
- **Proved:** d = o(n^{2/5}(log n)^{-1/5}) (Hyp gao6), d^3 = o(n) unconditionally, and linear d (thm:factor-moment).
- **Given (M):** d = o(n^{1/2}/log n) with the proof as written plus the routine class-sum fix. It is not more, because of the B-step.
- **Given (M) + (T):** d = o(n^{4/7}(log n)^{-1/7}).
- **Given (M) + (T) + a smooth D^3/n^3 part:** up to n^{2/3-o(1)}.
- **Wall n^{2/3}:** three independent budgets of the four-pairing/McKay method sit there: L^3/n (forbidden-edge McKay for F1, F2, F), L^7 = o(D^2 n) (pairing-sum concentration) and m^3/n (Delta^2/n^2 per edge of the R-step; X has degree 2m against m for F, so it does not cancel). No improvement of Gao's estimate alone passes n^{2/3}. The window n^{2/3} <~ d = o(n) needs a different method, namely a sparse MLLT (r136 route 3, a new theorem of the length of thm:mllt-sparse) or forbidden-edge enumeration at second order for the F-steps as well.

## Status
- Proved here: nothing new about G(n,D). Exact facts: the 2-matching table, and the smooth-error residues (3/2) kappa m^2 D/n and 2 kappa_3 m^2 D^2/n^2.
- Refuted: "cancellation of an unknown smooth second-order error suffices past n^{1/2}". Also refuted: r136's "(M) alone gives n^{4/7}".
- Missing: (M) (a second-order Gao switching estimate, exp form, kappa = 0) and (T) (a large-overlap truncation for the B-step). Beyond n^{2/3}, a new method.

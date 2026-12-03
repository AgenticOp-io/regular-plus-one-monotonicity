# r114: Conjecture residual-factor-sharp, m > 1

Script: `python -I v2/scripts/r114_residual_sharp.py` (about 1.5 s, ends `DONE r114`).
main.tex: new Hypothesis `hyp:gao6`, Lemma `lem:seq-smooth`, Proposition `prop:seq-gao`,
Theorem `thm:growing-degree-gao`, Remark `rem:growing-degree-gao-scope` (before Theorem
sharp-rate-short), and one sentence in the Status of `conj:residual-factor-sharp`. Compiles
(114 pages, no undefined references).

## Verdict: PARTIAL (a real range extension; the conjecture is not closed)

**Proved, conditional on Gao20 Thm 6 (which the conjecture itself assumes):**
Theorem growing-degree-gao. With L* = min(L, D-L) <= (1/2-c)D,

    L* D^2 = o(n)  and  (L*)^7 = o(D^2 n)   =>   E[Z^2]/(EZ)^2 = exp(sum_{k>=3} x^k/2k)(1+o(1)) -> 1.

The old hypothesis was D^3 = o(n). Since L* <= D, the new range contains the old one, and it is
strictly larger whenever L* = o(D). sup s with D = o(n^s):

| L*         | old (thm growing-degree-factor) | new |
|------------|------|------|
| O(1)       | 1/3  | 1/2  |
| D^{1/3}    | 1/3  | 3/7  |
| D^{1/2}    | 1/3  | 2/5  |
| D^{2/3}    | 1/3  | 3/8  |
| D          | 1/5  | 1/5  |

In the conjecture (m = L, delta = D): relvar -> 0 whenever the conjecture's own error term
delta^2 m/n -> 0, given m* <= (1/2-c)delta and m*^7 = o(delta^2 n) (automatic for m* <= delta^{2/3}).
This covers m = O(sqrt(delta)) on the whole conjectured range delta = o(n^{2/5}).

**Not proved:** the rate O(m^2/delta^3) (errors are only o(1)); the part with delta^2 m >~ n,
which needs delta >~ n^{1/3}; the band m ~ delta/2; nearly regular hosts.

## Where D^3 = o(n) entered, and what replaces it

The proof of Theorem growing-degree-factor used D^3 = o(n) in two places:

1. **McKay85 error O(D^3/n)** in P(S), in the R step (R simple, avoids X = B u F1 u F2) and in
   the R' step. **Fix:** an exact identity, checked by exhaustive enumeration (script section 1,
   7 cases, n <= 8, including non-regular X):

       P(R simple, avoids X | X) = P(S) * P(X in G(n,D)) * prod_{k<|X|}(Dn-1-2k) / prod_v (D)_{h_v}.

   P(S) appears once on top, once explicitly, and twice below in (*), so it cancels exactly and is
   never estimated. P(X in G(n,D)) is Proposition seq-gao, the sequential Gao20 Thm 6 product
   from round 2 (`v2/notes/r2_worker3_sharp.txt`, script `v2/scripts/residual/r2_worker3_sharp.py`,
   re-run here and it passes). It gives the same McKay exponent with error O(|X| D^2/n^2) =
   O(L D^2/n), uniformly in X. That proposition was proved in r2 but was not in main.tex; it is now,
   with the r2 proof copied verbatim.
2. **The window.** The old window was D standard deviations wide in K, because the outside was
   bounded by e^Phi <= 1 against e^{-D^2/4}. It needed x_e/p -> 0, i.e. D^3 = o(L^2 n). **Fix:** a
   bound on the outside that holds for every configuration. P_B P_1 P_2 <= 1; and
   log Pi_X = F(abar) + O(C(c) L^2), where F is an explicit quadratic with F' = -(2L-abar)/2, so
   |F(abar) - F(q)| <= L^2. Script section 2 checks this in exact arithmetic (worst ratio 0.013 of
   the bound). So Phi <= Phi0(centre) + C'L^2 everywhere. A window of width
   C0 (L + sqrt(log n)) sigma_K therefore suffices: G(x) >= G''(0)x^2/4 on |x| <= p/4 (section 4),
   and beyond that the Chernoff penalty is >= c n L^2/(64 D). The K-slope bound
   |n dPhi0/dK| <= 4D/L^2 (section 3, exact for D <= 300) makes Phi0 flat on the new window when
   D log n = o(n).

The other conditions (class sums L^4 = o(n), L^6 = o(D^3 n); pairing sums L^7 = o(D^2 n);
the B/F1/F2/F McKay errors L^2 D/n and L^3/n) need only K = (nq/2)(1+o(1)), which the new window
gives. Apart from L^7 = o(D^2 n), they all follow from L D^2 = o(n).

## The remaining barrier delta^2 m ~ n: intrinsic to the tool, not (as far as known) to the problem

The new error is the black-box Gao20 Thm 6 error, D^2/n^2 per edge, summed over |X| <= Ln edges.
r2 section 3 shows the per-edge error is attained at the empty host. So no bookkeeping inside
Hypothesis gao6 can beat it. The problem itself does not force it: X and 2F have almost the same
number of edges (|X| - 2|F| = -K), and a structured second-order error would cancel between them
(r2 section 5 model: down to O(D m^2/n + m^3/n)). Under r2's unproved Conjecture B (exponential
form of Thm 6) the R-step error would be O(L^3/n + L D^3/n^2), giving D = o(n^{2/3}) at bounded L.
This is conditional and is not in main.tex.

## Caveats

- Everything in Theorem growing-degree-factor that is not changed above is used as written,
  including the pairing-level local limit theorem and the exact slope formula for dPhi0/dK
  (r3_worker3_ell). These were not re-derived here.
- Prop seq-gao rests on r2's proof, its symbolic step-5 identity, and checks on 11 graphs. It has
  not been independently refereed.
- Hypothesis gao6 is the paper's reading of Gao20 Thm 6, where the constant depends on c alone.

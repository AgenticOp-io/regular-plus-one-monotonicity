# r178: conditions of thm:growing-degree-gao and r170 mid-window (2026-12-04)

## (1) thm:growing-degree-gao: PROVED (unconditional now)
- Identity of prop:seq-gao Step 5: already exact in r2_worker3_sharp.py (sympy cancel == 0; its mckay_E matches the
  paper's lambda, mu with 2M = sum g). New independent check `v2/scripts/r178_identity.py`: rebuilds the per-edge
  main terms, integrates exactly in t at 6 random rational (D,hbar,v2,s11), compares with
  -lam-lam^2-mu+(D^2-1)/4 + (1/2)log(D/(D-hbar)); asserts pass.
- Hypothesis gao6: Gao20 Thm 6 (arXiv:2012.01492v3, text extracted and read) states, for d, H1, H2 with M even, Delta^2=o(M),
  Delta(H1)<=d, |H2|=O(Delta), Mtilde=Theta(M), uv not in H1 u H2: P = (1+O(Delta^5 n/Mtilde^3)) (du dv/Mtilde)(1-A)(1-B)
  with exactly the A, phibar, W of the hypothesis. With d=D1, H2 empty, Mtilde>=cDn the error is O(c^-3 D^2/n^2).
  Uniformity of the constant over H1: follows from the theorem being a statement about sequences (diagonal argument, now in the proof).
  The only real difference was the quantitative range D<=eps0*n; the theorem needs D=o(n). Hypothesis replaced by
  Lemma (sequence form, D_n=o(n)) with proof; prop:seq-gao and thm:growing-degree-gao restated for D=o(n) sequences
  (the theorem is asymptotic, so nothing is lost). main.tex rebuilds: 123 pages, 0 errors, 0 undefined refs.
- Caveat: "O" read as uniform over sequences satisfying the hypotheses (the standard reading); not a quantitative-constants statement.

## (2) r170 mid-window failure: PARTIAL, nothing proved
The two inputs remain unchecked: (a) the specialised form of IM25 Thm 2.6 / Lemma 2.7 (complex g, product of intervals,
hat-Delta_t) against the source; (b) independent re-derivation of the Wick diagram weights and covariances
gamma_eq, gamma_share, gamma_dis (current scripts reproduce old numbers by construction). Not attempted this round.

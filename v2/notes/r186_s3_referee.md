# r186: referee of S3 growing degree (2026-12-05)

Scope: thm:growing-degree-factor (D^3=o(n)), lem:sequence-form (hyp:gao6, the diagonal argument), prop:seq-gao, thm:growing-degree-gao (D=o(n^{2/5})). Re-derived from main.tex; cited scripts re-run with `python -I`.

**Verdict: sound with fixes.** No gap breaks a proved claim. Three statements were fixed in main.tex, one remark was wrong.

## Checked and sound
- Sequence-form lemma: the contradiction argument (pick violating n_k, apply Gao20 Thm 6 to that sequence) is valid given that the O-constant depends only on c. Gao20 hypotheses (Delta^2=o(M), M~=Theta(M), uv not in H_1) were taken from main.tex and r178 notes; **not re-read at source in this round**.
- prop:seq-gao step 6 telescoping: log(a/(a-1)) = 1/2 log(a/(a-2)) + 1/2 log(1-(a-1)^{-2}) checked by hand; sum telescopes to 1/2 log(D/(D-hbar)); the 1/(c^2 Dn) remainder is correct.
- Hypotheses of prop:seq-gao for the R-steps: h_v <= 2L <= (1-2c)D; |X| <= Ln <= (1-2c)Dn/2; error e D^2/n^2 gives L D^2/n = o(1); Delta^2 e/n^2 <= 4L^3/n = o(1).
- Ranges: L^6 = o(D^3 n) follows from L^7=o(D^2 n) (divide by LD >= 1). Gao range table: bounded L* gives D=o(n^{1/2}); L*=O(sqrt D) gives D=o(n^{2/5}) (binding term L D^2 = o(n)). Matches r114 table.
- Constants: Phi_0(nq/2) - (D^2-1)/4 - 2E_0 = -x/2 - x^2/4; with sqrt((D-1)/(D-2)) = exp(sum x^k/(2k)) this gives the stated series. Confirmed by scripts/fixed_degree_factor/mckay_exponent.py (exit 0).
- Window: q = EE a = L^2/D, sigma^2 = L^2(D-L)^2/(D^2(D-1)); relative window width O((L+sqrt log n) sqrt(D/n)/L) in the Gao version, matching the text.
- Slope: n d_K Phi_0 = -D^3(D-2L)^2/(L^2(D-1)^2(D-2)(D-L)^2) (sympy, r3_worker3_ell.py, exit 0). Bound |.| <= 4/L^2 for D >= 4 by monotonicity of g(D)=D^3/((D-1)^2(D-2)), g(4)=32/9 (argument checked by hand). r114 check 3 exit 0.
- Gao-version Claim G(x) >= G''(0)x^2/4 for |x| <= kappa p: r114 check 4 exit 0 (ratio 1.74 on sample).
- BIM-range arithmetic: L^7/(D^2 n) = O(d^{31/18}(log n)^{59/18}/n), D^3 = O(d^{8/3}(log n)^{1/3}); d = o(n^{9/26}) suffices for both (sufficient, not sharp).
- r178_identity.py: PASS. r2_worker3_sharp.py: exit 0 (Thm 6 n^{-2} coefficient analysis).

## Findings and fixes (all applied in main.tex)
1. **Medium, fixed (factor window bound).** The proof wrote ell = O(1/n) and then bounded C_0 D sigma_K/n, which is O(L sqrt(D/n)), not O(sqrt(D/n)). The exact slope is O(1/(nL^2)), giving O(sqrt(D/n)/L + L^2 D/n) -> 0. Text corrected. Both terms still go to 0 since L^2 D <= D^3 = o(n).
2. **Medium, fixed (second derivative unsupported).** The text asserts |n^2 d_K^2 Phi_0| = O(1) citing r3_worker3_ell.py, but that script computes only the first derivative. New script `v2/scripts/r186_second_derivative.py` (python -I, asserts, exit 0) computes n^2 d_K^2 Phi_0 = 4 d_abar^2 Phi_0 and checks it on a grid (|value| <= 9.3 on the sample, -> -2 as D -> infinity at L=1). This is a sampled bound, not a closed-form proof; the paper now says so.
3. **Medium, fixed (remark wrong).** rem:growing-degree-gao-scope said m^7=o(delta^2 n) is "automatic for m <= delta^{2/3}". That needs delta^{8/3}=o(n), i.e. delta=o(n^{3/8}), which is smaller than the theorem's range n^{2/5}. Corrected to: holds for m=O(sqrt delta) once delta=o(n^{2/3}), and for m<=delta^{2/3} once delta=o(n^{3/8}).
4. **Low, fixed (wording).** lem:sequence-form now states that the diagonal argument uses only that Gao20's O-constant depends on c alone, and that the hypothesis list was not re-read at source here.

## Open / not done
- Gao20 Thm 6 was not re-opened at source in this round (r178 says it was). The A, B, phi-bar formula and the error exponent were not re-checked against the paper.
- prop:seq-gao step 5 (symbolic identity) was run only in its exit status (r2_worker3_sharp.py, exit 0); its section-1 output was not inspected line by line.
- Gao-version second-order term reuses the factor-version bound on d_K^2 Phi_0 (finding 2); no separate check.
- Not verified: the rate m^2/delta^3 (stated as not covered; correct).
- The BIM-range exponent 9/26 is sufficient, not sharp (3/8 is the D^3=o(n) limit).

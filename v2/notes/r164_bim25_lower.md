# r164: BIM25 (arXiv:2510.20765) lower half, Sec 3 conversion, Kim-Vu (2026-12-04)

Read from page images (pdftoppm, downloaded arXiv PDF): pp4-5 (Lemma 2.2), 15-16 (B1, B2), 41 (Thm 8.6), 45-53 (Sec 10). Kim-Vu: Combinatorica 20 (2000) 417-434, Main Theorem, p3 (MSR copy polycon.pdf).

## Kim-Vu (ref [19])
BIM25 Thm 8.6 matches the Main Theorem: P(|Y-EY| > 8^k sqrt(k!) (E^max E')^{1/2} a^k) = O(exp(-a+(k-1)log n)), k fixed, any a>1 (E'=max_{i>=1}E_i). Constant depends on k only; no eps. So Kim-Vu is eps-free; eps enters Lemma 8.1 only through the E_i computed there (r160: eps >~ n^{-min(0.01,2 sigma^2)}).

## Lower half (Sec 10)
- Lemma 2.2 (p5): 1/n<<1/C<<eta,eps<<1, d>=C log n, eps dn <= m <= dn/2, error (1+eta).
- Sec 10.2 (p46) applies it with its eps := eta, so cutoff m >= eta dn and error eta; sandwich parameter eps_sw >> eta, both ~ eps_sw/16 (need (1-2lambda)(1-2eta) >= 1-eps_sw/2).
- Lemma 10.2 (p47-49), d < n^0.99: Chernoff on d_{K\F'}(v) = (1+-eta/20) 2m/n, mean >= 2 eta d. Needs eta^2 * eta d >= K log n: **eta^3 d >= K log n**. T2 (p50) same. Intrinsic to the method (Gaussian fluctuation 1/sqrt(eta d) vs relative error eta). Case b) (n-1-d<n^0.99): matchings, threshold "C log n" is free, needs only eta^2 n >> log n (eps >= n^{-1/2+o(1)}). Case c): Lemma 8.2 + Chernoff on mean ~ m(n-d-1)^2/n^2, no constraint.
- Claim 10.4 / (62) (p51-53): exceptional-set term has 1/(eta*m*n^2) ~ poly small; no further eps floor.
- Lower half is eps-uniform for eps^3 d >= K log n, i.e. rate (log n/d)^{1/3}, matching GIM. Typo in source: p46 has N = floor(dn/2 - eta n); must be eta dn (Lemma 2.2 needs m >= eta dn). Our reading.

## Sec 3 conversion (upper half)
B2 (p16): E S <= 2 C0 mu dn + 4 C0 dn (10 n log n/(eps dn))^{1/8} <= R/2 = eps dn/16, R=floor(eps dn/8). Needs C0 (log n/(eps d))^{1/8} <~ eps, i.e. **eps^9 d >= K' log n** (C0 can be taken constant here; mu<<1/C0 only). r160 item 2 ("only eps d >= K log n") was wrong; main.tex line 244 repeated it. Fixed. B1 applies Thm 2.4 with m>=R, i.e. its eps' = eps/8, consistent with r160 for Thm 4.1.

## Verdict
- d < n^sigma: sandwich uniform in eps iff eps >= (K log n/d)^{1/9}, from the upper half (B2); lower half needs only exponent 1/3. By the proofs, not the statements; constants chosen after eps in all statements.
- d >= n^sigma: upper-side floor eps >~ n^{-min(0.01,2sigma^2)} (r160, Kim-Vu eps-free); lower half has no floor beyond eps^3 d >> log n, trivially true. So uniform for eps >= n^{-c}.
- Window exponent 1/9, error exponent 1/8 for upper; 1/3 lower. Rate-1/3 sandwich is NOT given by the source: the combined sandwich is 1/9 at best (Sec 3 B2).
- Open: Lemmas 6.x/7.1 (upper, d<n^sigma) still inferred (r153).

# r160: BIM25 (arXiv:2510.20765) eps-uniformity for d >= n^sigma (2026-12-04)

Read from page images this round: p18 (Thm 4.1, Claim 4.3, D1/D2; was unread in r153), pp42-43 (Claims 8.7, 8.8, Kim-Vu application). Recomputed below. r153/r155 not contradicted, one point sharpened.

## Verdict
1. **As printed: not uniform.** Lemma 8.1, Thm 6.1, Lemma 7.1, Sec 9.2 all choose C after eps, mu, C0. No explicit C(eps) is written anywhere.
2. **d < n^sigma:** Thm 4.1 / Claim 4.3 (p18) use only absolute numbers (1+-eta, 10 eta, 18 eta, eta*d>=C0, eta^2 delta>=C0 log n, l<=10 log n). No eps, no 1/C0<<eps. Together with r153 (floor never used) eps enters only via delta>=eps*d>=K log n. Uniform when eps*d>=K log n, error C0(log n/delta)^{1/8} (+ mu/log n term, only needed if delta>2d^8 log n). Still an inference for Lemmas 6.x (r153), not a written proof.
3. **d >= n^sigma (Lemma 8.1), explicit dependence (recomputed from pp42-43), k fixed with k>1/(2 sigma):**
   - (a) d<n^0.99: n/(n-d-1)<=1+eta/10 needs eta >= 10 n^-0.01 only. No eps.
   - (b) d>=n^0.99: n-d-1>=eps n/3 and the step "(n-d-1)/n +- 4n^-0.01 = (1+-eta/10)" need 12 n^-0.01/eps <= eta/10, i.e. **eps >= 120 n^-0.01/eta** = 120 n^-0.01 log n/(C0 mu).
   - (c) Kim-Vu: eta >= 2*8^k sqrt(k!) (4 sqrt(k/eps))^k log^2 n / sqrt(delta), delta>=n^sigma. Solved for eps: **eps >= 16k (2*8^k sqrt(k!))^{2/k} (log n)^{4/k} / (eta^{2/k} delta^{1/k})**. With k~1/sigma, delta^{1/k}>=n^{2 sigma^2}: eps may decay like n^{-2 sigma^2+o(1)} (eta fixed).
   - (d) d*eta>=C0*mu*C gives d>=~k log n/(C0 mu): C ~ k/mu, no eps. Failure probability exp(-log^2 n), no eps.
   So for d>=n^sigma Lemma 8.1 holds with eps -> 0 polynomially, floor eps >~ n^{-min(0.01, 2 sigma^2)+o(1)}. Caveat: my reading of the displayed inequalities; Kim-Vu (ref [19]) and Lemma 8.2/Claim 8.4-8.5 not opened.
4. **Union:** for the whole range d>=C log n, BIM25's upper-side inputs are uniform down to eps >= max(K log n/d, n^{-c}) by the proofs, not by the statements. The theorem still has to be re-proved with explicit constants to be citable; the rate (exponent 1/8) is unchanged, square-root loss (Claim 7.2) limits the rate, not uniformity.
5. Not covered: lower half (Sec 10, Lemma 10.2 "1/C<<eta,eps"), Sec 3 conversion (eta -> eps), Kim-Vu source. So the sandwich as a whole is not shown uniform.

## main.tex
Line 237 said uniformity is "not established as stated (lambda floor, square-root loss in Lemma 7.1)". Both reasons were wrong (floor is an artefact per r153; sqrt loss is about rate). Reworded: not stated; constants chosen after eps; our reading finds the dependence above; flagged as our extraction. Build: 0 errors, 0 undefined refs.

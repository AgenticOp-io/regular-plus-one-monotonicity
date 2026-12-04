# r150: referee of the v1 "rate-1/3 sandwich" (2026-12-04)

Claim under test: v1 thm:quant-third-global (v1/paper/main.tex l.1046, proof l.4651-4670): for d >= C3 log n and
eps >= C3 (log n/d)^{1/3} there is a coupling G(n,(1-eps)d/n) < G_d < G(n,(1+eps)d/n) a.a.s.; also the 1/9 (l.1003, proof l.2968-3020),
1/5 (l.4447) and poly-degree 1/3 (l.1032, proof l.3023-3056) variants.
Sources read: v1 main.tex at the cited lines; BIM25 arXiv:2510.20765v2 full text (pdftotext + page images of Thm 2.4, Sec 3.1, Thm 4.1,
Lemma 5.3) and statements of Lemma 5.1/5.2, Thm 6.1, Lemma 6.15, Lemma 7.1, Lemma 8.1, Sec 9.2. I did NOT read the proofs of Sec 6-8
(53 pages), so every claim "holds in BIM at parameter X" below that depends on those proofs is marked UNVERIFIED.

## Verdict (frank)
**The rate 1/3 is NOT established. It cannot be verified as written, and two concrete errors were found in its supporting lemmas.**
What survives is (i) the B2 budget arithmetic, (ii) a one-vertex path bound, (iii) the last-layer Bernstein step. What does not:
the two-vertex path theorems at "Chernoff scale" (the whole source of 1/3 versus BIM's 1/9) are sketches with a real gap, and
every step that says "BIM's constants are absolute" quietly assumes uniformity in eps -> 0 that BIM never states.
Treat 1/3 (and 1/9, 1/5) as a conjecture/plausible programme, not a theorem. BIM25 states Thm 1.1 for FIXED eps only (r147 agrees).

## Step-by-step

### S0. Architecture (BIM Sec 3). CORRECT as a reading.
Deletion process with step errors eta_i = C0 max{mu/log n, (n log n/m_i)^{1/8}}, m_i = C(n,2)-dn/2-i, R=floor(eps dn/8), event B2 =
{ e(G+_N)-e(H_N) <= R }, B2 follows from E S <= R/2 (Thm 2.5 with ratio 1, P(S>=R) <= exp(-R/8)).
BIM hierarchy: 1/n << 1/C << mu << 1/C0 << eps << 1 (Sec 3.1, p.11; Thm 2.4, p.7). eps FIXED.

### S1. B2 arithmetic. VERIFIED (re-derived by hand).
If the path-count error entering eta_m is C0 (n log n/m)^a, the sum is E S <= 2C0 mu dn + C0 dn * c_a (10 n log n/R)^a
(sum of (dn/2) eta_j / j over j >= R; the mu/log n floor gives sum 1/j ~ 2 log n, hence the 2C0 mu dn). With R = eps dn/8:
need C0 (log n/(eps d))^a <= eps/16, i.e. **eps >= C (log n/d)^{a/(1+a)}**. a=1/8 -> 1/9, a=1/4 -> 1/5, a=1/2 -> 1/3. All three v1 exponents are
the correct output of this inequality; prop:b2-excess is also correct (ratio 1 at eps=(log n/d)^{1/3}, (d/log n)^{1/4} at eps=(log n/d)^{1/2}).
So the whole question is whether path counts hold at error a=1/2, i.e. sqrt(n log n/m) = sqrt(2 log n/delta), where delta=2m/n.

### S2. Thm 4.1 hypotheses at eta_m = C0 sqrt(n log n/m). VERIFIED (arithmetic only).
Thm 4.1 needs eta d >= C0 and eta^2 delta >= C0 log n (p.17; note it is "eta d", not "d"). At m>=R: eta^2 delta = 2 C0^2 log n OK; eta d >= C0
iff eps d >> log n, true. Conclusion is first order (1+40 eta), so no compounding over the 10 log n path length. Counts must hold
at accuracy eta, so a SMALLER eta is the STRONGER requirement (relevant in S6).

### S3. "C0 <= 3" (v1 l.3002-3003). SLIP, patchable.
v1 sets mu=eps/100 and says C0 mu <= eps/32 "holds for C0 <= 3". But C0 must be a large constant (Thm 4.1 needs 1/C0 << 1, and
(1+40 eta) forces C0 >= 40 * (constant in the path error)). Fix: mu := eps/(100 C0). Then eta floor = eps/(100 log n), eta d >= C0 needs eps d >= 100 C0 log n: true.
The same appears for 1/5 and 1/3 proofs ("C0 mu = O(eps)" is fine; the explicit C0<=3 is only in the 1/9 proof).

### S4. Uniformity in eps and mu. UNVERIFIED, and it is the main structural gap for ALL of 1/9, 1/5, 1/3.
BIM prove Thm 2.4, Lemma 2.2, Lemma 5.3, Thm 6.1, Lemma 7.1, Lemma 8.1 with the quantifier hierarchy above ("n large depending on
C, mu, C0, eps"). v1 uses them with eps = C (log n/d)^{1/3} -> 0 and mu = eps/(100 C0) -> 0 polynomially (e.g. n^{-1/9} at d=n^{1/3}) and
declares the resulting constants "absolute". Nothing in BIM says the dependence on mu (through 1/C << mu: d >= C log n) or on eps (Lemma 2.2: d >= C log n, 1/C << eps)
is polynomially mild. The footnote on p.17 shows one place it is mild (eta d = C0 mu C: needs d >= log n/mu, consistent with eps d >> log n),
but the others (Kim-Vu in Sec 8, union bounds in Sec 6) were not checked. For the 1/9 route this is the ONLY gap if BIM Thm 2.4 is taken as a black box,
and it is a real one: Thm 2.4 as published does not give a vanishing eps.
Also: Thm 2.4 is stated for m >= eps dn (p.7), proved in Sec 9.2 for m >= eps dn/2 (text), and used down to m=R=eps dn/8 (Sec 3.5.4). BIM-internal constant mismatch,
harmless in spirit (proofs only use delta >= c eps d) but v1 inherits it unmentioned.

### S5. One-vertex path bound at Chernoff scale (v1 lem:one-vertex-chernoff, l.4478). CORRECT (given BIM Lemma 5.2/5.3 as quoted).
Checked against BIM p.20-21: G1 (Chernoff, relative C' sqrt(log n/delta)), G2 (relative 2/delta, needs d <= n^sigma AND m <= n^{1+sigma}), F1,F2,F3 of Lemma 5.2
(per-layer factor 1+lambda/log n, total (1+30 lambda)). 2/delta <= lambda/log n for delta >= C1 log n, as v1 says. Caveat: v1 states d <= n^sigma only; G2 also needs delta <= n^sigma.
Not a source of the rate (BIM only needed lambda = max{mu^2/log^2 n, (n log n/m)^{1/4}} for convenience here).

### S6. Two-vertex LOWER bound at Chernoff scale (v1 thm:path-lower-chernoff, l.4342). UNVERIFIED; proof is a sketch.
v1 "adapts Claim 6.4", asserts I1-I5 of BIM Sec 6 "hold at our lambda by the same proofs", and that the multiplicative per-layer errors give total (1 +- C_L lambda).
Concerns: (a) BIM's own error for this bound is (n log n/m)^{1/4} (Thm 6.1) and mu^2/log^2 n; I did not find where the 1/4 comes from in Sec 6, and v1 does not say which
estimate improves to 1/2; (b) accumulation: after ~log n layers, per-layer relative error lambda would give (1+lambda)^{log n}; BIM avoids this with per-layer error lambda/log n
(Lemma 5.2) and "sliding windows"; v1 collapses the product to a single (1 +- C_L lambda) without showing the layer errors are geometrically decreasing (they are for
|U| >= S_A by lem:crude-exp, error ~ n^{-1/2}, but Phase A (small sets) carries BIM's original error); (c) the Phase-B "downsample" step is asserted. I cannot confirm or refute.

### S7. Thm U (v1 thm:U, l.4421, exponent 1/4). UNVERIFIED; the "proof" is three lines.
"Run the truncation argument of Lemma 7.1 with lambda in place of the lower-bound error; it forces eta = Omega(sqrt(lambda))." sqrt of a Chernoff-scale lambda is indeed (log n/delta)^{1/4}, so the exponent
bookkeeping is consistent, but Claims 7.2-7.3 were not re-run. Depends on S6.

### S8. Two-vertex UPPER bound at Chernoff scale (v1 thm:path-upper-chernoff, l.4496-4600). FAILS AS WRITTEN; two concrete errors.
Verified correct: conditional on (M,K) the last-layer sum Y_clean has mean <= (1+C lambda) mu, variance <= mu^2/(d delta) (using max M <= (1+eta) mu' and
S <= (1+30 lambda_1)(d delta)^{l-1}), jump <= mu/(d delta); Bernstein exponent lambda^2 d delta = C^2 d log n. Conditioning on the M-measurable events is legitimate.
Errors:
 1. **First-visit decomposition does not cover all j.** The dirty sum runs j=1..l-1, but the continuation bound by Thm U needs l-j >= J_0 = ceil(log n/2).
    v1 writes "since l-j >= J_0 for l >= J_0+1 and j <= l-J_0", silently dropping j in (l-J_0, l-1]. For those j the continuation z' -> y has length < log n and the only
    available bound is the one-vertex count (d delta)^{l-j}(1+..) without the 1/n factor: contribution ~ (d+1) J_0 mu, not o(lambda) mu. Off by a factor ~ n/(d log n). Needs a genuine short-length two-vertex upper bound (BIM has none; it uses l >= 100 l_0 and a different truncation).
 2. **Short j < J_0: "Bernstein still yields relative error O(lambda)" is false by the paper's own numbers.** Jump ~ (d delta)^{j-1}, mean ~ d (d delta)^j/n, t = lambda * mean, so t^2/(jump*t) = lambda d^2 delta/n << 1 for d <= n^sigma: no concentration. Moreover the mean is << 1 for small j, so a relative-error statement about an integer is meaningless. A correct statement is an absolute additive bound ("<= C(mean + log n)"), which would suffice (contribution mu_{l-j} log n << lambda mu) but only when l-j is large, i.e. it again needs item 1.
Both gaps look repairable in principle, but not by anything written in v1.

### S9. Poly-degree theorem via BIM Lemma 8.1 (v1 l.3033-3055 and intro l.127). NOT JUSTIFIED (wrong direction).
v1: "Lemma 8.1 gives eta = C0 mu/log n whenever delta >= n^{sigma'}; the same Kim-Vu argument permits any larger error; take eta_m = C0 max{mu/log n, sqrt(n log n/m)}."
But Thm 4.1 needs accuracy eta_m -> 0 polynomially (S2): the requirement is count error <= eta_m, so a LARGER allowed eta is irrelevant; what is needed is a SMALLER error than Lemma 8.1's fixed-mu C0 mu/log n.
That is S4 again with mu = eps/(100 C0) ~ n^{-c}. Kim-Vu (Thm 8.6) typically costs log^{O(k)} n with k >= 1/kappa path-halves, so at the sharp rate one should expect (polylog n/d)^{1/3}, not (log n/d)^{1/3}. Not checked in Sec 8.
The intro claim (l.127) "for d >= n^sigma the same rate 1/3 was already available from Lemma 8.1" is therefore unsupported. Also sigma/kappa compatibility (path theorems need d,delta <= n^sigma; Lemma 8.1 needs delta >= n^kappa; with delta_R >= d^{2/3} one needs sigma >= 3 kappa/2) is not stated.

### S10. Lower sandwich "unchanged" (Lemma 2.2 at same eps). PLAUSIBLE, UNVERIFIED.
Lemma 2.2 needs the degrees of K\F to be (1 +- eps/100) delta, delta=2m/n >= 2 eps d, so eps^2 delta >= C log n, i.e. again eps^3 d >= C log n: same 1/3, so no contradiction. But again fixed-eps statement, and d>=C log n with C=C(eps).

### S11. Optimality claim (v1 l.1041, 3053-3055, 4659). OVERSTATED.
"eps = Omega((log n/d)^{1/3}) is forced" holds only inside this bookkeeping: B2 needs eta <= O(eps) and Thm 4.1 (a sufficient hypothesis, not a necessary one) needs eta^2 delta >= C0 log n.
It is a limit of the proof technique as parameterised, not an obstruction. BIM make no such claim. The true floor is the Chernoff floor sqrt(log n/d) (prop:chernoff).

## What survives, with parameter ranges
- Exponent calculus: path error exponent a  =>  eps >= C (log n/d)^{a/(1+a)} (S1, S2). Correct.
- IF BIM Thm 2.4 (and Lemma 2.2) held with absolute constants uniformly for eps >= C (log n/d)^{1/9}, THEN rate 1/9 follows for all d >= C log n (with mu = eps/(100 C0), not C0<=3). This is the only conditional that is close to a proof; the hypothesis is not in BIM.
- One-vertex Chernoff-scale path bound for d, delta <= n^sigma (S5).
- Last-layer Bernstein for two-vertex upper counts given a pointwise bound (S8, verified part).
- NOT surviving: 1/5, 1/3 (need S6-S8; S8 has two errors), poly-degree 1/3 via Lemma 8.1 (S9), "optimal" (S11).
- Practical range even if it all held: eps = C3 (log n/d)^{1/3} < 1 needs d >= C3^3 log n; at d ~ C log n, C a modest constant, it is BIM's fixed-eps theorem, nothing new.

## Consequence for the repo
Anything in v1/v2 that quotes "G ⊂ G*_0, eps_0 = C3 (log n/d)^{1/3}" (thm:window, config-split inputs, v2 intro, main.tex l.277, 8769) should be re-labelled
conditional on an explicit hypothesis "(BIM-rate): BIM25 Thm 2.4 / Lemma 2.2 / path counts hold at the Chernoff-scale error uniformly in eps". r143-r148 already found config-split does not reach Q, so this lowers v2's headline risk only if
no theorem depends on G*_0; I did not re-trace that. Suggested wording for the abstract of v1: the rates 1/9, 1/5, 1/3 are "expected consequences of BIM25's method", not theorems.

## Not checked
BIM Sec 6-8 proofs (where 1/4 and 1/8 originate, Kim-Vu dependence on k, mu); v1 Thm path-lower-chernoff Phase A-C in detail; v1 sec:beyond lines 2854-2960 (other corollaries); whether BIM v1/v3 or citing papers state a rate; Claim 3.2 i-iii of BIM (copied as correct).

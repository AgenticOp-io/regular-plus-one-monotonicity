# r151: is BIM25 (arXiv:2510.20765) uniform as eps -> 0? (2026-12-04)

Source: arXiv PDF via pdftotext. Read in full: Thm 6.1, Lemma 6.3 (statement), proof of Thm 6.1 (6.5), Lemmas 6.7/6.9/6.12/6.13/6.14/6.15
(statements; 6.14 and 6.15 proofs), Lemma 7.1 and its proof, Lemma 5.3 (statement + G1 proof), Lemma 8.1 statement.
NOT read: proofs of Lemma 6.3/Claim 6.4, 6.7, 6.9, 6.12, 6.13 (switching arguments), Section 8 (Kim-Vu) proofs, Sec 9.2.
Text extraction mangles symbols (eps/mu/lambda/inequalities lost), so exact hypotheses below are partly reconstructed
from context; every item marked [UNVERIFIED] needs a check against the PDF page images.

## Findings
1. **Quantifier order.** Thm 6.1, Lemma 7.1, Lemma 5.3 all open "1/n << 1/C << 1/C0 << eps, mu << 1" (resp. "1/C << eps"). C and C0 are
   chosen after eps, mu and n large after C: the constants are NOT absolute. Nothing in sections 5-8 states how C depends on eps, mu.
   Verified by reading, not by inference.
2. **Hard floor on lambda (concrete obstruction).** Lemmas 6.3, 6.12, 6.13, 6.15 assume log^{-3} n <= lambda <= 1; Lemmas 6.7/6.9 assume
   log^{-4} n <= lambda <= 1 (used with lambda/log n). Thm 6.1 sets lambda = max{mu^2/log^2 n, (n log n/m)^{1/4}}, so the lemmas
   apply only because one of the two terms is >= log^{-3} n. With mu fixed, mu^2/log^2 n >= log^{-3} n needs mu >= log^{-1/2} n.
   Hence **mu cannot go to 0 faster than (log n)^{-1/2} using the lemmas as stated** (and d large makes the 1/4-term fall below the floor).
   v1's choice mu = eps/(100 C0) ~ n^{-c} violates this. Either the floor is an artefact of the proofs (can't tell: switching proofs unread) or a real limit.
3. **Source of the 1/4 and 1/8.** 1/4 = lambda in Thm 6.1: I1 (Lemma 5.3 G1, Chernoff) needs lambda/log n >= C sqrt(log n/delta) which is
   weaker than the stated lambda, so I1 is NOT the bottleneck; the proof of Thm 6.1 checks I1, I2, I6 each with room (displayed
   inequalities (n log n/m)^{3/4} etc.). I6 (Lemma 6.15, Chernoff on large set pairs) needs lambda^2 mu delta >= C log n-type condition
   [UNVERIFIED reconstruction]; I3/I4 use Cor 6.11/Lemmas 6.12-6.13 with lambda/log n. I could not find in the written proof of 6.1
   a step that forces exponent 1/4; it looks like a convenient choice (the proof displays slack: (log n/delta)^{1/4}/log n etc.). So a Chernoff-scale
   lambda ~ sqrt(log n/delta) is plausibly attainable for I1, I2, I6 but I3-I5 depend on unread switching lemmas.
4. **Lemma 7.1 (upper bound), eta = C0 max{mu/log n, (n log n/m)^{1/8}}.** The proof is a sprinkling/induction: Claim 7.2 builds Z with
   |Z| <= lambda' d^... using Thm 6.1 at the small parameter lambda'=(eta/C0)^2 (so 1/8 = square root of 1/4: eta = sqrt(lambda_6.1)^... i.e. (1/4)/2).
   Explicit loss: **upper error = sqrt(lower error)** (the "(eta/C0)^2" in Claim 7.2, confirmed in text). The |B| bound there uses
   2 C0 lambda' + 2d^2/n <= eta-ish. So an improved lower-bound error lambda gives upper error ~ sqrt(lambda), i.e. 1/8 -> 1/4 if lambda -> (log n/delta)^{1/2}.
   Consistent with r150's v1 Thm U exponent 1/4. Also Claim 7.2 needs eta/C0 (log n/delta)^{1/8} <= ... and a Chernoff on |Z|: needs eta*delta/ log n large.
5. **Lemma 8.1 (delta >= n^kappa).** Error C0 mu/log n with k in 1/k << ..., Kim-Vu; dependence on k and mu untouched. Not read. r150's S9 stands.

## Verdict
- Does BIM Thm 2.4 hold with absolute constants as eps -> 0? **Not as stated, and not provable from the statements:** constants depend on eps, mu
  (finding 1) and the lemma hypotheses impose lambda >= log^{-3} n (finding 2), i.e. mu >= log^{-1/2} n.
- What the uniform version would give. Using the exponent calculus of r150 S1 (error exponent a => eps >= C(log n/d)^{a/(1+a)}):
  a=1/8 -> 1/9 (BIM's own error, if constants were uniform); a=1/4 -> 1/5 (needs lambda 1/4->1/2, plausible per finding 3 but unproven);
  a=1/2 -> 1/3 (needs the upper bound with error sqrt(log n/delta); by finding 4 the Claim-7.2 mechanism only gives sqrt of the lower error,
  so a=1/2 upper would need lower error exponent 1 -- beyond Chernoff, i.e. not available). **So 1/3 is not reachable by this mechanism; 1/5 is the ceiling
  if lower error -> sqrt and Claim 7.2 is unchanged.** (Reasoning from the text of Claim 7.2; not tested.)
- In addition, the floor in finding 2 caps what the unmodified lemmas give at eps >~ C0 mu ~ log^{-1/2} n when d >= polylog n, regardless of exponent.
- Even with those fixed, d >= C(eps) log n with C(eps) unknown: at d ~ C log n only fixed eps.

## Not verified / next
Proofs of Cor 6.11, Lemma 6.12/6.13 (need to see whether lambda >= log^{-3} n is used or just stated), Sec 8 dependence on k, mu; whether the
Claim 7.2 loss of a square root is intrinsic. If an agent has the page images, check finding 2 first (cheapest to confirm/refute).

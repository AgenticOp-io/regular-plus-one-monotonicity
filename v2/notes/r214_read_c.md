# r214 read C: main.tex lines 5855-8600 (as of bd27cbe)

Full read, adversarial. Spot re-derived: prop:host-count-second ratio and edge-product identity; Janson tail (lem:wedge-tail); lem:factor-one-dim normalisation; lem:factor-rate G'(x), G''(0), psi'' Var h; thm:fixed-degree-factor transfer matrix; prop:mode-phi at delta=3; prop:overlap-not-weight example; thm:growing-degree-factor outside-window exponent; slope bound g(D); prop:seq-gao step 6 telescoping; prop:host-trace limit (sympy, exact: difference 0); spectral/resolvent constants; six-vertex counts. All consistent unless listed below.

## Fixed in place (small)
- ~6228 rem:signed-typical: "factor moment past sqrt n stays open" -> now points to thm:factor-moment / thm:factor-moment-sparse.
- ~6943 after thm:linear-below-sqrt: "mid-window rate not established (Prop mid-window-residue)" -> it is a Theorem now, weight -2 residue = 0, rate conditional on error control.
- lem:mckay-exponent proof: list of E0 pieces omitted lambda(g')^2; now lambda(g')+lambda(g')^2=((D-L)^2-1)/4 (sum (D^2-2)/4 was right).
- Narration cut: "text read in round r178" (lem:hyp:gao6 proof), "(round r142)", four "Wolfram returned no result pod/series" phrases.
- thm:growing-degree-gao / rem:growing-degree-gao-scope: "(under Lemma hyp:gao6; unconditional range D^3=o(n))" reworded: lemma is Gao20 Thm 6 (published), range via McKay alone is D^3=o(n).
- Build: 136 pages, 0 errors, 0 undefined/multiply-defined refs.

## Open issues (not fixed)
HIGH
1. thm:sharp-rate-short (l.~7988): proof is an assertion. It lists error sizes (i)-(iv) and checks only the arithmetic (sharp_rate.py). The proof of thm:growing-degree-factor gives only 1+o(1): the pairing-sum step uses omega->infinity sub-Gaussian slack, no rate; the K-linear term is O(sqrt(D/n)/L), which is NOT o(delta^-3) under the budget (needs odd-term cancellation, not argued); the LLT error and window terms are not in the budget. Labelled Theorem; should be Proposition/conditional or get a real error analysis.
2. Same theorem: statement allows all 1<=m<=delta, but the cited proof needs min(m,delta-m)<=(1/2-c)delta (the m~delta/2 band is excluded in rem:growing-degree-gao-scope). "m=o(delta^{3/2})" is vacuous since m<=delta (it comes from the conjectured envelope in sharp_rate.py). The claimed binding switch "(i) below m=o(sqrt delta)" is wrong: m^4 delta^3 <= delta^6 iff m<=delta^{3/4}.
3. thm:half-below-sqrt and thm:linear-below-sqrt: the K>2L^2 (resp. >kappa L^2) tail is bounded using the Gao20 Thm 6 probability bound times z^K, but the extension-ratio formula (Taylor in k) is valid only for k<=kappa L^2. No bound on the extension ratio for larger k is given (needs a global convexity/monotonicity bound on f(2s-k)+f(0)-2f(s), or an a-priori N(F1 cup F2) bound). Also the "by 1 afterwards" step needs sum over k up to s handled explicitly.
MEDIUM
4. prop:signed-matching-host (~6158) and prop:triple-mass-order (~6232): labelled proved for general (L,n,t) but the O(.) claims and the -L^3/n^3 coefficient rest on exact rational values at L in {4,10}, (L,n)=(5,400),(5,1600) and a CAS fit; no derivation. (n*(...) values scale 1/n as claimed, but two points at one L.) Mark as computer-assisted / numerical, or give the series derivation.
5. lem:contain-short: the 1/n coefficient of the principal term is justified by "numeric check recorded in the ledger shows n times the difference stays bounded". Rests on numerics; the theorem thm:half/linear-below-sqrt depend on it (via lem:stub-wedge).
6. prop:indep-rv-closed, prop:untilted-tilt, prop:tilt-gap: honest about being model/untilted statements, but they are only negative remarks (no usable bound); 'was checked' identities are one-line algebra. Could be condensed into one remark.
7. lem:wedge-tail: step P(A_j|A_i cap R)<=P(A_j|A_i) is justified by a muddled "extra absence" argument; correct justification is Harris/FKG (R decreasing, A_j increasing, product measure). True, but proof text should cite Harris.
8. lem:stub-wedge tail: P(K=m+u)<=C/sqrt(m) exp(-u^2/(3m)) via ratio products and a central-mass claim ("constant fraction") is sketched; the Riemann-sum comparison for sum log(k/m) vs the integral is not stated. Fine in substance.
9. prop:origin-linear and thm:linear-below-sqrt: the 1/n coefficient identities are CAS (exact polynomial = 0), correct; the order-1/n^2 remainder is "recorded in the ledger" (density 1/3). Narration of ledger; low-medium.
10. thm:growing-degree-factor: final range statement "d=o(n^{9/26}(log n)^{-1/26})" is sufficient but not tight (D^3=o(n) gives d=o(n^{3/8})(log n)^{-1/8}); L^7/(D^2 n)=o(1) gives d=o(n^{18/31}). Harmless, but the 9/26 looks like a stale constant.
11. thm:growing-degree-factor "Class sums" paragraph: the tilted-measure + LLT argument for E_Q[e^{Phi_cl-Phi_0}|K]=1+o(1) is asserted at sketch level; "Dependence on K" uses an exact slope from r3_worker3_ell.py (script, not derived in text). The text says l=O(1/n); the formula gives O(1/(n L^2)), which is what makes the O(sqrt(D/n)) bound work.
12. prop:host-trace: the quantity "-K/(n-1)+L^2/(2n)" is never defined in the statement (it is (tr C_U - 2 tr C_F)/2 at degree 1 of -1/2 log det(I-C)); the formula (2L^2-2k(1+4L)+Sigma)/4 verified exactly (sympy). The proposition only shows that two terms are too small; its use is as a negative remark.
LOW
13. rem:eight-factors, rem:cycle-prediction: small-sample MC (40 / 25 graphs, relative variances ~1e-3) and n=8 exact counts presented as evidence; label is "Remark", fine, but "the counts say that the term is cancelled" over-reads 40-sample variances.
14. lem:factor-rate p=1/2 case: "Hoeffding strict for t!=0" asserted, not proved; D<=80 minimum (0.049) is numeric and unused in the proof.
15. rem:fixed-degree-sharp: "the remaining gap is passage from pairing to simple graph... relative error o(delta^-3)" reads as open although thm:growing-degree-factor carries it at o(1) (rate still not tracked); wording is stale next to thm:sharp-rate-short.
16. l.~8167-8170: "The deletion of length o(n^{1/3}) remains Theorem third-step-recorded" is awkward and redundant (recorded v1 theorem, subsumed by thm:deletion-below-sqrt and thm:long-step); thm:deletion-below-sqrt is redundant with thm:long-step now (L^2=o(n) case).
17. rem:spectral-not-moment: "thm:long-from-flat needs flat counts... remains open on the balanced range" - unclear after thm:factor-moment (n^{1/2}=o(L)) and thm:linear-below-sqrt; "balanced range" undefined. Also "Theorem~\ref{conj:factor-moment}" alias label (resolves, name is a conj: alias).
18. Lemma label lem hyp:gao6 keeps the old "hyp:" name though it is now a lemma; harmless.
19. Section "What v1.0 already forbids" and sec:ceiling/sec:spectral-det/six-vertex: negative-result sections feed no theorem (entropy ceiling, small-set expansion lemma, spectral det, six-vertex) - candidates to move to an appendix or cut. rem:ceiling-gaussian is not used.
20. prop:intersection-var: the "checked" series step is the only support for the O(L^3/n) in Var K; fine (v1 pairwise mass).

## Rates
No occurrence of the sandwich rate 1/3 or 1/9 in this range; rate 1/6 (n^{1/6}) and 2/5 refer to factor-moment ranges, consistent with the rest. No dangling refs.
Counts: HIGH 3, MEDIUM 9, LOW 8 (20 items); 7 in-place fixes.

## Closed afterwards (r214d)
- #1/#2: thm:sharp-rate-short -> Proposition, explicitly conditional on error budget; m-band restriction added; vacuous m=o(delta^{3/2}) removed; switch point corrected to delta^{3/4}. (Real error analysis still not done.)
- #4: prop:signed-matching-host, prop:triple-mass-order labelled computer-assisted.
- #7: lem:wedge-tail now cites Harris/FKG.
- #10: NOT stale: 9/26 follows from sandwich rate 1/9 (see Correction r164); left.
- Still open: #3 (tail beyond kappa L^2), #5, #6, #8, #9, #11-#20 (proof work / restructuring).

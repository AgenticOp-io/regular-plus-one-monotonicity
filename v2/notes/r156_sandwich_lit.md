# r156: literature survey, sandwiching G_d / peel lower graph with an explicit rate (2026-12-04)

Method: web search + fetched abs/HTML pages (arXiv HTML renderings; PDFs were not decodable). Everything is from the first ~40k characters
of each paper (intro + main theorem statements); NO proofs read. Theorem statements below are paraphrased, not verbatim (quote limit).
Related: r147 (citations), r148 (prior art), r150 (rate referee), r151 (BIM uniformity).

## Table (rate = how eps in p = (1±eps)d/n is allowed to shrink)
| Source | Statement | Hypotheses / d range | Rate | Could it replace 1/9, 1/5, 1/3? |
|---|---|---|---|---|
| Gao-Isaev-McKay (GIM), arXiv:2011.09449 v5 (14 May 2025), Thm 2.2 (bottom side, technical) | p_* = (1+O(xi))d/n (sign as in paper), P(G_* not<= G) <= e^{-omega(log n)} | near-regular d, d=o(n), xi=o(1), rng(d) <= xi d, xi n >= d >> xi^{-3} log n | **xi >> (log n/d)^{1/3}** (explicit, derived by me from the hypothesis; paper states no rate in words) | **LOWER half only: yes, 1/3 is published** (GIM Thm 2.2; also the 1906.02886 v5 Thm 4.1 per a summary [UNVERIFIED]). Supports r150 S10 (lower sandwich at 1/3) with a real citation instead of BIM Lemma 2.2. Top half: no. |
| GIM 2011.09449 v5, Thm 1.2 / 1.6 | full two-sided sandwich, perfect containment, P=1-o(1) | min{d,n-d} >> log^4 n (Thm 1.6: near-regular, rng << min/log n) | o(1), no rate | No rate. Gives only eps=o(1) for d >> log^4 n (fixed-eps-like, non-quantified). |
| GIM 1906.02886 v5 (PTRF dense version), Thm 1.5 | coupling G(n,p1)<=G<=G(n,p2) | (c) Delta=Omega(n): p=(1±o(1))Delta/n; (d) rng=O(Delta/log n): Delta >> n/sqrt(log n); (b) log n<<Delta=o(n): p2 >> (Delta/n)(log n/log Delta) log(n/Delta) | none explicit | No. Dense only for two-sided tight; sparse top side is off by a log factor. |
| Kim-Vu 2004 (cited via GIM/Gao abstracts) | sandwich with a defect | log n << d << n^{1/3}/log^2 n | o(1), defect on top | No (original paper NOT read). |
| Dudek-Frieze-Rucinski-Silekis (DFRS) | G(n,p1) <= G_d (lower side) | d = o(n) | not read | Lower half only; rate unknown (NOT read). |
| Gao-Isaev-Perez-Gimenez, arXiv:2510.21472 v1 (24 Oct 2025), Thm 1.5(a-d) | (a) Kim-Vu for d=n-O(log^4 n); (b) d>>log n, d=O(log^4 n): p_*=(1-o(1))d/n, **p^*=(8+o(1))d/n**; (c,d) d=o(log n): only upper G(n,C log n/n) | as stated | no rate; top side off by constant 8 at d<=log^4 n | No (and top side not tight). Shows the BIM-free state of the art below log^4 n. |
| same, Thm 1.7, 1.8, 1.11, 1.12 | G(n,d) <= M^union_{tau(d)}, tau=(2+o(1))d; P*(n,d) <= M_tau^+; Thm 1.12: G(n,d) <= G[P*(n,d+1)] with failure O(sqrt(log d)/d^{1.5}); Thm 1.10 coupling P*(n,d)+M_2^+ ~ P*(n,d+1) with failure O(sqrt(log d)/d^{1.5}) | n even, d = o(n^{1/7}/log n) | **explicit failure probabilities** O(sqrt(log d)/d^{1.5}), O(log d/d) (Thm 1.9) | Different object (config/matching models, small d) -- not a binomial sandwich. Relevant to config-split / regular increment (r145 item 4), not to eps-rate. |
| BIM25, arXiv:2510.20765 | Thm 1.1: sandwich every d >= C(eps) log n | eps FIXED | none; error (n log n/m)^{1/8} internal | Already analysed r150/r151: not uniform as eps->0. |
| Gao21 (Kim-Vu for d=omega(log^7 n) is how the abs page of 2011.09449 v1-v3 is cited elsewhere) | superseded by GIM v5 log^4 n | | | v1-v4 text NOT read; I could not confirm where "log^7" is in the arXiv versions. r147's "Gao21 Thm 8/14" citations rest on r147, not this note. |
| Sah-Sawhney-Simkin | searched: only "Threshold for Steiner triple systems" (arXiv:2204.03964), no sandwich/random-regular content | | | Irrelevant; I found nothing. |

## Conclusions
1. **No source gives a rate for the TOP (upper) half.** GIM and BIM give o(1) (no rate); GIPG 2510.21472 gives p^*=8d/n for d<=log^4 n. So the unverified 1/9, 1/5, 1/3 of v1 are not replaceable on the upper side by anything I found. r150/r151 verdict stands.
2. **The LOWER half at rate (log n/d)^{1/3} IS in the literature**: GIM Thm 2.2 (v5 of 2011.09449), hypothesis xi n >= d >> xi^{-3} log n, failure e^{-omega(log n)}, d = o(n), near-regular allowed. Action: cite it for the lower sandwich in place of BIM Lemma 2.2 (r150 S10). Verify the statement/sign convention in the PDF before use; proofs unread; Thm 2.2 is stated for d=o(n) with unspecified lower d (need d >> log n; at xi<1 forces d >> log n).
3. Nothing found closes the gap that matters (upper half with eps->0 quantitatively). A genuine rate would have to come from a re-proof of GIM Thm 2.6/2.14 (top side) or of BIM with tracked eps-dependence; GIM's Thm 2.6/2.14 statements were NOT read (only summarised by a model), start there next: if GIM's top-side theorem carries an explicit xi like Thm 2.2, it may give a rate-1/3 top half for d>>log^4 n.
4. Possibly useful for v1's peel/poly-degree range: GIM Thm 1.6 near-regular (rng(d) << d/log n) at d>>log^4 n gives sandwiching of the lower graph in the peel, qualitatively (no rate).

## Not read / uncertain
Kim-Vu 2004, DFRS, Gao21 arXiv text, GIM proofs, GIM Thm 2.6/2.14/4.1, GIPG sections 3+ (last ~12k chars unread), BIM v3. Citing papers after Oct 2025 not searched; Behague-Ilkovic-Montgomery is BIM25.
Sources: arxiv.org/abs/2011.09449, arxiv.org/abs/1906.02886, arxiv.org/abs/2510.21472, arxiv.org/abs/2510.20765, arxiv.org/abs/2204.03964.

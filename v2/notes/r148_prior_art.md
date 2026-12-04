# r148: prior art for the headline results (audit, 2026-12-04)

Sources read (arXiv abstract + introduction, via web fetch; not the full proofs):
BIM25 arXiv:2510.20765v2, Hollom-Lichev-Mond-Portier-Wang (HLMPW) arXiv:2505.22875v1,
Gao21 arXiv:2104.11850 (search summary only), IM25 arXiv:2508.18731 (existence + secondary summary only).

## What the literature has

| Statement | Known range | Source |
|---|---|---|
| Sandwich G(n,p_*) ⊂ G_d ⊂ G(n,p^*), p within (1±eps)d/n | every d >= C(eps) log n, eps FIXED | BIM25 Thm 1.1 |
| Rate eps(n) -> 0 in the sandwich | posed as an open question; no rate stated in the introduction | BIM25 intro |
| Process conjecture (one G_d works for every time i) | open; authors: needs "additional ideas", not a refinement | BIM25 Conj 1.3 |
| Nesting G_{d1} ⊂ G_{d2}, d2-d1 = Omega(d1) | every d1 = omega(log n) | BIM25 corollary |
| Nesting G_{d1} ⊂ G_{d2}, any d2 | n even, 3 <= d1 <= n^{1/7}/log n, d2 = omega(1) | HLMPW Thm 1.2 (Gao21 for d1 = omega(log^7 n)) |
| Nesting d -> d+1 | omega(1) = d <= n^{1/3} | Gao21 Thm 8 |
| Nesting, dense | min(d1, d2-d1) = omega(n/log n); (log n)^4 <= c d1 <= d2 <= n-(log n)^4 | Gao-Isaev-McKay |
| Full nesting conjecture (GIM Conj 1.2) | open | all three papers |

BIM25 Conj 1.3 is quoted correctly in main.tex (thm:process-to-Q). BIM25 Thm 1.1 is quoted correctly (line 9603).

## What that means for this repo

1. **v1 headline (G_d ⊂ G_{d+1} for every growing d, assuming Gao20 Thm 6)**: new for d above n^{1/3} if correct. Known below.
2. **v2 long step at linear degrees (cor:long-step-all, G_d ⊂ G_{d+L}, d and n-d-L linear)**: for L = Omega(d), i.e. linear L,
   this is the BIM25 corollary (and Gao-Isaev-McKay dense). New content is only L = o(n). main.tex should say so.
3. **v1 "rate-1/3 sandwich" (thm:quant-third-global, eps0 = C (log n/d)^{1/3})**: BIM25 states no rate. The claim is this
   repo's own re-reading of a 53-page proof with changed parameters. BIM25's key estimate (Thm 2.4) carries an error
   (n log n/m)^{1/8}. Everything in v2 that starts from G^*_0 (config-split, residual conjectures) rests on this. Highest-risk
   premise in the project; checked by nobody outside. r147 traces it.
4. **Regular Chernoff increment G_d ⊂ G_{d+m}, m = sqrt(d log n)** (what config-split would give, r145): not covered by BIM25
   (needs m = Omega(d)); covered by HLMPW for d <= n^{1/7}/log n and by thm:free-chernoff-recorded for d+m = o(n^{1/3}).
5. **Conjecture Q**: genuinely open and of outside interest (BIM25 ask the question). No route in the repo (r145).
6. IM25: secondary summary says the main theorem needs a dense host with expansion and non-bipartiteness. Consistent with the
   peel theorems being stated at linear degree only. Exact Theorem 2.5 not verified here (r147).

Not checked: full text of any source beyond the introduction; Gao20 Thm 6; later versions/citing papers after 2025-12.

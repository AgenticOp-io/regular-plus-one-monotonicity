# r76: re-derivation of r68 sec 4(e),(g) constants
Script: `scripts/r76_sec4eg_exact.py` (exact Fractions, asserts pass). main.tex untouched. Uses D/dv<=2 (D<=4: dv>=2; D>=5: dv>=D-2), n/(n-k)<=1000/999, |F_s|<=2, Phi_v=sum_{s in F_v} d_s.
Inputs taken as given (not derivable from the text): |Q(ws|uw out)-Q(ws)|<=2.1b^2; E[1_ws K]<=2.1b(lam+b); |R_sigma|<=k(3.7k+150)/n^2; q=(d_u-1)/n+O(2.21kD/n^2); T, Zs; sec 4(c) 3.74 and 4.7.

## Reproduced (as valid upper bounds; the text's numbers are looser)
- 13.8k+18D (e1): derived 8.81k+12.10D (text evidently used D/dv<=3).
- 85D (e2 small-K): derived 74.19D. The "..." in the text is read as the factor 2 (two s in F_v) and 1/dv^2<=4/D^2.
- 4.2T (e2 tail): derived 4.16T (f<=2, P(K>=m|A)<=1.04*2 lam^m/m!).
- 7k^2+153k (R_t): derived 5.71k^2+150.15k. 8.5Zs: derived 8.2*1.001=8.21.
- 153k (e3): derived 147.87k. 82.4T: derived 79.16T. 4.5(k+1): derived 2.012k+4.081.
- Totals 7.1k^2+327k, 8.6Zs, 84T: derived (with 1/(1-0.01)) 5.76k^2+304.4k, 8.29Zs, 79.96T. All reproduced.

## Wrong / inconsistent as written (true bounds still hold, with corrected values)
1. **153k is false with the rounded 135**: 135+13.8+4.42=153.22. It holds only with the unrounded 2*18*3.74=134.64 (and 147.9 with the derived 8.8 in place of 13.8).
2. **1260D is false if the text's pieces are summed**: 170+932+18+85 plus (delta-a_v/dv)q using the "100/n" bound = 1305.1 > 1260. The 100/n is wasteful: |delta-a_v/dv| <= 8/n (a_vD/dv<=4, Phi_v/dv<=4), giving 1195.5D. So 1260 is true but needs that sharper step, not written in the proof.
3. **1270D (theta) is inconsistent with 1260D**: 1260/0.99 = 1272.7 > 1270. From the derived 1195.5D, theta gets 1207.6D <= 1270. So 1270 is correct only via the corrected 1195.5, not via 1260.

## Underivable
The inputs listed at the top, and the unwritten "(f)" constants 100/n and 150.

## c_D
Claimed c_D=1270+8.6Zs+84T=12727.05, 1.1*c_D=13999.76 (margin 0.24 vs 1.4e4, as in r75). Derived c_D=12120.5, 1.1*c_D=13332.5, so 1.4e4 has real margin once the corrected pieces are used; main.tex's 1.41e4 is safe either way.

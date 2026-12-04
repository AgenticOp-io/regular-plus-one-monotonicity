# r123: residual-factor-sharp via Liebenau-Wormald enumeration

Script: `python -I v2/scripts/r123_residual_lw.py` (prints PASS).

## Verdict: PARTIAL, mostly negative. LW does not replace Gao20 Thm 6 here; no new range proved.

## Why
- LW (Liebenau-Wormald) counts graphs on the complete host K_n with a given near-regular degree
  sequence: N(d) ~ sqrt2 (lam^lam (1-lam)^(1-lam))^C(n,2) prod C(n-1,d_i) exp(1/4 - gamma2^2/(4 lam^2 (1-lam)^2)).
  Checked exactly: for regular d=3,4 the exact/LW ratio is .954/.969/.976 at n=8/10/12 (d=3), so
  the formula is right and the error shrinks like 1/n. LW's own error is an unspecified n^{-c}.
- What r114 needs is P(X subset G(n,D)) for X = union of two m-factors, i.e. a count on K_n minus X.
  That is a forbidden-edge host. LW does not cover it, and writing it as ratios of K_n counts does
  not close (the forbidden edges come back in the numerator). I found no way to get it from LW alone.
- The correction beyond the degree sequence is genuinely structural: X = C6 vs two triangles have the
  same degree sequence but different P(X in G(n,3)) (relative gap 3.9e-4 at n=10, 1.2e-4 at n=12).
  A degree-only formula cannot see this; it is the phi-bar / neighbourhood terms in Gao20 Thm 6.
- Budget: Gao's per-edge error D^2/n^2 over |X| ~ nm edges gives m D^2/n, the r114 barrier.
  Even a forbidden-edge LW would give only an unspecified n^{-c} total, not a rate, and the
  structural term above would have to be put back by hand.

## What would work
A subgraph-probability theorem with forbidden edges of bounded-degree X in the regime
D up to n^{1/2+}: Gao's method (switchings) with error o(1) summed over nm edges,
i.e. per-edge error o(1/(nm)). That is a stronger version of Gao20 Thm 6, not LW.

## Not done
No attempt to push delta beyond n^{2/5}; the r114 range and the open items (rate m^2/delta^3,
band m~delta/2, near-regular hosts) are unchanged. The 3/4 relative-error figures above are n<=12 only.

# r125: explicit n0 for thm:peel-second-moment-sqrt -- PARTIAL
Script: `v2/scripts/r125_peel_n0.py` (python -I, exact Fractions; prints PASS).

## Verdict: PARTIAL. n_*(c)=max(n_0(Y), n_IM(c)); n_0 explicit, n_IM NOT.
- Explicit: n_0(Y)=max(1e6, 6e4 w^2, 4000 Y^3), Y=2/c, w=max(Y-1,1) (rem:r2star-status). Table: c=1/2: 1e6; 1/3: 1.5e6; 1/5: 4.86e6; 1/10: 3.2e7; 1/20: 2.56e8; 1/50: 4e9. At n_0 and L=sqrt(n)/(3w), lambda(Ln)>=0.9c exactly (so n>=4/c^2 is far from binding).
- Where n_IM enters (only here): y*=lambda(Ln)^-1 exp(C'(1/n+L^2/n^2)) must lie in [1,Y]. y*>=1 is automatic. y*<=Y holds at n_0 for every C'<=~6.8e5 (c=1/2) ... 2.8e9 (c=1/50) (script). So n_IM only matters through C', the constant hidden in the IM25 Thm 2.5 comparison error; if C'<=6e5 then n_*(c)=n_0(Y) exactly. For larger C' the script gives n_*(1/3)<=1.92e8 at C'=1e8.
- Not done: bounding C'. IM25 (arXiv 2508.18731) states Thm 1.2/2.4/2.5 with O() only; an explicit C' means redoing its Fourier-inversion proof with tracked constants (same obstacle as r116). I did not attempt it and have no value for C'. So n_*(c) is explicit conditional on C'<= the thresholds above; unconditional explicitness remains open.
- Also inherited: the n_0(Y) constants carry the r88/r95 caveats (A0 grid numeric, unrefereed hand steps).

# r173: Laplace analysis of the r168 Gaussian integrals (G1) (2026-12-04)

Outcome: **PARTIAL.** First moment reduced exactly to a 1-dim coefficient (rigorous Laplace is standard but not written out).
Second moment evaluated exactly/numerically (n<=32). The main finding is negative for the pairing model: the ratio does not tend to 1.
No theorem on the d-range or eps-threshold is proved.

## 1. Exact reductions (checked against r168 brute force, `v2/scripts/r173_ratio.py`, assert PASS)
Homogeneity of psi in xi gives, with p(y)=sum_k d!/(d-k)! y^k,
  sum_P Z_M(P) = (nd-2M-1)!! (2M-1)!! [y^{2M}] p(y)^n.
Second moment: sum_P Z_M(P)^2 = sum_{E3 even} (E0-1)!!(E1-1)!!(E2-1)!!(E3-1)!! [y1^E1 y2^E2 y3^E3] P^n,
E1=E2=2M-E3, E0=nd-E1-E2-E3, P = sum_k multinom(d;k) (k1+k3)!(k2+k3)! y1^k1 y2^k2 y3^k3. So the 4-dim Gaussian integral is a
3-dim coefficient extraction (a 3-dim saddle in (y1,y2,y3) plus a sum over E3). Fixed M removes the unstable constant mode of r168 sec 3.
Rat(n,d,M) := E_G Z_M^2 / (E_G Z_M)^2 = F2 (nd-1)!! / F1^2.

## 2. Numerics (pairing model, M = eps nd/2)
- Fixed d, n -> infinity: log Rat converges fast to a positive constant c(d,eps). eps=.5: d=4: .0315 (n=32); d=6: .0367; d=8: .0374. 
  So Rat -> 1+c with c>0, NOT 1, at fixed d. The constant is the loop/double-edge (k=1,2) variance, i.e. exactly the pairing-vs-simple issue G2.
- eps=.75: log Rat = .0072 (d=8,n=16), .0047 (d=12,n=14): decays ~1/d, matches the one-loop guess -1/2 log(1-th), th=(d-1)((1-eps)/(eps d))^2 to ~15-20%.
- eps=.5: guess overestimates (d=8: .058 vs .0376; d=12: .040 vs .0335). eps=.25, d=8: guess diverges (th=.98), actual log Rat = .049 finite.
  So the formal series sum th^k/2k (r168 sec 3, r163) is not the right closed form below eps~.6 and there is no blow-up at eps~2/sqrt d seen at d<=16.
  (n=10 data at eps=.25 rises with d, .029 -> .069 for d=4..16, unconverged in n/d; not trusted.)
Caveat: d<=16, n<=32; the regime d->infinity with eps d >> 1 and n >> d is not reached. No asymptotic in d, no error term.

## 3. Verdict on G1
- Proved: sec 1 reductions (exact), numeric limits above. 
- Not proved: saddle/dominance, limit of Rat as d->infinity, explicit error, eps-threshold. The statement "ratio -> 1" is false in the pairing model at fixed d,
  and for d->infinity is only supported at eps=.75 (decay ~1/d); at eps<=.5 the decay in d is not visible by d=16.
- Consequence for (F): the pairing second moment cannot give R/ER -> 1 by itself; G2 (excluding loops/double edges) is needed to remove c(d,eps), and I have no formula for it.
  A cheap next step: condition on no loops/double edges by taking the Poisson cycle-count coefficients c_k exactly (compute c_1,c_2 from F1 with one marked loop) and test whether c(d,eps)=sum_{k=1,2} lam_k c_k^2.

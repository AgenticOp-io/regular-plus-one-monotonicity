# r86: end-to-end assembly of thm:kcycle-r68 (k>=3, 3<=D<=n/(10k), n>=100k^2+1000k)
Script: `scripts/r86_assembly.py` (`python -I`, exact Fractions, asserts pass, prints `r86 PASS`). Statement unchanged: |eps|<=(0.53k^4+10.5k^3+365k^2+1.41e4 kD)/n^2.

## Chain (input -> round -> where used in the script)
| input | source | script |
|---|---|---|
| Lemma A'_gen, P(H\|H0)<=b^|H|, b=1.2D/n<=1/25; base hypotheses (conditioning on a path = uniform on a base); law Q; E[(K)_m\|A], P(K>=m\|A)<=(275/144)lam^m/m!, z<=(11/6)b lam^d/d! | r76, r80, r82 (hand proofs + n=8 brute force) | sec 0: den>=0.9nD (L(3)>=0.9, L increasing); 275/144<=2c1=25/12 used |
| two-switch identity P(B)=P(A)rho+z with f-term | r84 (bijection, all n) | algebra of p=(t-z)/(1+delta(1-q)) |
| T=129.6, Zs=66.3552 (lam^m/m!<=T D/n^2, lam^d/d!<=Zs D/n^2) | r74, r79 | sec 0 (j=2 sups, 3<=j<=7 exact, j>=8 tail) |
| sec 4(c) 3.74, 4.7; q expansion 2.21kD/n^2; 2.1b^2, 2.1b(lam+b) | r77 | sec 2 |
| sec 4(d) small-K part 725.76 D/n^2 (E_Q(K)_2<=lam^2(1+5/(3D))) | r81, r82 | sec 2 (R2s) |
| first run (f): \|delta-a_v/d_v\|<=48.67/n, \|eps_us\|<=(3.7k+150)/n, zeta<=8.2 Zs D/n^2 | r77, r85 | sec 2 (dd), sec 3 (R_sigma, zeta) |
| brackets b_j, sum k(2D+k-4), prefactor (D-1)^k/n^k, f1 | r68 sec 5, r73 | sec 1 (k<=40, many D), exact |

## Re-audit of sec 4(e),(g) bookkeeping (the last un-audited piece)
Structure: p=(t-z)/(1+delta(1-q)); t n/d_u=(n/(n-k))(1-sigma_u/d_u); 1+delta(1-q)=(D/d_v)(1+X/n+e3); (1+l1)/(1+l2)=1+l1-l2+C; l1-l2=B/(nD)+R_t-e3; 1+theta=(1-zeta)(1+Y'), Y'=(R_t-e3+C)/(1+B/nD).
- **Checked exactly (sec 1):** the algebraic identity k-S_u/D-X=B/D for every chain step j=1..k, k<=40 (B, S_u, Phi, a computed from the actual path base); b_j; sum; d_v>=2; |X|<=2; |B|/(nD)<=1/100.
- **Inventory of e3**: contributions are exactly (i) a_v*(E[K|A]-D(d_v-1)/n)/(d_v(d_v-1)), (ii) a_v R2, (iii) J2 = E f/d_v + E[fK/(d_v(d_v-K))], (iv) q-expansion in a_v q/d_v, (v) the product (delta-a_v/d_v)q. Nothing else enters; (v) is the r77 correction.
- **Finding 1 (omission in r76/r77 cross term).** r76 bounded the cross term C=-l1 l2+(1+l1)l2^2/(1+l2) with |l2|<=2.01/n, i.e. with X only. But l2=X/n+e3, and e3 is O(D/n^2) with large coefficient, so |l2|<=L2/n with L2~72, not 2. Redone in sec 3: C adds ~12 to the k-coefficient and ~140 to the D-coefficient of theta. Covered by margin; it was a real hole.
- **Finding 2 (slack, removes the dominant term).** The tail K>d_v/2 of a_v R2 was bounded as 18*P(K>=m|A) (37.5 T, 75 T). Since (K)_2/(d_v(d_v-1)(d_v-K))<=1 for K<=d_v-1 (r75 remark), the coefficient is 1, so a_v*2c1 = 4.17 replaces 75. This drops the T coefficient from 79.2 to 8.33 and c_D from 12162.5 (r77) to 2780.8. (|l2|<=2.01/n would have been wrong with 79.2 T anyway.)
- **Finding 3 (product).** r68's |Theta|<=1.01 k theta_max is false at the corner (k=3, D=n/30: k*theta_max ~ 0.3 with the old c_D). Now |Theta|<=y/(1-y), y=k theta_max<=0.0715, factor Phi=P2max/(1-y)=1.0806 (not 1.1*1.01).
- Derived: theta = (5.763 k^2 + 302.34 k + 2780.8 D)/n^2 (with T, Zs absorbed; r77: 5.76, 304.4, 12162.5).

## Final constants
n^2|eps| <= 0.3513k^4+7.509k^3+327.94k^2+3004.9 kD; the statement's 0.53, 10.5, 365, 1.41e4 hold coefficientwise (closed form: y_max uses n>=n0(3) and monotone decrease in k, checked up to k=5000 and by the derivative sign; k-poly is a coefficient comparison). Grid (sec 5): 324 corners (k in 3..200, n=n0..1000 n0, D=3..n/(10k)) with the exact (n)_k/n^k, prod(1+b_j/(nD)) and (1+-theta_max)^k: all within the stated bound.

## Status: what is proved, what is given
Proved (hand proofs in the cited notes + exact checks): everything in the table. **Taken as given, nothing else numerically**; but honestly:
1. The proofs in r82/r84/r77/r85 are hand proofs; r77's (e1),(e2) coefficients (8.81k+12.1D, 74.19D) were checked as upper bounds and their derivation was recomputed only in outline (r76/r77), not re-derived line by line here; the grid of the script checks arithmetic and bookkeeping, not the probability estimates. The n=8 brute forces check identities only (large-n inequalities are vacuous there).
2. The caps k<=3000/6000 in some sup-scans (D<6000, monotone arguments for larger by the stated derivative/ratio facts) are scans plus a monotonicity remark, not full closed forms (T, Zs are closed form, r79).
3. No external referee. The theorem is therefore **proved modulo these, unrefereed**.

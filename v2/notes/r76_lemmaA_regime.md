# r76: regime arithmetic of Lemma A' (r68 sec 2), for all n, k, D in R
Script: `scripts/r76_lemmaA_regime.py` (exact Fractions, PASS). main.tex untouched.
The counting part of Lemma A' is n-free and was brute-forced (r69/r75, n<=9, 376 instances); this note proves the final inequality for large n.

## Statement
Regime R: k>=3, 3<=D<=n/(10k), n>=100k^2+1000k. Data: M=sum d >= nD-2k (at most k vertices, each deficit <=2), d_x,d_y<=D, h=|H0|<=2D+2, |F_s|<=2.
Lemma A' (counting): P(xy|H0) <= d_x d_y/(M-excl), excl = 2D^2+6D+2h.
Claim: den := M-excl >= 0.9nD, hence P(xy|H0) <= D^2/(0.9nD) = (10/9)D/n <= b := 1.2D/n <= 0.04.

## Proof
1. excl <= 2D^2+6D+4D+4 = 2D^2+10D+4 (h<=2D+2). So den/(nD) >= 1 - 2D/n - 10/n - (4+2k)/(nD).
2. In R: D<=n/(10k)<=n/30 gives 2D/n<=1/15; n>=1000k gives 10/n<=1/(100k); D>=3 and n>=1000k gives (4+2k)/(nD)<=(4+2k)/(3000k).
   Each term is bounded separately and monotonically, so no joint worst case is needed.
3. L(k) := 1-1/15-1/(100k)-(2/3000+4/(3000k)) is increasing in k (all k-dependent terms are c/k, c>0). L(3)=209/225=0.9289>=0.9 (exact).
   Same with deficit 4k in M (if the base after adding uv loses 2 more per vertex): L(3)=4177/4500=0.9282>=0.9.
4. So den>=0.9nD>0, and D^2/den <= (10/9)D/n < 1.2D/n; and 1.2D/n <= 1.2/30 = 0.04 exactly (D<=n/30). QED
5. Chain rule: P(H|H0) = product of conditionals, the i-th conditioned on H0 plus i-1 earlier edges, size <= |H0|+|H|-1 <= 2D+1 <= 2D+2, so each factor <= b: P(H|H0)<=b^{|H|}.

The script re-checks step 3 exactly, and steps 1-5 directly (no substitution) at k=3..59,100,500,1000,10^4, n = 1,2,10,1000 times n_min, D in {3,4,5,Dmax/2,Dmax},
h=2D+2, M=nD-4k. Worst corner slack: den/(nD)=0.9307. The grid is a sanity check only; the proof is steps 1-4.

## Honest flags
- Hypothesis h<=2D+2 (and |H|+|H0|<=2D+2) is taken from r68 sec 2. I did not re-derive that every use in sec 4 respects it (K-moment edge sets have 2m<=2D edges plus a few extra: plausible, not rechecked).
- M>=nD-2k and d_s>=D-2 are inherited from the base. For the law Q (base with F+uv) the deficit is covered by the 4k variant; a larger deficit is not covered.
- r68's inline "(10D+4+4k)/(nD)<=0.03" is not what I used; the ">=0.9" itself is correct.
- Scope: only the Lemma A' final inequality and the b<=0.04 / P(H|H0)<=b^|H| consequence. The sec 4(e),(g) constants (r75 flag 3) are untouched and remain unverified.

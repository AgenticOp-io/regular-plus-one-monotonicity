# r78: r68 sec 4(d) constants 466 and 932
Script: `scripts/r78_sec4d.py` (exact Fractions, asserts pass, run `python -I`). Regime as r77: b=1.2D/n<=1/25, lam=nb^2=1.44D^2/n, a_v<=2, d_v in [max(2,D-2),D], P(.|A)<=25/24 P(.).
Input NOT re-proved: Lemma A' (P(H|H0)<=b^|H|). Moment bound P(K>=m)<=2lam^m/m! and T are not used for 466/932 (only for the 75T tail term).

## Derivation
Small part (K<=d_v/2): 1/(d_v-K)<=2/d_v, so R2_small <= (2/d_v) E[(K)_2|A]/(d_v(d_v-1)).
E_Q[(K)_2] = sum over ordered pairs x1!=x2 (<=n^2) of Q(vx1,wx1,vx2,wx2) <= n^2 b^4 = lam^2 (four distinct edges, Lemma A'). Conditioning on A costs <=25/24. So E[(K)_2|A] <= (25/24) lam^2 = (25/24)(2.0736) D^4/n^2.
Hence R2_small <= 2(25/24)(2.0736) * D^3/(d_v^2(d_v-1)) * D/n^2.
- With the text's inputs d_v>=D/3, d_v(d_v-1)>=D^2/18 (D^3/(d^2(d-1))<=54, checked D<=20000): **233.28 D/n^2 <= 466**; times a_v=2: **466.56 D/n^2 <= 932**.
- True sup of D^3/(d^2(d-1)) is 16 (D=4, d=2): 69.12 and 138.24 (matches r75's "true sup 138").

So 466 is the bound on R2_small and 932=2*466 is a_v R2_small. **Both confirmed (valid upper bounds), with the Lemma A' route having a factor ~2 of room.**

## Discrepancy in the text's literal line
The text writes (2/d_v)(2.08 lam^2)/(d_v(d_v-1)), i.e. E[(K)_2|A] <= 2.08 lam^2 = 2*1.04 lam^2; the extra 2 is not derived (Lemma A' gives 1*(25/24) lam^2). With 1.04 the line gives 465.81 <= 466 and 931.63 <= 932. With the correct 1/(1-b)=25/24 it gives 466.56 > 466 and 933.12 > 932, so the literal chain does not close; the derived chain above does. Paper text should use the derived chain.

## Tail side check (K>d_v/2)
(K)_2/(d_v(d_v-1)(d_v-K))<=1 for K<=d_v-1, so a_v*tail <= 2P(K>=m|A) <= 2(25/24)*2 lam^m/m! = 4.17 lam^m/m!. The text's 18P gives 37.5 (=18*2*25/24) and a_v*37.5 = 75 T: valid but the 18 is not derived (slack, 75 >> 4.17). T and the moment bound remain inputs, untouched here.

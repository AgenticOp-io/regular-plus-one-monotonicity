# r81 (redone after r82): sec 4(d) constants 466 / 932
Script: `v2/scripts/r81_sec4d.py` (exact Fractions, asserts pass, `python -I`).
**Result: 466 and 932 still hold.** The first r81 version (E(K)_2 <= (25/24)lam^2, "smallest 69.12/138.24") repeated r78's slip: it dropped the 1{vw} term. r82 proves E[(K)_2|A] <= (25/24)(1+5/(3D)) lam^2.
R2 <= 2c*lam2*(1+5/(3D))*D^3/(d^2(d-1)) * D/n^2, c=25/24, lam2=2.0736.
- Text's crude ratio 54, factor <=14/9 (D=3): 362.88 (<=466), a_v R2 725.76 (<=932).
- True sup (D<20001, d in [max(2,D-2),D]): 97.92 at D=4,d=2; a_v R2 195.84 = smallest valid constants of this chain.
- 69.12 is NOT valid (below the true sup).
Caveat: rests on Lemma A' (proved in r82 for the needed hypotheses) and r82's moment bound.

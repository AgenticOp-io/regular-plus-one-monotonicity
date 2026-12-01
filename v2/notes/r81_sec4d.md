# r81: sec 4(d) constants 466 / 932 settled
Script: `v2/scripts/r81_sec4d.py` (exact Fractions, asserts pass, `python -I`).
**Result: 466 and 932 are valid, and the "2.08 lam^2" factor 2 is not needed.**
Derived (Lemma A' as input, not re-proved): E[(K)_2|A] <= (25/24) lam^2 (not 2*25/24), lam^2 = 2.0736 D^4/n^2.
Small part R2 <= (2/d)E[(K)_2|A]/(d(d-1)) = 2c*lam2*[D^3/(d^2(d-1))] D/n^2.
- text-input sup 54: R2 <= 233.28 D/n^2 (<=466), a_v R2 <= 466.56 (<=932).
- true sup 16 (D=4,d=2): 69.12 and 138.24 = smallest valid constants from this chain.
- The old literal line with 2.08 = 2*1.04 would give 466.56/933.12 with exact 25/24: that is the chain that fails; it is simply the wrong chain (it double-counts a 2). The "466" was R2 alone, so the old text had the 2 of 2.08 absorbing nothing real.
Caveat: still rests on Lemma A' (P(H|H0)<=b^|H|), as in r78. Nothing new proved there.

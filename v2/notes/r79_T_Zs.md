# r79: T and Zs derived without r74

Script: `v2/scripts/r79_T_Zs.py`. It runs with `python -I`, uses exact `Fraction` arithmetic throughout, and its asserts pass. It does not import r74's script or reuse r74's argument: there is no e^{8/7} bound and no ratio test on r74's h.
Naming: PLAN.md gives the label r79 to Lemma A' (`r79_lemmaA.md`). This note has a different filename, so the two files do not collide.

## Statement
This is the setting of r68 sec 2/4:
- k >= 3, 3 <= D <= n/(10k), so x := D/n <= 1/30.
- lambda = n b^2 = 1.44 D^2/n, where b = 1.2D/n.
- d_v is an integer in [max(2, D-2), D]. The base degrees lie in {D-2, D-1, D}, and r68 sec 6 orients the chain so that d_v >= 2.
- m = floor(d_v/2) + 1.

Under these assumptions, for all n:

    lambda^m/m!       <= T  D/n^2,  T  = 1.0368*5^3 = 129.6,
    lambda^{d_v}/d_v! <= Zs D/n^2,  Zs = 1.0368*4^3 = 66.3552   (r68 uses 66.4).

Both suprema are attained in the regime, so these constants are the best possible. The values are the same as r74's.

## Proof (independent route)
Put F(j) = (lambda^j/j!) n^2/D = 1.44^j D^{j+1} x^{j-2}/j!. For the T bound j = m, which means d_v is in {2j-2, 2j-1}. For the Zs bound j = d_v. In both cases j >= 2 and D <= d_v + 2.

1. **j = 2.** F = 1.0368 D^3 does not depend on x.
   - T: m = 2 means d_v <= 3, so D <= 5. The maximum is 129.6, attained at D = 5, d_v = 3.
   - Zs: d_v = 2 means D <= 4. The maximum is 66.3552, attained at D = 4.
   - D = 5 lies in the regime because n >= 1000k > 50k.
2. **3 <= j <= 7 (finite, exact).** Since j - 2 >= 1, F is increasing in x, so F <= F at x = 1/30. The script enumerates every admissible pair (d_v, D) and evaluates this bound exactly. The maxima are 39.8297088 for the T family (j = 3, D = 7) and 10.368 for the Zs family (j = 3, D = 5). Both are < 40 < Zs < T.
3. **j >= 8 (tail).** At x = 1/30, F <= 900 D (0.048 D)^j / j!, which is increasing in D. We have D <= 2j+1 <= 3j, and j^j/j! <= e^j < 3^j: j^j/j! is one term of the series for e^j, and e <= sum 2^{1-i} over i >= 1, plus 1, which is 3. Hence F < g(j) := 2700 j (0.432)^j.
   - g(j+1)/g(j) = 0.432 (j+1)/j <= 0.432 * 9/8 < 1, so g is decreasing for j >= 8.
   - g(8) = 26.20 < 40.

So every term with j >= 3 is below 40. The suprema therefore come from j = 2 alone, and they are T and Zs. QED

Facts used: x <= 1/30, d_v in [max(2, D-2), D], and e < 3. The floor n >= 100k^2 + 1000k is used only to show that the suprema are attained.

## Checks in the script
- Steps 1–3 exactly as stated above, including e < 3 from the bound 1/i! <= 2^{1-i}.
- For j = 8..199, exact sanity checks that j^j <= 3^j j!, and that the true maximum of F < g(j) <= g(8). These are sanity checks only, since the proof covers all j.
- Sanity scan, exact and not part of the proof: n in {3900, 9000}, k = 3, every D <= n/30 and every d_v. All terms are <= T and <= Zs, and the j = 2 maxima are attained.

## What is now independent of r74, and what is not
- **Independent of r74:** the values T = 129.6 and Zs = 66.3552 (<= 66.4) as suprema over the regime. Their inputs are the definitions of lambda and m, the range of d_v, and x <= 1/30.
- **Not touched (owned elsewhere, never part of r74's T/Zs proof):**
  - the moment bound P(K >= m) <= 2 lambda^m/m!, which turns T into a probability bound (r80);
  - the sec 4(d) coefficient 37.5 in front of T (r78);
  - Lemma A' (b and lambda = n b^2 enter through it).
- **No step of the T/Zs derivation still needs r74.** r74 remains a valid second proof by a different route (ratio test with e^{8/7} < 3.2).
- **Not re-checked here:** the range d_v in [max(2, D-2), D] is taken from r68 sec 2 (base degrees) and r68 sec 6 (orientation). It is a regime input, not an r74 input.

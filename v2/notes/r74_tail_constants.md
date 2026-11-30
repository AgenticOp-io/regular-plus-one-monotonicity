# r74: analytic proof of the tail constants T, Zs (r68_verified sec 4)

Script: `v2/scripts/r74_tail_constants.py` (run with `python -I`). Part 1 checks every numeric inequality below in exact rationals. Part 2 is a brute-force scan used only as a sanity check. Both PASS.
Relation to r69: r69 sec 1 already sketched this closed form. This note writes it out in full, closes the small steps r69 left implicit (the bound on e^{8/7}, monotonicity in D, which regime facts are used), and replaces the float asserts in `r68_constants.py` with exact ones. The values do not change.

## Statement [P]
Setting of r68 sec 2/4: k >= 3, regime R: 3 <= D <= n/(10k), n >= 100k^2 + 1000k; lambda = 1.44 D^2/n; d_v is an integer in [max(2, D-2), D]; m = floor(d_v/2) + 1. Then

  lambda^m / m!       <= T  * D/n^2,   T  = 1.0368 * 5^3 = 129.6     (exact),
  lambda^{d_v} / d_v! <= Zs * D/n^2,   Zs = 1.0368 * 4^3 = 66.3552   (exact; r68 uses 66.4 >= this).

These are exactly the constants used in r68 sec 4 (b), (d), (e), so c_D = 1270 + 8.6 Zs + 84 T and the bound of thm:kcycle-r68 need no change. The only fact about R that the proof uses is x := D/n <= 1/30, which follows from D <= n/(10k) and k >= 3. The condition n >= 100k^2+1000k is not needed here, so the bound holds for every n in R.

## Proof
For an integer j >= 2 put F(j) := (lambda^j/j!) * n^2/D. Substituting lambda = 1.44 D x and n^2/D = D/x^2:

  F(j) = 1.44^j D^{j+1} x^{j-2} / j!.

We need F(m) <= T and F(d_v) <= Zs. Both indices are >= 2, because d_v >= 2 gives m >= 2.

**Case j = 2.** F(2) = (1.44^2/2) D^3 = 1.0368 D^3, which does not depend on n.
- T: m = 2 means floor(d_v/2) = 1, so d_v <= 3, and d_v >= D-2 gives D <= 5. Hence F(m) <= 1.0368 * 125 = 129.6.
- Zs: d_v = 2 gives D <= 4. Hence F(d_v) <= 1.0368 * 64 = 66.3552.
Both are attained (D=5, d_v=3 and D=4, d_v=2) whenever those D lie in R, so no smaller constant is possible.

**Case j >= 3.** The exponent j-2 >= 1, so F is increasing in x. With x <= 1/30, x^{j-2} <= 900 * 30^{-j}, so

  F(j) <= 900 D (0.048 D)^j / j!,

which is increasing in D. Bound D in terms of j:
- T (j = m): floor(d_v/2) = m-1 gives d_v <= 2m-1, so D <= d_v + 2 <= 2j+1.
- Zs (j = d_v): D <= d_v + 2 = j + 2 <= 2j + 1.
Hence F(j) <= h(j) := 900 (2j+1) (0.048 (2j+1))^j / j!.

h is decreasing for j >= 3:
  h(j+1)/h(j) = 0.048 * (2j+3)/(j+1) * (1 + 2/(2j+1))^{j+1}.
(2j+3)/(j+1) = 2 + 1/(j+1) <= 9/4. Also (1+1/y)^y < e with y = (2j+1)/2, so the last factor is < e^{2(j+1)/(2j+1)} <= e^{8/7}, since 2(j+1)/(2j+1) = 1 + 1/(2j+1) <= 8/7. And e^{8/7} < 3.2, because 3.2^7 > 2.7183^8 > e^8 (checked exactly). So the ratio is < 0.048 * 9/4 * 3.2 = 0.3456 < 1.
Therefore F(j) <= h(3) = 900 * 7 * 0.336^3 / 6 = 39.8297... < 40 < Zs < T for every j >= 3.

Combining the two cases: sup F(m) = 129.6 and sup F(d_v) = 66.3552, for all n, D in R. QED

## Checks
- Part 1 (exact `Fraction`): 1.44^2/2 = 1.0368; T = 129.6; Zs = 66.3552 <= 66.4; h(3) < 40; 3.2^7 > 2.7183^8; 0.048*9/4*3.2 < 1. It also checks, for j = 3..399, that h is decreasing exactly and that the two elementary monotonicity facts hold. This loop is a sanity check: the proof covers all j.
- Part 2 (float scan, not part of the proof): n in {3300, 4000, 5011, 12345, 1e5, 7e5, 1e7}, all 3 <= D <= n/30 and all d_v. Sup of the T-term is 129.6000000000005, sup of the Zs-term is 66.3552000000002 (equal to the closed form up to float rounding).

## Honest status
- This note is rigorous. The only external input is e < 2.7183, a standard fact.
- Not rigorous, and not touched here: the coefficients that multiply T and Zs in r68 sec 4 (8.2, 37.5, 4.2, 8.5, and from them 8.6 and 84 in c_D). They are still hand bookkeeping (see r69 sec 3 and r73 "Still not rigorous"). This note proves only the suprema T and Zs.
- The moment bound P(K >= m) <= 2 lambda^m/m! (r68 sec 2) is an input to where T is used. It is not re-checked here.
- main.tex is not edited. Its constants already use T = 129.6 and Zs = 66.4, which are now proved.

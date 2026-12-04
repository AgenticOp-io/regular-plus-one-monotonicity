# r177: peel budget recurrence and two-sided overlap lemma (2026-12-04)

## (b) lem:decomp-overlap two-sided: PROVED (terse, unreviewed)
Key point: M_i' avoids U_1 (disjointness), so x^{|M_i' cap F_1|}1_{avoid} sees only F_1 \ U_1, and
|F_1 cap U_1^{(i)}| = K_1+...+K_{i-1} =: s_i exactly. One-step factor
 >= q_i exp(-(x-1)s_i/(n-1)) (greedy count with max degree <= L, s_i <= Ln/4; trivial avoidance bound otherwise,
 giving e^{-2cs}). Truncate at s<=Ln/4 (tail (4e/n)^{Ln/8}), tilt by Q = prod Z_i / prod a_i, Jensen:
 error 2c E_Q sum s_i, with E_Q[K_i|past] <= C L (upper first part of lemma on n-2 vertices), so O(L^3/n).
 prod q_i and P(D)^2 cancel as in the upper bound. main.tex: statement now "=", proof gets a "Lower bound" part.
Exact check: v2/scripts/r177_overlap_exact.py, n=6,8, L<=2, x in {1.5,2,3}: log E - main is within +-L^3/n
 (largest |diff|/(L^3/n)=0.94), and E|F1 cap F2| = L^2 n/(2(n-1)) exactly (asserts pass). Small n, so only consistency.
 L=3 at n=8 and n=10 not enumerated (too slow).
prop:peel-cubic-gap: converse still NOT restored; needs also a lower bound on the C_1 L T/n term of the McKay
 exponent at U = F1 cup F2 (the proof only bounds it above). Remark edited accordingly.

## (a) prop:peel-budget recurrence: OPEN, nothing new
Var P_{j+1}/(E P_{j+1})^2 <= Var P_j/(E P_j)^2 + C/n at every linear degree, j<L, L=o(n). No proof found; I did
 not attempt numerics. P_{j+1} = sum over j-peels F of PM(G \ F); the increment is a variance of PM counts of the
 (D-j)-regular remainders averaged over peels, i.e. the same wall as the host-uniform D(F) bound.
 The polynomial range L<=n^{eps} is covered by thm:peel-second-moment (L^3/n), not this recurrence.

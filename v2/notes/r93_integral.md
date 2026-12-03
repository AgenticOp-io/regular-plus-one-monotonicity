# r93: general-L integral representation for f(x)=E x^T -- NOT found; precise obstruction; exact L=2 digon formula

Script: `scripts/r93_incl_excl.py` (`python -I`, asserts pass, seconds). main.tex untouched. (T3), (Z_R), (R2*) gap 4: all remain **OPEN**.

## 1. Why the L=1 Gaussian trick does not extend (PROVED reasoning, no numerics needed)
L=1: for fixed PM H, sum_M x^{|M cap H|} = haf(J-I+(x-1)P_H) = E prod g_i with Cov = J+(x-1)P+(c-1)I (Wick; the diagonal
is never used). P_H is an involution, so in pair coordinates u_k=(a_k+b_k)/sqrt2, w_k=(a_k-b_k)/sqrt2 the covariance is
diagonal except for the rank-one J; c=x kills w, leaving u_k = sqrt(2x-2) xi_k + sqrt2 Z, which reproduces
f(1+s) = E(Z^2+s)^m / E Z^{2m}. Two things are used: (i) one matching on each side, (ii) H is an involution, so its spectrum is {+-1}.
For L>=2: (a) the overlap interaction x^{|M_a cap M'_b|} is quartic in the Wick fields (edge e is wired in both pairings), so
Hubbard-Stratonovich needs one auxiliary field per *edge* (n^2 of them), not a bounded number; (b) with H fixed instead, haf(J-I+(x-1)H)
needs the spectrum of H = union of cycles, i.e. depends on the whole cycle type (not {+-1}), so no low-dimensional integral;
(c) disjointness is the weight 0 on same-side overlaps (r92 2a). I found no colour/Grassmann trick removing (a); I do not claim none exists.

## 2. What IS exact for L=2 (PROVED, asserted vs enumeration n=6,8, x=2,3,5, every cycle type of H)
Let H be a 2-factor, D_2 the ordered disjoint PM pairs (M3,M4). Inclusion-exclusion on 0^{|M3 cap M4|}=sum_{D subset M3 cap M4}(-1)^{|D|} gives
  #D_2 * g_H(x) = sum_{D partial matching of K_n} (-1)^{|D|} x^{2|D cap H|} S_x(H-V(D))^2,
  S_x(G) = sum_j (x-1)^j mu_j(G) (|V(G)|-2j-1)!!   (mu_j = number of j-matchings of G),  #D_2 = sum_D (-1)^{|D|} ((n-2|D|-1)!!)^2.
So g_H is an alternating sum of squared matching polynomials of H minus the vertices of D; f = E_H g_H, and g_H depends on H only through its cycle type.
The same expansion for general L (sum over families of partial matchings) is exact but alternating with n^{O(L)} terms; it hides the cancellation rather than exposing it.

## 3. Conclusion / what to try next
No bound on kappa_[3]^{(x)} or zero-free disc follows from this round. The L=1 case is the only one with a built-in cancellation (an integral
whose Laplace expansion is explicit); for L>=2 the structure is: Z(y_ab) = overlap polynomial of 2L matchings at y_same=0, y_cross=x.
Possible continuations (untried, no claim): (1) a Barvinok-type interpolation/zero-free polydisc for Z(y_ab) tolerant of y_same=0 via the
alternating formula above; (2) per-cycle-type analysis of g_H for L=2 (S_x as a product over cycles after fixing D relative to H); (3) completing the
L=1 Laplace expansion for (T3) as a base case (r91b sketch), which is not the regime of interest.

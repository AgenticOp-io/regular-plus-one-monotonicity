Outcome: PROVED -- |kappa_3| <= 30 L^4/n^2 (n >= 400) and |kappa_4| <= 600 L^5/n^3 (n >= 900), uniformly in 1 <= L <= sqrt(n)/3. The Stein remainder (I_j) of r129a is bypassed, not proved. (Z_R) is untouched.

# r129b/c: kappa_3 and kappa_4 of T = |F1 cap F2| directly

Script: `v2/scripts/r129b_switch.py` (`python -I`, all asserts pass, about 2 min). Notation as in r120/r129a: nu_L is uniform on ordered L-tuples
(M_1..M_L) of pairwise disjoint perfect matchings of K_n, F = union, F1 and F2 are iid nu_L, and kappa_k = k! [u^k] log E(1+u)^T.

## What r129b found (and what it did not)
I did not construct the "second-order switching identity for E[x^T R]" that r129a section 3 speculates about, and I did not test it. Something
simpler makes it unnecessary. kappa_3 and kappa_4 depend on nu_L only through two numbers, E#K3(F) and E#C4(F). Both can be pinned down well enough
with first-order (single edge-swap) switching, used in both directions. The exact identity tested in place of (b) is identity (1) below.

## 1. Exact reduction (PROVED; checked exactly)
(1) E C(T,k) = sum_{|S|=k} P(S in F1) P(S in F2) = sum_tau (E N_tau(F))^2 / N_tau(K_n).
Here tau runs over isomorphism types of k-edge graphs and N_tau(G) is the number of copies in G. The second equality holds because nu_L is
S_n-invariant, so P(S in F) depends only on the type of S and equals E N_tau(F)/N_tau(K_n).

(2) Every F is L-regular, so for k <= 4 each N_tau(F) is affine in D = #K3(F) and q = #C4(F) with coefficients polynomial in (n, L).
Write m = nL/2, P = n C(L,2) (the number of P3s) and m0 = m-3L+2.
- k=1,2: K2 = m, P3 = P, 2K2 = C(m,2) - P.
- k=3: K13 = nC(L,3). P4 = m(L-1)^2 - 3D: choose the middle edge, then one more edge at each end, and subtract the triangles.
  P3+K2 = P m0 + 3D: for a path u-v-w, the edges avoiding {u,v,w} number m-3L+2+[uw]. 3K2 = C(m,3) minus the rest.
- k=4: C4 = q, paw = 3(L-2)D, K14 = nC(L,4), fork = 3(L-1)nC(L,3) - 6(L-2)D.
  P5 = P(L-1)^2 - (6L-9)D - 4q, by inclusion-exclusion over a=d, e=b, a=e for a path a-b-c-d-e centred at c.
  K3+K2 = D(m-3L+3), K13+K2 = nC(L,3)(m-4L+3) + 3(L-2)D, P4+K2 = P4(m-4L+3) + 6(L-2)D + 4q.
  For P3+P3 and P3+2K2, sum over P3s u-v-w the counts in F - {u,v,w}. A vertex x outside the path with c_x neighbours on it has C(L-c_x,2) P3s
  centred at x, and C(L-c,2) = C(L,2) - c(L-1) + C(c,2). Over all P3s, sum c_x = P(3L-4) - 6D and sum C(c_x,2) = 6(L-2)D + 4q, using
  sum_P3 codeg(u,w) = P + 4q and sum over (P3, edge) of #triangles on the edge = 6(L-1)D.
  This gives sP3 = P(n-3)C(L,2) - (L-1)(P(3L-4) - 6D) + 6(L-2)D + 4q, P3+P3 = sP3/2, P3+2K2 = P C(m0,2) + 3D m0 - sP3, and 4K2 = C(m,4) minus the rest.
  Each type was checked against brute-force counts on random L-regular graphs (n=8..12) (script part A).
N_tau(K_n) is the same formula at L = n-1, D = C(n,3), q = 3C(n,4).

So kappa_3 = K(n, L, delta) and kappa_4 = K'(n, L, delta, Q) are explicit rational functions, with delta = E#K3 and Q = E#C4 under nu_L.
Exact check (part B): kappa_3 and kappa_4 computed from the exact law of T by full enumeration equal the formula exactly (Fractions) at
(n,L) = (6,1), (8,1), (10,1), (6,2), (8,2), (6,3), (8,3). The last three have nonzero delta or Q. This reproduces all of r120's ratios, including kappa_4 = 2.71 at (8,2).
kappa_3 = [36(n-1)^2(n^3-9n^2+26n-22) delta^2 - 12Ln(n-1)^2(...) delta + L^2 n^2(...)] / [n(n-1)^3(n-2)(n-3)(n-4)(n-5)]; sympy factors `kappas()` in the script into the full form.
Its leading part is 5L^4/n^2 plus L^6/n^3 terms, which cancel when delta = L^3/6.
The leading part of kappa_4 at order L^8/n^4 is 3(L^4 - 8Q)^2/n^4, read off the exact coefficients. So kappa_4 needs Q to within O(L^3); kappa_3 needs only delta = O(L^3).

## 2. Switching lemma (PROVED by hand; checked exactly in part C)
Let G be a graph on N vertices whose complement has maximum degree <= h, let M be a uniform PM of G, and let uv be an edge of G. Then
  (1-eta)/(N-1) <= P(uv in M) <= 1/(N-2h-1),  eta = (N-2)h/((N-2h-1)(N-2h-3)).
Proof. Take M containing uv. For each x in N_G(u)-{v} with y = M(x) in N_G(v), swap uv, xy for ux, vy. This gives f(M) >= N-2h-2 moves.
The map is injective, because x = M'(u) and y = M'(v). Hence pi(N-2h-2) <= 1-pi, which is the upper bound.
The same double count is exact: pi E[f | uv in M] = P(uv not in M and M(u)M(v) in G). Also f <= N-2, and
P(uv not in M and M(u)M(v) not in G) <= sum over x and the <= h non-neighbours y of x of P(ux, vy in M) <= eta, by applying the upper bound twice
(the second time in G-u-x). So pi(N-2) >= 1 - pi - eta, which is the lower bound.
Exact check: N = 8, 10, 12 and h = 1, 2; every PM marginal lies inside the bounds.

Applied to nu_L. Conditional on the other matchings, M_a is a uniform PM of K_n minus (L-1) matchings, so h = L-1.
Peel one matching at a time. For a coloured edge set (S, c) with k edges, each colour class a matching:
- Upper bound: P(S_j in M_{c(j)} for all j) <= prod 1/(n-2i-2L+1), where i is the position of the edge within its colour class.
- Lower bound, by induction on the number of classes: P >= ell^k - k(L-1)u^{k+1}, with ell = (1-eta*)/(n-1) and u = 1/(n-2L-3). The subtracted term
  covers the event that an edge of the peeled class lies in another matching. That event is an upper-bound-type probability with one more edge.
- delta = C(n,3) L(L-1)(L-2) P(uv in M1, vw in M2, uw in M3) <= delta_max = n(n-2)L(L-1)(L-2)/(6(n-2L+1)^2), using P(uv in M1) = 1/(n-1).
- Q = 3C(n,4) sum over proper L-colourings of C4 (chi = L(L-1)(L^2-3L+3) of them). With chi <= L^4, chi >= L^4-4L^3 and
  eta* = nL/(n-2L-3)^2, this gives |8Q - L^4| <= 6L^3 for n >= 36 (certificate D2; the case L <= 4 is trivial from Q >= 0).
Exact check: delta <= delta_max and the Q upper bound hold at every enumerated case.

## 3. The bounds (PROVED; computer-certified)
Theorem. Let n >= 400 be even and 1 <= L <= sqrt(n)/3. Then |kappa_3| <= 30 L^4/n^2. If n >= 900, then also |kappa_4| <= 600 L^5/n^3.
Proof. Put s = sqrt(n). Take the exact numerator of section 1 and bound every monomial in absolute value:
- L^a <= L^{k+1}(s/3)^{max(a-k-1,0)};
- 0 <= delta <= L^3 n^2/(6(n-2s/3)^2) (from delta_max);
- |8Q - L^4| <= 6L^3.
Then C x denominator minus s^{2k-2} x (bound) is a polynomial in s. The substitution s = s0 + t gives a polynomial in t with all coefficients
nonnegative: s0 = 20 for C = 30 (k=3) and s0 = 30 for C = 600 (k=4). Sympy checks this exactly (certificates D1 and D3).
The constants are crude: termwise absolute values give limits 220/9 and 1652/3. The exact values at n <= 10 are 0.4-4 and up to 106 (at n=6).

## Not proved / caveats
- r129a's (I_j) is not proved: there is no bound on E[R phi_j(T)] for the Stein remainder R. It was only a means to these cumulant bounds,
  and the cumulant bounds are now obtained without it.
- Nothing here bears on (Z_R) or on the zero-free disc |x-1| <= cn/L. This gives the Taylor data at u=0 (k = 3, 4) only.
- kappa_k for k >= 5 is not attempted. The same method needs the 5-edge type counts (C5 and more) and E#C5 etc. to the matching precision.
- The constants 30/600 and n0 = 400/900 are not optimised. Exact data alone could not show the n-scaling. The proof does not rely on that data.
- The type-count formulas are proved by the counting arguments above. The brute-force check is a consistency test, not the proof.

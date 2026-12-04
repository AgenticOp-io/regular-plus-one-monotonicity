# r161: does the cycle-expansion step for (L_d) hold? (2026-12-04)

Verdict: **PARTIAL.** The McKay-enumeration half holds as a citation-level reduction (range d = o(n^{2/5}(log n)^{-1/5})).
The cycle-expansion (flatness) half is a heuristic that passes a consistency check; it is not proved and no MC was run.
Inputs: r154 sec 1, 2, 3(d); r156 (GIM Thm 2.2). r153/r155 are about BIM25 (upper half) and were not needed. r159 left nothing.
main.tex has no (L_d) statement (grep "L_d" empty), so no status fix is needed.

## What holds (modulo McKay85 as quoted via Gao21 Thm 14, not read at source)
nu_d^-(G) = sum_{Y<=G} P(Y)/N^+(Y). For typical Y, g = d - deg_Y has Delta(g) ~ C' sqrt(d log n), Delta(Y) <= d, m = eps d n/2.
McKay's formula for N^+(Y) has relative error O(Delta_hat^2/m) = O(d^{5/2}(log n)^{1/2}/n) with Delta_hat ~ Delta(g)Delta(Y) (the
cross term dominates). That is o(1) uniformly on typical Y iff d = o(n^{2/5}(log n)^{-1/5}). A uniform (1+o(1)) factor on 1/N^+(Y)
is harmless for TV, so only the main term matters. Atypical Y (degree deviations beyond C' sqrt(d log n)) have probability n^{-omega(1)}.

## What is missing (exactly one estimate)
**(F) L1(mu_d)-flatness of H(G) := E_{Y|G}[ W(Y) ]**, where Y is the q-percolation of G, q = p-/(d/n) ~ 1-eps, and W(Y) is McKay's
explicit main term 1/[ prod g_i! x exp(-lambda - lambda^2 - mu_Y) x (m-dependent factor) ]. Needed: E_mu |H/E_mu H - 1| -> 0.
Pieces:
1. m-dependent factor and edge count |Y|: depend on G only through |Y| ~ Bin(nd/2, q); G-independent. Fine.
2. prod g_i!: deg_Y(v) is Bin(d,q) for every G; vertices interact only through shared edges. This is where G enters (cycle terms).
3. mu_Y (sum over Y-edges of g_i g_j/2m-type terms) and lambda terms: first-order in local statistics of Y; need their G-dependence
   (they involve edge-adjacent pairs and triangles of G).
Heuristic size (not proved): per-edge correlation rho ~ 1/(eps d) at slack eps d; G has ~ d^j/(2j) j-cycles with fluctuation
sqrt(d^j/2j); so the j-cycle tilt has sd ~ (eps^2 d)^{-j/2}, chi^2 ~ sum_{j>=3} (eps^2 d)^{-j}/(2j) = O((C^2 log n)^{-3}) -> 0.
Loops j=1,2 are G-independent (regular, simple). This matches r154 sec 2 and says (F) is plausible with polylog rate.
Not covered by the heuristic: (a) g_i! is non-Gaussian, so a loop expansion needs a controlled cumulant bound (Taylor of log g! at slack
eps d needs eps d >> sqrt(d log n), true for eps = C sqrt(log n/d), C large); (b) cycle counts of G must be controlled in L2 under mu_d, i.e.
the same d^j/(2j) cycle-count moments for j up to ~log n / loglog n, known for fixed j (McKay-Wormald-Wysocka) but needed for growing j
or truncated by the geometric decay (eps^2 d)^{-j}; the truncation point j0 with (C^2 log n)^{-j0/2} = n^{-c} is j0 ~ log n/loglog n,
beyond the usual fixed-j results; (c) tail cases where mu_d(G) has atypical cycle structure.

## Recommendation
Treat (L_d) for d << n^{2/5}(log n)^{-1/5} as "reduced to (F)". (F) is a loop-expansion problem for a vertex-edge model on G, one round,
with the cheap MC check from r154 sec 5 first (E_Y of W for random d-regular G at moderate n,d; look for spread ~ (eps^2 d)^{-3/2}).
Above n^{2/5} nothing: the McKay error term is not small. This gives half of Q only; the upper half (U_k) stays open.
Not checked: McKay85 at source, any numerics, the exact form of lambda, mu_Y in Thm 14.

# v2.0 status

Bar is 2.0. v1.0 is sent.

## Closed (named)

- **factor-moment** (Theorem factor-moment): every linear host with
  \(n^{1/2}=o(L)=o(n)\) and \(\min(L,D-L)=\omega(n^{1/3})\).
- **factor-rate** (Theorem factor-rate / former Conjecture factor-rate):
  complementary, dense-host, linear length, and \(n^{3/4}=o(L)\).
- **factor-rate-mid** (Theorem factor-rate-mid-fail): residue
  \(287(1-\lambda)/(216\lambda\,na)\).
- **long-step** (Theorem long-step / long-step-all).
- **unconstrained residual** (Theorem residual-unconstrained).
- **residual-moment** (Theorem residual-moment): matchings \(m=1\) on the
  McKay scale \(\delta(d+\delta)^2/n=o(1)\). The extension to
  \(1<m=o(\sqrt\delta)\) was withdrawn: the uniform-overlap factor
  \(1+O(K/\delta)\) does not control the second moment
  (Proposition overlap-mass). That range is part of
  Conjecture residual-factor-sharp.

## Open (named)

- **residual-moment-bim** (Conjecture residual-moment-bim): BIM length
  \(m=\Theta\sqrt{d\log n}\) with \(m/\sqrt\delta\to\infty\). Needs sparse MLLT /
  residual-law comparison (Proposition residual-two-gaps).
  Proposition bim-residual-scale: formal package scale
  \(\Theta(n/(\delta m))\) (conditional on residue persistence).
  Proposition package-not-persist: that residue cannot persist at \(m=1\),
  since matching variance is \(1/(6\delta^3)\to0\) while \(\Theta(n/\delta)\to\infty\).
  Proposition mllt-vanishing-margin: linear-margin weights degrade to
  \(\Theta(\lambda)\) as \(\lambda\to0\), so Theorem mllt-sparse does not transfer.
- **config-split**: open. Selection (iii) only on single orbits
  \(D\in\{1,n-2\}\). Proposition iii-two-sided:
  \(a-c_n=I_{\mathrm{low}}-I_{\mathrm{surv}}\); on \(n=6\) two-sided is
  \(0.019\,c_n\) (C₆) vs pointwise \(1.15\,c_n\); on \(n=8\) MC,
  \(C_5\cup C_3\) still \(\approx 0.09\,c_n\) below the mean.
- **Q**: open; conditional on BIM Conjecture 1.3 (Theorem process-to-Q).

## Also closed (strengthening / obstruction)

- **cycle-first-order** (Proposition cycle-first-order, 2026-11-19): for fixed D,
  \(\EE C_k=(D-1)^k/(2k)(1+f_1(k)/n+O(n^{-2}))\),
  \(f_1(k)=k(D(5-k)+2k-8)/(2D)\), with \(f_1(4)=2\). This settles the k=4 part of
  (R2\*) at fixed degree. The growing-D case is still open
  (`v2/notes/r25_lemma_L1.md`). r29 (`v2/notes/r29_growing_D_proof.md`): attempt, no new range proved; missing lemma L1' (uniform-in-D local variation of ln P(simple) to O(D/n^2)). r27 (`v2/notes/r27_growing_D.md`) is heuristic:
  the D^2/n^2 terms of ln R cancel for every host, and the same bookkeeping matches the
  exact edge and P3 probabilities. Conjecture: the same f1 holds with error
  O((D+k^2)/n^2) for D = o(n). A proof needs a log/cluster expansion or second-order
  switchings; the Bonferroni route only reaches D <= c sqrt(log n).
  r28 (`v2/notes/r28_growing_D_exact.md`) is exact numerical evidence for k=4, D=3..8:
  f1=2.000(2), and the 1/n^2 coefficient is c(D)~4, flat in D. That is stronger than O(D).

- **peel-second-moment-third** (two-sided sandwich): Lemmas avoid-overlap
  (factor case) and decomp-overlap are two-sided; Theorem
  peel-second-moment-third is now
  \(\exp(\pm C(L^3+1)/n)\) rather than a one-sided upper bound.
  Range still \(L=o(n^{1/3})\) for variance \(\to0\); the gap remains the
  averaged cubic (Proposition peel-cubic-gap).
- **package-not-persist** (Proposition package-not-persist): mid-window
  five-package residue cannot persist at matching length on sparse hosts.

## Rounds r40-r41 (2026-11-21; main.tex Remark rounds-r40-r41; all SKETCH)
- **SKETCH** r40: E3 with fresh weight (D^2-1)/4 and bundle-level free sites; r30 range
  D<=c(ln n)^{1/4} -> D<=sqrt(ln n)-4 ln ln n-O(1). Conditional on unrechecked r30/r38 items.
  sqrt(ln n) is intrinsic to absolute-value Bonferroni. Numerics reproduce (`scripts/r40_E3_check.py`).
- **SKETCH** r41: a-priori tail P(m_j>=CL^2)<=e^{-cL^2} via one-step switching + mgf; only the
  one-step bound is proof-grade. Closes r36 gap 1 at sketch level; gaps 2-4 OPEN.
  r45 (numerics): gap 3 backward map contractive; r45's L^6/n^2 total shift (=> n^{1/3}) double-counted the m-factor. r46 recount: slope error ~0.37/n^2 per step, total ~0.083 L^4/n^2 = o(1) for L=o(n^{1/2}), k<=2 clusters only; k=3 clusters (gap 2): r48 numerics (tree-like, mean overlap, x=2) give backward-map shift ~-0.031 L^5/n^3 and direct term ~L^4/(12 n^2), both o(1) for L=o(n^{1/2}); the feared n^{2/5} cap is not seen; k>=4, overlap fluctuations, rigorous signed KP still open (`notes/r45.md`, `r46.md`, `r48.md`). r47: Stein/Janson/Bethe reduce to L1'; all-edge zero-free interpolation fails numerically (`notes/r47.md`). r51: no route closes gap 2; N_j log-concave for D=3..5, n<=10 (not zero-freeness); dead ends in `notes/r51.md`. r50 (numerics, exact enumeration, small n<=130, single-factor proxy): per-factor cumulants c_k ~ n^{-(k-1)} through k=4 (exponents -1.15,-2.03,-3.04); overlap fluctuations act mainly on c_2, c_3/c_4 stable (2-7%); triangle-rich hosts change constants 2-4x, not order; large x (y=5) degrades hierarchy; L-exponent of c_3,c_4 not extractable; nothing proved (`notes/r50.md`). r49 (numerics, exact): Re z<=0 zero-freeness of P_H checked at n=8,9,10, D=3,4,5 on cycle/path hosts: no counterexample (max Re -0.109, nearest root to 1 >=1.11); but the claim is FALSE for D=2 and complement D=n-3 (Hamiltonian-cycle host, Re up to 3.9; r47 omitted that host) (`notes/r49.md`).
  Numerics reproduce (`scripts/r41_tail_and_x.py`; MC values vary by seed).

## Rounds r32-r38 (2026-11-21; see main.tex Remarks rounds-r32-r38, weak-law-false)

- **PROVED** r32: S1 collision/Bonferroni bound uniform in D (`notes/r32_S1_proof.md`).
  Range D <= c(ln n)^{1/4} not shrunk; binding e^{O(D^4)} is E3's site weight, untouched.
  r37: weak law <=> TV(P,P*)->0 (bounded convergence).
- **SKETCH** r38: L1 for D-regular / D-2-on-k classes via termwise Lipschitz from S1; r30 now
  rests on E3 only (E3 not re-proved; only defect-0 part numerically checked). Range unchanged.
  r35: t3 = O(L^3/n^3) under nu_L (switching) and unconditioned (R2*) on L=o(n^{1/2}).
  r36: exact one-factor identity (proved); 2nd-order cluster expansion, L^3/n is a deterministic
  coefficient matching kappa_2, residual O(L^4/n^2) (numerics, x=2 only).
  r44 correction: q_k=n^{-k}e^{phi(k)}, phi=k^2/n+psi(k), NOT product-form; plain Kotecky-Preiss does not apply
  (sketch). Gaussian-decoupling attempt on gap 2 did not close it (`notes/r44.md`); gaps 2-4 OPEN.
- **FALSE (sketch, pairing level)** r37: weak law Z/E[Z|G,deg R=g]->1 fails; Lambda shift = sqrt K,
  TV->1. Lemma avoid-G-host / residual-moment-bim in degree-conditioned form cannot be proved as
  stated; repaired target Z/E[Z|G,g,Q(H)] untouched. r33 K formula had m role-swapped; corrected
  (conclusion K/delta^2->inf stands). Simple-graph transfer not done.
- **OPEN** (R2*) past n^{1/3}: r36 gaps (overlap tail for linearisation, signed KP constants,
  recursion error propagation, kappa_k k>=3). r34: L1' (arbitrary d, D<=n^c) open; routes:
  differentiable Isaev-McKay, KP cluster expansion on D<=c n^{1/4}.

## Also open (not named)

- Peel second moment past \(n^{1/3}\) (Proposition peel-cubic-gap /
  peel-transfer-threshold). Containment and decomposition overlap are both
  two-sided; the gap remains the averaged \(O(L^3/n)\) after quadratic
  cancellation.
- Lower tail of the matching count \(Y\) (blocked routes unchanged).
- Residual-moment past McKay scale \(\delta(d+\delta)^2/n\not\to0\).

## Next

1. **Mostly closed 2026-11-11**: Theorem growing-degree-factor gives
   relvar -> 0 for every m with delta^3=o(n), min(m,delta-m)^7=o(delta^2 n),
   min(m,delta-m) <= (1/2-c) delta (covers the BIM range on the McKay
   scale). Still open there: the rate itself, the band m ~ delta/2, nearly
   regular hosts, and the residual-law comparison.
   Original item: prove Conjecture residual-factor-sharp (rate \(O(m^2/\delta^3)\), length
   \(m=o(\delta^{3/2})\), including the withdrawn range \(m=o(\sqrt\delta)\)):
   Laplace at overlap \(K\sim nm^2/(2\delta)\), not at the uniform mean
   \(\Theta(m^2)\). The switching bound \(O(\ell/(mn)+m/n)\) accumulates to
   \(\exp(O(nm^3/\delta^2))\) on that overlap and does not tend to \(1\) for
   \(m\ge 2\) (Proposition switching-sparse-mode). At BIM scales
   \(m^2/\delta^3=\Theta(1/d)\to0\) (Proposition residual-sharp-bim).
   **Fixed degree closed** (Theorem fixed-degree-factor): for fixed
   \(\delta\ge3\) and every \(1\le m\le\delta-1\), relvar \(\to
   \exp(\sum_{k\ge3}x^k/(2k))-1\), \(x=1/(\delta-1)\), the matching limit,
   \(m\)-free. The pairing second moment is an exact 1-D hypergeometric sum
   (Lemma factor-one-dim), so there is no overlap-window problem. The gap
   left for \(\delta\to\infty\) is the passage from the pairing to the simple
   graph at relative error \(o(\delta^{-3})\) (Remark fixed-degree-sharp).
   The one-dimensional overlap sum does not determine the McKay weight for
   \(m\ge 2\): \(\lambda\) depends on \(\sum(a_v-\bar a)^2\), and at the mean
   profile the linear shift of \(\lambda^2\) is \(m^2/(2\delta)+O(\delta^{-2})\)
   (Proposition overlap-not-weight). That is not yet a conditional-on-\(A\)
   estimate. At \(m=1\) the exponent at overlap \(1/\delta\) is exactly the
   loop and double-edge correction (Proposition mode-phi).
2. Tilt comparison under \(\mu_D\) / orbit-flat inverse counts → config-split.
3. Cancel the averaged cubic in the two-sided containment ratio → peel
   past \(n^{1/3}\).

See `PROGRAM.md` for the full closed/blocked ledger.

- r55 (sketch): k>=3 cluster remainder at fixed t<=2/n has explicit constants (Penrose tree bound, |R3|<=71.4 w^3 L^3/(n^2(1-rho0))), exact numerics on disjoint K_{L+1} hosts. Tail t>2/n and Gamma-cumulant step still unproved; gap 2 OPEN.
- r56: lemma (M) NOT proved; exact DP to n=40 shows err ~ n^-2, ~linear in D (consistent with O(D/n^2)). Finite check only; L1' OPEN.
- r57: gap 2 tail t>2/n PROVED with explicit constants (T<=e^{omega L-0.027n}+n e^{-0.2n}, checked); Gamma-cumulant step reduced to kappa_j(1/chi2) bounds + one mgf estimate (kappa2,3,4 exact, verified), only L=o(n^{5/12}) plausible via 4th order; gap 2 still OPEN. notes/r57.md
- r58: no progress. Read STATUS.md only; no new route tried, nothing proved or computed. R2* and L1' (M) remain OPEN exactly as in r55/r56.
- r61: pure-case Gamma step PROVED for L=o(sqrt n) with error O(L^3 n^-3/2) via strong log-concavity on (0,4/(3n+6)] + Herbst (no zero-free disc); sharp L^3/n^2 still only r59b; H1/Penrose constants, gaps 1/3/4 untouched; gap 2 OPEN. notes/r61.md
- r61b: no progress on (M): no derivation of the r59 closed form, no uniform remainder bound; honest account in notes/r61b.md. (M), L1', R2* OPEN.
- r62: (M) at B=2 on a D-regular base PROVED for all D<=n/(16e), error <= C D/n^2 with C absolute, via the exact switching identity N(d+e_u-e_v)/N(d)=E_d[(d_v-K)/(d_u+1-K)], K=codeg(u,v)+1{uv}, plus factorial-moment bounds on K. Fixed-D constant derived: n^2 err -> -(D+1/2-1/D). r59's -(13D-1)/12 is right only at D=3,4. Non-regular bases, M-changing steps and full L1' still OPEN. notes/r62.md
- r63: r61's rate does NOT suffice (total L^4 n^-3/2 => only L=o(n^{3/8})). Sharp tilted |kappa3|<=4205 n^-5 PROVED by an elementary integration-by-parts lemma on J=[3/(4n),5/(4n)] (no Herbst, no zero-free disc). Gap 2 assembled (r52+r55+r57+r60+r63): |ln Z-F2|<=(125w^3+50w^2e^{2w^2})Lam^3/n^2 for Lam<=sqrt n, n>=6e4 w^2, PROVED modulo quoted Penrose/Mayer; c0 assumption removed; hand constants, not refereed. Per-factor form only; gaps 1/3/4, R2*, L1' OPEN; (M) see r62. notes/r63.md
- r83: second, independent proof of the pure Gamma step: Cauchy/Schwarz on K=ln E[e^{zt};|X|<=1/2], |z|<=N sqrt(n)/4: |K-K0-K1 z-K2 z^2/2|<=1750|z|^3/n^5 (PROVED, hand constants, n>=400), all orders, L<=sqrt(n)/2; exact numerics n=400..6400 (bound ~600x loose, true remainder = kappa3 s^3/6). The task premise 'Gamma step open' was stale: r63 already closes it; r83 does not change the assembly. Nonlinear Theta part not re-derived. notes/r83_gamma_cauchy.md
- r64: r62 identity checked on two non-regular bases (bijection is degree-sequence-free); M-changing step needs a different switch. notes/r64.md
- r65: CORRECTED by r66b. Its two-switch identity P(B)=P(A)rho omitted z_w=P(B,K=d_v); correct form P(B)=P(A)rho+z_w (brute force n<=8, 997 triples). One regular-base step: p''=(D-1)^2/(D(n-2))(1+theta), |theta|<=~1000/n crude, relies on r62 Lemma A + z sketch. The stale "O(D/n^2) of (M) is false" remark is replaced in main.tex (rem:rounds-r62-r68).
- r66: r65 excess = step-change of McKay-Wormald G1 at leading order; with G0+G1 the one-step error is O(D/n^2+D^3/n^3) (modulo r65 constants).
- r66a: D^2/n^2 per M-changing step suffices for the k-cycle statement when D=o(sqrt n), CONDITIONAL on (H),(H0). r66b: non-regular M-changing step blocked (base marginal only to relative 1/n, true -0.7/n gap).
- r67a: (H) PROVED for the k-cycle path, error C(D^2+kD)/n^2 per step, crude constants. r67b: (M)/L1' PROVED on near-regular bases (D/2+1<=d_i<=D, 12<=D<=n/600) via Euler identity + corrected 2-switch; hand constants, DP check n<=32.
- r67c/r68_verified: Theorem (main.tex thm:kcycle-r68): k>=3, 3<=D<=n/(10k), n>=100k^2+1000k: E C_k=(D-1)^k/(2k)(1+f1/n+eps), f1=k(D(5-k)+2k-8)/(2D), |eps|<=(0.36k^4+9.6k^3+365k^2+1.4e4 kD)/n^2. Bypasses (M): no ratios, no H/H0. (superseded by r69/r74/r75 below: T, Zs now proved; Lemma A' brute-forced;) (M) as 4th-cumulant is bypassed, NOT proved; not refereed externally.
- r69: r68 tail constants T=129.6, Zs=66.355 PROVED in closed form for all n (j=2 terms are 1.0368 D^3 with D<=5/4; j>=3 terms <= h(j), decreasing, h(3)<40); Lemma A' switching brute-forced (148 instances, n=8,9). Only remaining non-rigor in thm:kcycle-r68: sec 4 constants are single-pass hand arithmetic. notes/r69.md
- r74: T=129.6, Zs=66.3552 PROVED analytically (exact for all n in regime; closed form, h decreasing, h(3)<40); exact-rational script. notes/r74_tail_constants.md
- r75: Lemma A' brute-force checked (20 runs, 376 instances, n<=9, counting steps only; final inequality vacuous at n<=9). Constants re-derived exactly: all fine except omitted cross term (corrected 0.53k^4+10.5k^3, r73). kD coefficient stated as 1.41e4 (1.4e4 margin only 0.24 with exact Zs, fails with Zs=66.4). STILL UNVERIFIED: r68 sec 4(e),(g) constants (13.8k+18D, 85D, 4.2T, 8.5Zs, 1260D, 82.4T, totals 7.1k^2+327k, 1270, 8.6, 84). notes/r75_check.md
- r76: r68 sec 4(e),(g) constants re-derived exactly (scripts/r76_sec4eg_exact.py). As written 153k, 1260D, 1270D do NOT hold as summed (rounding / wasteful 100/n step); true bounds hold with corrected pieces (147.87k, 1195.5D, 1207.6D). Derived c_D=12120.5, 1.1c_D=13332.5, so the theorem's 1.41e4 kD coefficient is safe. Still taken as given: 2.1b^2, 2.1b(lam+b), 3.7k+150, q expansion, sec 4(c) 3.74/4.7, step constants 100/n, 150. notes/r76_sec4eg.md
- r76: Lemma A' final inequality proved in regime k>=3, 3<=D<=n/(10k), n>=100k^2+1000k (den>=0.9nD, b=1.2D/n<=0.04); assumes |H0|<=2D+2 and base deficit bounds from r68, not re-checked at every use. notes/r76_lemmaA_regime.md
- r76: r67b extended to bases with degree-1/2 vertices (switch at larger-degree endpoint): theta=O((1+sbar)D/n^2) if max(d_u,d_v)>=3 and D^2<=n (or >=2+log2 D); else only O(sbar D/n^2+D^2/n^2). OPEN: both degrees<=2 at D/n^2 (Lam^2 term real), s=3 with D>sqrt n, M-changing step vs d(G0+G1) (DP n<=32 only), M-preserving low-degree steps. r67b orientation false at degree-1 switch vertex; r62 identity has a boundary term, zero on regular bases (r62 stands). Crude constants, unrefereed. notes/r76.md
- r77: the inputs r76 took as given are now derived (2.1b^2, 2.1b(lam+b), sec 4(c) 3.74/4.7 via an exact identity, q expansion, first-run |delta-a_v/d_v|<=48.67/n, |eps_us|<=(3.653k+72.2)/n, R_sigma) with sharper constants; scripts/r77_inputs.py. r76's 8/n for the (delta-a_v/d_v)q term was NOT proved (main part only): corrected e3 D-coeff 1236.2, theta_D 1248.7<=1270, c_D=12162.5, 1.1c_D=13378.7<=1.41e4, theorem coefficient unchanged. Text's 1.04 is 1.0417 (harmless). Still open: Lemma A' (n<=9 brute force only), P(K>=m)<=2lam^m/m!, sec 4(d) constants, no external referee. notes/r77_inputs.md
- r80: Lemma A' counting step PROVED for all n (switching injection; not just n<=9) and moment bound P(K>=m)<=E(K)_m/m!<=2 lam^m/m! PROVED for all m, all n in R, unconditioned base law (E(K)_m<=lam^m(1+m/(1.2D)), m>D trivial). NOT covered: conditioned P(K>=m|A) / law Q (r76/r77 factors), base hypotheses M>=nD-2k, |F_s|<=2 inherited; sec 4(d) constants and T/Zs untouched. scripts/r80_moment_bound.py, notes/r80_moment_bound.md
- r82: conditioned bounds and base hypotheses PROVED. (1) Base hypotheses M>=nD-2k, d_s>=D-2 and |F_s|<=2 are derived: conditioning on a path H is the uniform law on (D-deg_H, F=H). They hold for every chain base beta_j and chain law Q_j (n=8 brute force). (2) GAP found and closed: in first run (f), the Q of p_us with s an interior path vertex has |F_s|=3 and d_s=D-3, outside Lemma L's hypotheses. Lemma A' is re-proved needing only max deg<=D, deficit<=4k and |F|<=3, so P(H|H0)<=b^|H| holds on every law used. (3) Law Q: G->G-uv maps law(G|A) to Q(.|uw out) and preserves K, so E[g(K)|A]<=(25/24)E_Q g(K). This gives E[(K)_m|A]<=(25/24)(1+m/(1.2D))lam^m, P(K>=m|A)<=(275/144)lam^m/m! for all m, and z<=(11/6)b lam^{d_v}/d_v!. The largest conditioning set is 2D. (4) r78 SLIP (repeated in r81): E_Q(K)_2<=lam^2 dropped the 1{vw} term, so r81's "no extra 2" and "smallest 69.12/138.24" are wrong; correct is lam^2(1+5/(3D)). 466/932 still hold (362.88/725.76 crude; true sup 97.92/195.84). Not re-audited: the two-switch identity, r77's other (f) steps, and sec 4(e),(g) bookkeeping. Unrefereed. notes/r82_conditioned.md, scripts/r82_conditioned.py
- r78 (SUPERSEDED by r81/r82: its E_Q(K)_2<=lam^2 dropped the 1{vw} term; 233.28/466.56 are not valid as derived, though 466/932 still hold via r81): sec 4(d) constants 466 and 932 re-derived exactly (scripts/r78_sec4d.py): 233.28 and 466.56 D/n^2 via E_Q(K)_2<=lam^2 (Lemma A') and 25/24; both confirmed. Text's literal 2.08 lam^2 line fails with exact 25/24 (466.56>466, 933.12>932) -- use the derived chain. Tail 18/37.5/75T valid but slack. Still open: Lemma A', moment bound, T/Zs. notes/r78_sec4d.md
- r79 (T/Zs): T=129.6, Zs=66.3552 re-derived by an independent route; they NO LONGER REST ON r74 (r74 stays as a second proof). j=2 gives the sups (attained); j=3..7 exact enumeration at x=1/30 (max 39.83); j>=8 via D<=3j, j^j/j!<3^j: F<2700j*0.432^j<=g(8)=26.2. Inputs: x<=1/30, d_v in [max(2,D-2),D] (r68 sec 2/6), e<3. Exact script v2/scripts/r79_T_Zs.py. Still NOT independent / not covered: the moment bound through which T is used (r80 proves it unconditioned; the conditioned P(K>=m|A) step is r76/r77/r78 territory), the coefficients on T and Zs (r76-r78), Lemma A'. notes/r79_T_Zs.md
- r81 (redone after r82): E[(K)_2|A]<=(25/24)(1+5/(3D))lam^2; 466/932 hold (362.88/725.76 crude; true sup 97.92/195.84 at D=4,d=2). Earlier 69.12/138.24 and 'no extra 2' withdrawn (dropped 1{vw}). scripts/r81_sec4d.py, notes/r81_sec4d.md.
- r87: (R2*) gap 1: a-priori overlap tail PROVED with explicit constants (switching P(S⊂M)<=(n-2s+1-4L')^-s, factorial moments to k<=n/4, tilted truncated mgf; E m_j<=5.3L^2, E m_j^2<=28.2L^4 numerically-evaluated bound, n>=6e4). r41's bad-event worry removed given a pointwise remainder bound (Hypothesis R, NOT proved, gap-2-type). Gaps 3,4 untouched; R2* OPEN. notes/r87_R2star.md, scripts/r87_overlap_tail.py
- r84: corrected two-switch identity P(B)=P(A)rho+z, rho=E[(d_w-K-f)/(d_v-K-g)|A], z=P(B,K+g=d_v) (g=0 for generic w) PROVED for ALL n by an explicit bijection, any base (d,F) with uv,uw not in F; no regime, exchangeability or boundary term beyond z; holds on beta, Q and law(G|A) bases; r65's omission of z confirmed, sec 4(f) form correct. Exact check n<=8 (30313 checks). z/moment bounds not redone (r82). scripts/r84_two_switch.py, notes/r84_two_switch.md
- r85: sec 4(f) re-audited exactly: tau 3.604k/n, b/t 4.091, zeta 18.14/n, |delta-a_v/d_v|<=48.67/n (47.17 with r82 tails), eps_us<=(3.653k+72.2)/n [(3.652k+69.0)/n with r82], R_sigma ok; all stated constants (3.7k+150, 100/n, 20/n) hold, theorem coefficients unchanged. (f) uses only E[K|A] and tails, not E(K)_2, so the r78 slip does not touch it. Two-switch identity taken as given (r84), n=8 brute force consistent. scripts/r85_sec4f.py, notes/r85_sec4f.md
- r86: end-to-end exact assembly of thm:kcycle-r68 (scripts/r86_assembly.py, PASS). Re-audit of sec 4(e),(g): identity k-S_u/D-X=B/D exact; r76/r77 cross term wrongly used |l2|<=2.01/n (omits e3) fixed; r68's |Theta|<=1.01k theta_max false at the corner, now y/(1-y), Phi=1.08; the 18x factor on the a_vR2 tail removed ((K)_2/(d(d-1)(d-K))<=1) so c_D 12162->2781. Final n^2|eps|<=0.351k^4+7.51k^3+327.9k^2+3005kD, statement's 0.53/10.5/365/1.41e4 stand. Theorem proved modulo hand proofs in r77/r82/r84/r85, unrefereed. notes/r86_assembly.md
- r90: (R2*) gap 4 reduced exactly to one zero-free disc. PROVED: uniform-in-k bounds |kappa_k|<=k!B/R^k <=> E x^T zero-free on |x-1|<R (Caratheodory |kappa_k|/k!<=2A(R)/R^k); Lemma P for ALL k: E C(T,k)<=(eL^2/2)^k/k!/P(D), A(R)<=eRL^2/2+Lambda_D, Lambda_D<=L(L+1)/2 log n+L(L-1) (Dirac-greedy; avoids r87's sequential model, which is not nu_L's conditional law). Hence (Z_R) => |kappa_k|<=k!(eRL^2+2Lambda_D)/R^k and |R_tail|<=eL^2(y-1)^3/R^2+..., o(1) iff R=omega(L+(L^2 log n)^{1/3}); R=cn/L gives k!c^-k L^{k+1}/n^{k-1} and O(L^4/n^2). L=1 exact: kappa_k = cumulants of 1/(2 Beta((n+1)/2,1/2)). NUMERICS n<=10: nearest zero rho~0.40-0.45 n/L (L=1: 0.28n, n<=80) -> uniform route reaches exactly L=o(sqrt n). OPEN: (Z_R) itself (Lee-Yang type), tilted-kappa3 Taylor route not tried. notes/r90_gap4.md, scripts/r90_gap4.py
- r88: Hypothesis R PROVED (stronger: B=0) for y in [1/2,3], n>=1e6, L<=sqrt(n)/2, all m<=nL/2: |eps_j(m)|<=270 L m/n^2, via one-edge weighted switching identity p*E[S|e in M]=(1-p)(1-delta) (exact, brute-forced n=10,12), no cluster expansion; r87 integration then gives O((L^4+L^2 ln n)/n^2). Caveat: F0-independence of the m=0 reference (r36 s2) NOT shown; A0 grid evaluation numeric. notes/r88_hypR.md, scripts/r88_hypR.py
- r89: (R2*) gap 3 PROVED as error propagation: exposure identity ln E[x^T]=sum g_j(y_j)+ln E_Q[e^{sum eps_j}] is exact for ANY deterministic slopes (brute force n=8); Lemma P (Gronwall): slope change delta shifts the output by <=F y_max delta L(L-1)/2 e^{y_max L/(n-1)}, F<=kappa^ L/2 (tilted switching, true g_j). Second-order vs leading slope: delta<=q2[AL(sigma+2A)+3A^2/2]=O(L/n^2) for ANY overlap configuration, so shift <=C(x)L^4/n^2, C(2)=4.04 (1.35 uniform profile), C_*=98.3 on x in [1/2,3], n>=4e4, L<=sqrt(n)/2. O(L^4/n^2) is true and sharp: x=2 constant 1/6 (r46 proxy 1/12, reproduced). Second-order gamma is NOT an input; with gamma=gamma0 the remainder eps_j is r88 (proved) plus the F0/U-dependence of the m=0 reference (r88 caveat, gap 2, open). notes/r89_gap3.md, scripts/r89_gap3.py
- r112: prop:peel-cubic-cancels promoted to thm:peel-second-moment-sqrt (EP^2/(EP)^2<=exp(C L^2/n), L<=sqrt(n)/(3w), n>=n_*(c)) + cor:peel-flat-sqrt (ordered peel O(L/n) past n^{1/3}); A,B,psi derivatives, kappa_2, cubic cancellation proved exactly, L=1 R2* proved; NOT re-derived: uniformity of the [IM25] Thm 2.5 cumulant comparison over every pair F1,F2 (S_n-averaged as quoted, same gap as thm:peel-second-moment-third), n_IM(c) not explicit. notes/r112_peel.md, scripts/r112_peel.py
- r113: config-split PARTIAL, no proof/refutation. Statement depends on the black-box sandwich law of G|X; canonical peel (G uniform d-factor of X) has G-marginal != mu_d (K_6: TV 1/7 at d=3), so it is not the sandwich model. Exact K_6 TV(L,mu_D): (1,1) 1/7, (1,2) .030/.034, (2,1) .055/.050 (p=1/2,2/3); D=4 trivially 0. Needs items (iii)+Z_d asymptotic flatness; no range proved. scripts/r113_config_split.py, notes/r113_config_split.md
- r114: residual-factor-sharp m>1 PARTIAL. PROVED (conditional on Gao20 Thm 6, which the conjecture assumes): Thm growing-degree-gao, relvar->0 for L*D^2=o(n), L*^7=o(D^2 n), L*<=(1/2-c)D. This replaces D^3=o(n): D=o(n^{1/2}) at bounded L*, and D=o(n^{2/5}) at L*=O(sqrt D), so it covers the conjecture whenever its own delta^2 m/n->0. Method: P(S) cancels exactly through P_R=P(S)P(X in G)/main(X) (exhaustive check, n<=8); the R/R' steps use the r2 sequential-Gao Prop seq-gao (now in main.tex), with error L D^2/n; the window is (L+sqrt log n) sd, using a uniform bound Phi<=Phi0+O(L^2). OPEN: the rate m^2/delta^3; delta^2 m>~n (black-box Gao error, attained per edge, which would need Conj B); the band m~delta/2; near-regular hosts. Unrefereed. notes/r114_residual_sharp.md, scripts/r114_residual_sharp.py
- r115: residual-moment-bim REFUTED for Bernoulli(p) residual: Var(Z|G) >= Var(E[Z|G,k]), E[Z|k]=F(C)(k)_j/(N)_j exact, relvar>=exp(Theta(n m^2/delta))-1 -> inf; true peel law (1/N-tilt of Bernoulli) not decided, heuristic says same. scripts/r115_bim.py, notes/r115_bim.md
- r116: IM25 Thm 2.5 cumulant comparison is POINTWISE in (F1,F2): its S_n-average is over index relabellings of one fixed covariance array (row-sum O(L) bounds suffice), not over hosts; r112 gap on uniformity closed, wording fixed in main.tex; n_IM(c) still not explicit (IM25 gives only O()); exact n=8 check. notes/r116_im25_uniform.md, scripts/r116_im25_uniform.py
- r118: residual-moment-bim for true peel law PARTIAL: Bernoulli refuted (r115), peel law undecided; exact n<=8 shows 1/N tilt lowers Var(k|G) but not to 0, r115 identity inexact under tilt (dev .3-.8); k-conditioning insufficient (heuristic), exact-degree form is the repair. Remark added to main.tex. scripts/r118_bim_peel.py, notes/r118_bim_peel.md
- r120: kappa_3/kappa_4 via exchangeable pair PARTIAL: heat-bath pair on F2 exact-exchangeable, x^T pair identity verified exactly (n<=8); factorial cumulants exact n<=10 consistent with C L^{k+1}/n^{k-1} (C~1-30) but n too small; NO bound on full-state Stein remainder, and Stein controls ordinary (size L^2) not factorial cumulants (size (L/n)^{k-1}L^2), so route likely cannot reach target. notes/r120_kappa_stein.md, scripts/r120_kappa_stein.py
- r119: (Z_R) via stable polynomials REFUTED as a route: P(w) in edge variables is not real stable (support violates matroid exchange), HL only covers vertex part g (r98), Asano/GWS need stability of P, sector argument gives only |arg x|<pi/N; L=1 rho/n -> W(1/e)=0.2785 (exact saddle + roots n<=120, nearest zeros nonreal), f_CM rho L/n ~ .40-.45 for L=2..4 up to n=40 (no n/L^2 collapse seen, but n/L^2 small). notes/r119_zr_stable.md, scripts/r119_zr_stable.py
- r121: zero scaling of E x^T PARTIAL (numerical, on proxy f_CM): MC of T cannot resolve the zero (kappa_k/k! ~ (L/n)^k below noise); exact nearest zero of f_CM n<=64 (L<=2), 32 (L=3), 24 (L=4,5): rho L/n flat in n (.45 L=2,3; .40,.37,.34 for L=4,5,6), rho L^2/n rises 0.9->2.0, so n/L not n/L^2; exact f unchecked n>10. scripts/r121_zero_scaling.py, notes/r121_zero_scaling.md
- r122: (Z2) PARTIAL. SSC: delta_k=(-1/(D-1))^k exactly (transfer matrix), E Z_d^2/(EZ_d)^2 -> exp(S), S=sum_{k>=3}(D-1)^-k/(2k)=1/(6D^3)+..: nonzero at fixed D (1.0347 at D=3) but ->0 as d->inf, so cycles do not refute (Z2); config-model limit (1-x)^-1/2 verified exactly n<=200; nu_D n=6 exact/n=8 MC ~ mu_D. Missing: SSC for D->inf (all overlaps) and L^2 transfer mu_D->nu_D (iii'_D). scripts/r122_z2_ssc.py, notes/r122_z2_ssc.md
- r125: explicit n0 for thm:peel-second-moment-sqrt PARTIAL: n_0(Y)=max(1e6,6e4w^2,4000Y^3) tabulated (c=1/3: 1.5e6); n_IM enters only via C' of IM25 Thm 2.5 error, n_*=n_0 if C'<~6e5 (c=1/2); C' itself NOT bounded (needs redoing IM25 Fourier proof). scripts/r125_peel_n0.py, notes/r125_peel_n0.md
- r124: residual-moment-bim peel law PARTIAL (numerical): MCMC with exact N, n<=16 d=3 p=.3: Var(k|G)/(|C|q(1-q)) ~ 0.7-1, no pinning, so literal conjecture looks false for peel law too; not proved, n~40 unreachable (exact N DP), not BIM regime. scripts/r124_bim_mc.py, notes/r124_bim_mc.md
- r123: residual-factor-sharp via Liebenau-Wormald PARTIAL (negative): LW counts only on K_n (formula checked exactly d=3,4 n<=12, ratio .95->.98) but the need is P(X in G) on K_n minus X; that depends on structure beyond degrees (C6 vs 2 triangles, same degrees: rel gap 3.9e-4 n=10, 1.2e-4 n=12), so LW cannot replace Gao20 Thm 6; m D^2/n barrier and r114 range unchanged. scripts/r123_residual_lw.py, notes/r123_residual_lw.md
- r128: (Z_R) via proxy PARTIAL. PROVED: Lemma GWS-split rho(sum a_k b_k C(D,k)u^k)>=rho(A)rho(B) (disc GWS, no real-rootedness); g = hard-core gas on slot conflict graph (Delta+1<=L^4+4(n-2)L^3, exact check), q_N = L=1 pgf (rho>=N/10, r92c); hence THEOREM: f_CM zero-free on |x-1|<n^2/(100eL(L+4n-8)) ~ n/(1087L), all L. r103 L-growth = delta1~L(L-1)/n exactly (CM loops); delta2~L(L-1)(L^2-7L+8)/n^2 exact; Rouche vs f_CM (even moment-matched) cannot reach growing L. PROVED reduction: rho(f)>=(N/10)^2 rho(g_Psi), g_Psi = Gamma-gas with weights omega(S)^2, omega=p(S)/(c_k prod(L)_d); OPEN: (G_Psi) zero-free |lambda|<gamma/(nL^3) = multiplicative Lemma K' with cycle-rank decay (L-1)^{-rank} + KP. notes/r128_zr_proxy.md, scripts/r128_zr_proxy.py
- r126: f_CM proxy vs exact E x^T PARTIAL: exact L=2 formula (permutation count of path components; = brute force n<=8) to n=48: coefficient relerr c1~1/n, c2~2/n; nearest zero exact/CM = .83-.84 flat, rho_exact L/n .44->.37, arg~pi. L>=3 unchecked (no exact method past n=8). scripts/r126_proxy_check.py, notes/r126_proxy_check.md
- r127: (Z_R) by polymer/KP PARTIAL: sigma-relabelling gas exact (n<=8), but absolute-value KP ceiling is n/(eL^2) not n/L (majorant Phi(y)=sum C(L-1,c)^2 c! y^c, z*L^2->1/e, e^{cL} at |u|=cn/L); so L<=sqrt(n)/3 unreachable by KP; even n/L^2 needs unproved injectivity decoupling. notes/r127_zr_kp.md, scripts/r127_zr_kp.py
- r133a: rerun of r100, r119-r125 scripts: all 8 PASS (exit 0, own asserts hold; claims not re-verified). notes/r133a_rerun.md
- r130a: D->inf short-cycle ratio PARTIAL: sum lambda_k delta_k^2 <= 1/(6(D-1)^2(D-2)) exactly (rate D^-3); config ratio (1-x)^-1/2 +c(D)/n verified; growing-D SSC theorem NOT proved/cited. scripts/r130a_z2_limit.py, notes/r130a_z2_limit.md
- r129a: r120's missing input stated as (I_j): |E[R phi_j(T)] - forced value| <= C L^{j+1}/n^j with R = exact full-state regression remainder of E[T'-T|A,B] (sec 1 algebra); r63 + Cauchy gives kappa_3=O(L^4/n^2) only IF the open r36 per-factor transfer holds, kappa_4 needs one more order; exact n<=10 test for r129b specified (falsifier included). NOTE ONLY, nothing proved or run. notes/r129a_missing_input.md
- r133c: referee of r121-r125: all PARTIAL verdicts justified; fixed r121 'flat to ~2%' misstatement (L=1 drifts 17%); r124 MC evidence weak (1 chain, no ESS). notes/r133c_referee_r121_r125.md
- r130b: (Z2) PARTIAL. Correction to r122/r130a: the growing-D step is already in main.tex (thm:growing-degree-factor, D^3=o(n); thm:growing-degree-gao under Hyp gao6, L*D^2=o(n); both give E Z^2/(EZ)^2=exp(S)(1+o(1))). With L*=m=Theta(sqrt(d log n)) this covers d=o(n^{2/5}(log n)^{-1/5}), and thm:factor-moment covers linear d. OPEN window: n^{2/5}<~d=o(n). Transfer PROVED as an exact reduction: g=dnu_D/dmu_D=h/E h, E_nu W=E_mu[gW]; given (iii'_D) and relvar_mu->0, (Z2) holds iff (Z/E_mu Z)^2 is UI under nu_D. Sufficient: pointwise (iii), or chi^2=O(1) plus a 4th moment (not proved). Prop R needs only the host-conditional form E_X relvar(Z|X) (0.28-0.74 of relvar_mu at n=6, exact). notes/r130_z2.md, scripts/r130b_z2_transfer.py
- r129b/c: kappa_3, kappa_4 PROVED: |kappa_3|<=30L^4/n^2 (n>=400), |kappa_4|<=600L^5/n^3 (n>=900), 1<=L<=sqrt(n)/3. Route: S_n-invariance gives E C(T,k)=sum_tau (E N_tau(F))^2/N_tau(K_n); L-regularity makes k<=4 type counts affine in #K3,#C4 so kappa_3,kappa_4 are explicit in E#K3, E#C4 (= exact law of T at all n<=10 cases); two-sided single-swap switching gives 0<=E#K3<=dmax, |8E#C4-L^4|<=6L^3; sympy positivity certificates. Stein (I_j) bypassed not proved; (Z_R) untouched; k>=5 not attempted. notes/r129_kappa3.md, scripts/r129b_switch.py
- r131 (iii'_D) dTV(nu_D,mu_D): PARTIAL. MC only n=12,14 D=3 p=1/2, no detectable gap at S=400 (resolution ~0.05); p=1.5D/n gives N=0; no proof. See r131_tv.md.
- r132a/b: (A2) PARTIAL: exact all host classes n<=8 + MC n=10 (R=E_nu(A/alpha-1)^2 ~1e-2, GROWS with n at fixed (d,m) like the TV; no evidence either way for d->inf); Z=0 F must be excluded from (A2) (Rlit 0.13-0.19 at (1,1)); not proved/refuted, CS-can still <= (iii'_D)+(Z2)+(A2). scripts/r132_a2.py, notes/r132_a2.md
- r133b: referee. r100 SOUND WITH FIXES: chain checked line by line; constants polynomial in Y (K_p cubic, A0 ~ (Y-1)(Y^4+6Y^2-4)+(Y-1)^2, C ~ Y^7); no gap-4 input. FLAG F1: A0(Y) for Y>3 is grid only (r110 interval covers Y=3); main.tex Remark r2star-status (ii) scope fixed. r129 SOUND: switching lemma, nu_L peeling, type linearity and the D1-D3 certificates verified; exact box check n<=1e4 gives sup 4.7 (<=30) and 38.8 (<=600). notes/r133b_referee.md, scripts/r133b_check.py
- r136 (Z2) window n^{2/5}<~d=o(n): PARTIAL, no new range. LW/Isaev-McKay lack forbidden-edge counts; interpolation from linear MLLT fails (lambda>=c baked in). Missing estimate (M): second-order Gao subgraph probability with explicit Phi_2 cancelling between X and 2F; conditional gain only to d=o(n^{4/7}). notes/r136_window.md
- r135: nu_D transfer of (Z2) PARTIAL. PROVED: Lemma M ((Z2) iff E_nu Y->1 and E_nu Y^2->1, given relvar_mu->0); Lemma C |E_nu Y-1|<=sqrt(chi2*relvar_mu), so chi2 may grow (o(1/relvar)), TV->0 not needed; Lemma U E_nu W<=relvar+(M-1)sqrt(chi2 relvar)+E_nu[Y^2;Y>M]; Lemma H edge-count factor cancels exactly (E_nu Y^j/E_mu Y^j=E[R_j/R_0|N>=1], 1+chi2 via normalised G(n,M) counts of X1,X2,X1nX2). Exact n=8 D=3,4: chi2~1e-3, E_nu W/relvar 1.03-1.05. OPEN: (R1) chi2=o(1/relvar_mu) (G(n,M) SSC for D-factors), (R2) nu-tail of Y^2 (e.g. 4th moment of Z_d under mu_D). notes/r135_ui.md, scripts/r135_ui.py
- r134 (G_Psi): PARTIAL. No proof. Exact (6,2),(8,2),(6,3): omega(S) is NOT a product over components (defect 0.5-1.4, mean-field |S1||S2|/N coupling, same obstruction as r127), so KP on Gamma cannot work without a mean-field mixture; r128's cycle formula omega(C_l)~1+(-1)^l(L-1)^{1-l} fails at small n (omega(C_3)=0.92 not 0 at (8,2)). (Z_R) unchanged. notes/r134_gpsi.md, scripts/r134_gpsi.py
- r138 (A2): PARTIAL. Exact reverse-peel G-marginal pi(G) ∝ N_m(X\G)*B(G) (size-biased); (A2) reduces to B-flatness + relvar_G N_m -> 0 (= conj:residual-factor-sharp, open) + inverse-mean J=nbar*mean(1/N_m) -> 1 (lower tail, new). v2/notes/r138_a2.md
- r137 (iii'_D): PARTIAL. Exact chi^2_M (fixed edge count, Lemma H) n<=8, D=2,3: 1e-3..1e-8, falls with density, no growth visible at density 1/2; paired-MC estimator at n=10,12 noise 7e-3..4e-2, unresolved (needs control variate/compiled DP). (R1) not proved. v2/notes/r137_iii.md, scripts/r137_iii.py
- r139: F1 PROVED. A0(n,L,Y) <= (101/100)((Y-1)(Y^4+6Y^2-4)+(Y-1)^2) <= 1.2 Y^5 for ALL Y>=3, n>=n0(Y), L<=sqrt(n)/(3(Y-1)): interval box in (1/Y, Y^3/n, Y^2 L/n), 76 v-pieces, r100 side conditions certified too; Y=3 gives 266.043. main.tex Remark r2star-status (ii) updated. notes/r139_a0.md, scripts/r139_a0.py
- r142 (M) cancellation in Gao's error PARTIAL: a smooth D^2/n^2 per-edge error does not cancel enough; it leaves (3/2)kappa m^2 D/n, which is unbounded for d>>(n/log n)^{1/2}, so (M) must be exact second order (exp form e^{-A-B}, kappa=0). The product form would make (Z2) FAIL. Exact 2-matching step: exp-form error 1/(2n^2)-29/(3n^3), D-free; product form D^2/n^2. Correction to r136: (M) alone gives d=o(n^{1/2}/log n) (B-step L^2D/n, class sums L^4/n); n^{4/7} also needs (T) (large-overlap truncation, B-step). Wall n^{2/3} for the four-pairing/McKay method (L^3/n, L^7=o(D^2n), m^3/n). Missing: (M)=second-order Gao switching, (T). scripts/r142_cancel.py, notes/r142_cancel.md
- r140 inverse moment: PARTIAL. Inverse-moment lemma (J->1, chi2->0) NOT proved, and shown NOT NEEDED. PROVED: Lemma S (size bias) dTV(nu,pl) <= (Q(N=0)+E|Y-1|)/2 <= (rv+sqrt rv)/2 for any null host law Q, E_pl[EN/N]=P, E_pl[(EN/N)^2]=J; Lemma T per host dTV(L^can(.|X),Unif) <= (E_U|Zd/Zbar-1| + E_{Unif Omega_d^+}|N_m/nbar-1|)/2 (replaces Prop R's Cauchy-Schwarz; drops (A2), r138 M1/M3, r135 R1/R2). CS-can <= (H1) exact-degree host relvar of D-factors ->0, (H2) mu_D-flatness of N_g(K_n\F), g=deg-D, (N1) host-conditional L1 concentration of N_m(X\G) (<= r138 M2), plus relvar_mu Zd->0 (in main.tex ranges). Exact checks n=6,7 PASS; chain loose at n<=7. notes/r140_inv_moment.md, scripts/r140_inv_moment.py
- r141 (G_Psi) decoupling: PARTIAL. Exact (6,2),(8,2),(6,3): omega != H(k)*prod_C w(C) (class spread up to 1.29 at (8,2), 1.20 at (6,3)); true structure is local weights depending on k via 1/(N-2k). Gaussian mixture gives complex activities and mixture of zero-free is not zero-free. Missing: omega^2 = A(k) prod_C w(C) with A a moment sequence, w KP-summable (large n unchecked). notes/r141_decouple.md, scripts/r141_decouple.py
- r144: check_all 17 PASS/11 FAIL (all Wolfram, no app id); scripts 61/79 exit 0 (2 timeouts, 16 need argv or sibling imports that -I blocks); paper 115pp, 0 undefined/0 multiply-defined/0 dangling \ref. See r144_rerun.md
- r147: external citation audit (notes/r147_citations.md). Gao20 Thm 6, McK11 Thm 1/3/Cor 5/6, IM25 Thm 1.2/1.3/2.4-2.6, Gao21 Thm 14, BIM25 Thm 1.1/Conj 1.3 exist and match. hyp:gao6 uniform/quantified form is added by main.tex (source is asymptotic). BIM25 has NO (log n/d)^{1/3} rate (v1's own derivation; Lemma 8.1 error is C0*mu/log n). IM25 is dense-host only (degree >= tau n). Unverified: McK85 Thm 4.6 (via Gao only), Gao13 Thm 2.1/2.4, IM25 A.1(a), Gao21 eq (8)/Lem 17.
- r143: dependency audit (v2/notes/r143_dependency.md). (Z_R)/gap 4 improve NO main.tex statement (lines 2850, 3047-3052); (Z2),(A2),H1,H2,N1,(M),(T),(iii'_D) are not in main.tex, only gate conj:config-split; peel-sqrt/R2* is linear-degree only and redundant for nesting given thm:long-step/cor:long-step-all; conj:residual-moment-bim likely false. Flagged: 4 theorems with no proof, peel-second-moment-sqrt defers to note, growing-degree-gao needs unpublished hyp:gao6.
- r145: chain config-split => Q AUDIT: no chain. config-split outputs a regular F~mu_D; Q/thm:window need a binomial upper graph, link not stated anywhere (main.tex 8566, 9597 say so); thm:window vacuous; lower half has no route; TV(lambda,mu_d)->0 (iii' at degree d) is an untracked open input; proved-input range empty. Config-split = far route to a regular increment only (adds n^{1/3}<~d<=n^{2/5}). notes/r145_chain_to_Q.md
- r148: prior art AUDIT. BIM25 Thm 1.1 = sandwich at FIXED eps only, no rate stated; Conj 1.3 quoted correctly and open. Nesting known: d->d+1 for d<=n^{1/3} (Gao21), d1<=n^{1/7}/log n any d2 (HLMPW 2505.22875), d2-d1=Omega(d1) (BIM25 cor). So linear-L long step is not new (only L=o(n) is); v1's rate-1/3 sandwich is this repo's own extraction from BIM25's proof, unverified outside, and every G^*_0 statement rests on it. notes/r148_prior_art.md
- r146: is config-split true? AUDIT (numerics + heuristic, nothing proved). All r113-r140 data have d bounded and cannot test it. Exact family D=n-3 to n=40: dTV(nu_D,mu_D) ~ 0.020/D (p=1/2), 0.028/D (p=2/3), falling; near-complete host, not the conjecture's regime. Per-host inputs (A2), (N1), Lemma T term 2 look FALSE in regime: proxy (bipartite, degrees 3/5) Var(log count)/n rises 1.9e-3 -> 3.0e-3 over n=8..20, 90% from the degree-sequence term; regular control 20-40x smaller. Any proof must average over hosts before using flatness. Script re-run by manager, PASS. notes/r146_config_split_truth.md, scripts/r146_truth.py
- r156: sandwich literature survey (notes/r156_sandwich_lit.md). No source gives a rate for the UPPER half (GIM/BIM: o(1) only; GIPG 2510.21472: p^*=8d/n at d<=log^4 n). LOWER half at (log n/d)^{1/3} IS published: GIM 2011.09449 v5 Thm 2.2 (xi n>=d>>xi^{-3}log n, d=o(n)). Next: read GIM Thm 2.6/2.14 (top side) for an explicit xi.
- r155: BIM25 Sec 8/9.2 read from page images (notes/r155_bim25_s8_s9.md). As stated NOT uniform in eps/mu (C chosen after eps,mu,C0). For d>=n^sigma Lemma 8.1's proof is explicit (floors: eta>=~n^-0.01, eta>=c_k eps^{-k/2}log^2 n/sqrt(delta), d>=~k log n/(C0 mu)) so poly-small error is plausible but my own extraction; d<n^sigma still blocked by r151's log^-3 floor. Unverified: Kim-Vu [19], Thm 4.1 conversion, Sec 10 lower half.
- r153: BIM25 lambda floor CHECKED on page images. log^-3 n (6.3/6.12/6.13/6.15) and log^-4 n (6.7/6.9/6.11) floors are stated but never used in any proof (real conditions polynomial, met by the (n log n/m)^{1/4} term): artefact; r151's mu >~ log^-1/2 n withdrawn. mu/log n term in eta does real work for Thm 4.1's eta*d >= C0 (true floor eta >~ 1/d), automatic if delta <= 2 d^8 log n. For d < n^sigma eps enters only via delta >= K log n (no use of 1/C0 << eps found), so uniform when eps*d >= K log n; d >= n^sigma (Sec 8) is eps-dependent, unread. Square-root loss in Claim 7.2 is intrinsic (Markov). Exponent still 1/8. notes/r153_bim25_floor.md
- r154: weakest host hypothesis for Q, no rate assumed: PARTIAL (reduction + literature). Q <= (U_k) uniform k-factor of G(n,(1+eps)k/n) is TV-close to mu_k, plus (L_d) uniform d-regular supergraph of G(n,(1-eps)d/n) is TV-close to mu_d, at eps=C sqrt(log n/k). Config-split at a Chernoff host only gives Q-upper at degree D, which (U_D) also gives with less; config-split adds nothing for the lower half. Retire it as a route to Q. Planted/host-concentration forms (H1/N1 type) fail (log N_k has sd ~ sqrt(n)/eps from degree variance); the sampled forms cancel that term. Literature: lower half at rate (log n/d)^{1/3} for d=o(n) (GIM 2011.09449 Thm 2.2); upper half (1+o(1)), unquantified, d>>log^4 n (GIM Thm 2.6); process architecture caps at 1/3. Open: everything at the Chernoff rate; (L_d) has a McKay85 route for d=o(n^{2/5}(log n)^{-1/5}) (flatness step unproved); (U_k) has no counting tool for k=o(n). notes/r154_weak_host.md
r152: main.tex labels sandwich rates 1/9,1/5,1/3 unverified; C0<=3 stated unproved (notes/r152_rate_edit.md)

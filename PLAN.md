# Plan: referee the PlusOneV1 inputs and close hyp:penrose-tree (r239-r245)

The headline of v2/paper/main.tex is conditional on the companion paper PlusOneV1 (= v1/paper/main.tex, 4746 lines, never refereed as a whole) and on hyp:penrose-tree. Referee every v1 result main.tex uses; fix v1 in place where a gap closes; prove the result in main.tex where v1's proof fails; list what cannot be closed. Same rules as below (python -I, asserts, one STATUS.md line each, clean temp build of v1 and v2 papers with 0 errors and 0 undefined refs, no "proved" from MC, formal expansions or grids).

## Step 1 (r239): ledger. Every \cite{PlusOneV1} in v2 main.tex (86): the v1 statement it means (label + line), the exact form main.tex needs (range, uniformity, constants), and any earlier referee note (r188 and others). Output `v2/notes/r239.md`.
## Step 2 (r240): referee the determinant input (|log det ratio| <= C0(k+L^2)/n for all k <= Ln/2) and the coercive/saddle lemmas (v1 Laplace window ~l.1182, lem deletion-coercive ~l.1967, bounded-degree coercive ~l.1983, saddle prefactor ~l.2000). Output `v2/notes/r240.md`.
## Step 3 (r241): referee v1 Theorem 1 / exact +1 chain: patched subgraph lemmas (v1 l.1138-1325), error schedule and coupling (l.1328-1620). Output `v2/notes/r241.md`.
## Step 4 (r242): referee v1 linear band: dense range, middle band, half-degree coupling, every linear degree, band/distance/half rates, origin leftover, quad host (v1 l.1637-2230, l.2437-2524). Output `v2/notes/r242.md`.
## Step 5 (r243): referee v1 factor moments and deletion: factor second moment (l.2385), long step / one deletion / chain schedule (l.2697-2850), factor-to-TV and one-step TV (l.2864-3086), free-splitting increment, sublinear nesting. Output `v2/notes/r243.md`.
## Step 6 (r244): hyp:penrose-tree: prove the tree-graph bound for the exact polymer system main.tex uses (self-contained, or from Fernandez-Procacci FP07 read at source), or state exactly what fails. Output `v2/notes/r244.md`.
## Step 7 (r245) [after 1-6]: integrate: update main.tex status text, intro and conditional labels from r239-r244 verdicts; rebuild both papers. Output `v2/notes/r245.md`.

# Plan: prove the hypotheses main.tex still assumes (r231-r238) -- DONE 2026-12-05 (all proved in the ranges used, see STATUS.md r231-r238 incl. b/c/d waves; left: hyp:penrose-tree, residual-prefactor for delta(delta+d)>=cn (unused), PlusOneV1 input)

Same rules: `python -I`, asserts pass, one STATUS.md line each, outcome "proved", "partial (what is missing)" or "refuted". Build main.tex and program.tex in a clean temp copy of v2/paper: 0 errors, 0 undefined refs. Never call proved anything resting on MC, a formal expansion, a sampled grid or "checked numerically". If proved, turn the hypothesis into a lemma with its proof in main.tex and drop "conditional on" from every statement that used only it. Retired routes stay retired (see STATUS.md).

## Step 1 (r231): hyp:linear-tail (T) large-overlap tail and (S) uniform series remainder. Output `v2/notes/r231.md`.
## Step 2 (r232): hyp:mllt multi-colour local limit at linear densities: prove from IM25 read at source, or state exactly what IM25 lacks. Output `v2/notes/r232.md`.
## Step 3 (r233): hyp:contain-expansion per-step expansion of edge probabilities from Gao20 Thm 6 (sequence form, lem hyp:gao6). Output `v2/notes/r233.md`.
## Step 4 (r234): hyp:d2phi closed-form bound L^2|d^2 Phi_0| <= 4D. Output `v2/notes/r234.md`.
## Step 5 (r235): hyp:peel-kappa2 second factorial cumulant of the overlap under nu_L x nu_L. Output `v2/notes/r235.md`.
## Step 6 (r236): hyp:residual-prefactor matching-sum prefactor bounded uniformly in the host. Output `v2/notes/r236.md`.
## Step 7 (r237): hyp:cycle-first-order f_1(k) for E C_k at fixed degree (literature: McKay-Wormald-Wysocka; or switching). Output `v2/notes/r237.md`.
## Step 8 (r238): Penrose citation: add a bibitem and \cite at its nine uses in main.tex, or replace it with a checked source for the tree-graph bound. Output `v2/notes/r238.md`.

# Plan: close r192 gaps (r221-r228) -- DONE (r221-r230, see STATUS.md)

User rule (2026-12-04, same as below): `python -I`, asserts pass, one STATUS.md line each, outcome "proved", "partial" or "refuted"/"downgraded". Build main.tex and program.tex in a clean temp copy of v2/paper (an old untracked main.aux shadows in-place builds): 0 errors, 0 undefined refs. Never call proved anything resting on MC, a formal expansion, a sampled grid or "checked numerically". Gap ids G1-G31 are from `v2/notes/r192_referee.md`.

## Step 1 (r221): G1 lem:decomp-overlap lower bound; thm:peel-second-moment status. Output `v2/notes/r221.md`.
## Step 2 (r222): G2 + G11 symbolic package identities (c35, k3xxw, k4), 50-class table, lem:sparse-second-diff label. Output `v2/notes/r222.md`.
## Step 3 (r223): G3 thm:fixed-degree-factor, G4 thm:tv-regular-host. Output `v2/notes/r223.md`.
## Step 4 (r224): G5, G6, G28 source checks of cited theorems (McK11, IM25, Gao20, others) into Tools. Output `v2/notes/r224.md`.
## Step 5 (r225): G7, G8, G9, G10 (S1/S2 proof gaps). Output `v2/notes/r225.md`.
## Step 6 (r226): G12, G13, G14, G26, G27 (propositions with unproved expansions: prove or relabel). Output `v2/notes/r226.md`.
## Step 7 (r227): G15, G16, G25, G29, G30, G31 (conditional labels and program.tex wording). Output `v2/notes/r227.md`.
## Step 8 (r228): G17-G24 (status table, attributions, duplicate labels, remarks) plus LOW G32-G45. Output `v2/notes/r228.md`.

# Plan: the five open inputs and a full read of main.tex (r207-r215) -- DONE (r207/r208/r209/r210/r211 partial; reads r212-r215 landed; see STATUS.md)

User ask (2026-12-04): attack every remaining open item and read all of main.tex. Same rules: `python -I`, asserts pass, one line in `v2/notes/STATUS.md`, outcome "proved", "partial (what is missing)" or "refuted". main.tex must build with 0 errors, 0 undefined refs. Never call proved anything resting on MC, a formal expansion or "checked numerically". Retired routes stay retired (KP on slot graph r134, Rouche r103, S-gas/(Lam) r102/r106, Ursell r91b, stable polynomials r119). Read STATUS.md and the named notes first; do not repeat a route already tried.

## Step 1 (r207): (Z_R) / (G_Psi). New route only (r128, r134, r141 notes). Note r143: it feeds no theorem in the spine, so a proof goes to the program section. Output `v2/notes/r207_zr.md`.
## Step 2 (r208): (Z2) window n^{2/5} <~ d = o(n). r142: (M) gives n^{1/2}, (M)+(T) n^{4/7}, wall n^{2/3}. Prove (T), or reach past n^{2/5} another way; state the range honestly. Output `v2/notes/r208_z2_window.md`.
## Step 3 (r209): (iii'_D) dTV(nu_D, mu_D) -> 0 (r131, r137, r140 Lemma S/T). Output `v2/notes/r209_iii.md`.
## Step 4 (r210): (A2) via M1-M3 (r138, r163, r175); M2 is residual-factor-sharp. Output `v2/notes/r210_a2.md`.
## Step 5 (r211): (CV) window log n/log d <~ k <~ 2 log n/loglog n: (LV) plus (PI) or (QL) (r167, r167b, r172). Output `v2/notes/r211_cv.md`.
## Step 6 (r212): full read of main.tex lines 1-2500: every gap, stale status, wrong claim, broken ref. Fix small errors in place; list the rest. Output `v2/notes/r212_read_a.md`.
## Step 7 (r213): full read of main.tex lines 2500-5855, same task. Output `v2/notes/r213_read_b.md`.
## Step 8 (r214): full read of main.tex lines 5855-8600, same task. Output `v2/notes/r214_read_c.md`.
## Step 9 (r215): full read of main.tex lines 8600-end, same task. Output `v2/notes/r215_read_d.md`.

# Plan: close the r202 caveats and update the spine (r203-r206)

Same rules: `python -I`, asserts pass, one line in `v2/notes/STATUS.md`, outcome "proved", "partial (what is missing)" or "refuted". main.tex must build with 0 errors, 0 undefined refs. Never call proved anything resting on MC or "checked numerically".

## Step 1 (r203) [DONE]: re-derive prop:r193-explicit, the 1/n coefficient of the explicit IM25 part for perfect matchings, from main.tex and IM25 alone, with an exact-Fraction script and a brute-force check at small n. Output `v2/notes/r203_r193_explicit.md`, `v2/scripts/r203_r193_explicit.py`.
## Step 2 (r204) [DONE]: extend r202's numerical check to the r=3 and r=4 cumulant terms (T=0, n up to 40, exact arithmetic). Report any mismatch with lem:matching-cumulant. Output `v2/notes/r204_r34_terms.md`, `v2/scripts/r204_r34_terms.py`.
## Step 3 (r205) [DONE]: read IM25 Thm 1.2/1.3 at source (page images): is the error term uniform over the four hosts used in lem:matching-cumulant, and are the constants explicit? State exactly what main.tex needs and fix any misquote in main.tex. Output `v2/notes/r205_im25_uniform.md`.
## Step 4 (r206) [DONE]: update main.tex and v2/paper status text: list thm:matching-linear-rate, cor:long-step-all-L and S1 as proved conditional on IM25 Thm 1.2/1.3 only; remove stale "open window" remarks; rebuild with pdflatex, 0 errors. Output `v2/notes/r206_status_edit.md`.

# Plan: prove the two r181/r185 casualties, or replace them with new proved statements (r193-r196)

User goal (2026-12-04): actually prove these if possible; if not, derive a new similar addition to the theorem with new math. Same rules: `python -I`, asserts pass, one line in `v2/notes/STATUS.md`, outcome "proved", "partial (what is missing)" or "refuted". main.tex must build with 0 errors, 0 undefined refs. Never state as proved anything resting on a formal expansion, MC or "checked numerically".

## Step 1 (r193) [DONE]: matching relvar at linear degree (W1). Derive the cubic and quartic Laplace/box terms of the saddle expansion for the perfect-matching count of a linear-degree host and prove relvar = O(1/n^2) (restoring thm:matching-linear-rate), or at least o(1/n), with controlled error. If the expansion cannot be closed, prove the strongest rigorous rate you can (e.g. via Isaev-McKay complex-martingale enumeration of perfect matchings in dense graphs, read at source) and state it as a new theorem. Output `v2/notes/r193_matching_W1.md`. **DONE (partial):** relvar=O(1/n) proved (thm:matching-rate-one-over-n); conjecture and o(1/n) reduced to hyp:matching-cumulant (Delta^2 of explicit IM25 cumulants = O(n^-2)); next: prove that hypothesis by structured Neumann expansion.
## Step 2 (r194) [DONE]: close the long-step window L ~ sqrt n by new math independent of W1: e.g. chain many sub-sqrt-n steps (each from thm:deletion-below-sqrt) with an explicit error budget, or interpolate between thm:deletion-below-sqrt and thm:factor-moment-sparse. Prove a theorem covering sqrt n/omega <= L < C0 sqrt n, or state exactly what fails. Output `v2/notes/r194_window.md`.
## Step 3 (r195) [DONE]: mid-window factor-rate constant. Recompute the r170 constant with disjoint edge pairs included (start from scripts/r185_wick_independent.py), determine its sign, and replace the retraction of thm:factor-rate-mid-fail with a correct, fully proved statement (or a proved weaker one). Purge or mark superseded every 287/216 quote in v2/notes (r165_audit.md, wolfram-checks.md). Output `v2/notes/r195_midfail_constant.md`.
## Step 4 (r196) [DONE]: referee thm:mllt-sparse (r184 of the integration plan): the n^{-3/8} remainder, lem:sparse-second-diff, lem:avoid-overlap, the omega cap, and the two unchecked points of the W2 sketch in rem:long-step-window. Fix main.tex for those statements only. Output `v2/notes/r196_mllt_sparse.md`.

## Step 5 (r197) [DONE]: signed tilted-bulk lemma (A). r194 and r196 both found thm:mllt-sparse's annulus step does not handle >=2 bad vertices, and crude absolute values lose e^{C/a}. Prove IM25 Thm 2.6 with tilted stars and complex linear terms for a bad set S (tilted joint cumulants of Phi_ell and R terms, union over S), using lem:factor-tilt (r194). This repairs thm:mllt-sparse and, per r194, would remove C0 and close the window down to L >> n^{1/3}. Output `v2/notes/r197_tilted_bulk.md`.
## Step 6 (r198) [DONE]: a^{-2} cancellation (B). Decide whether r195's exact identity (weight -2 second difference of the five packages vanishes in Q(a,lambda)) proves lem:sparse-second-diff, including the O(1) entries of Sigma^{-1} r196 flagged and the three-factor-edge kappa_6 diagrams; if so rewrite the lemma's proof on it, else state exactly what is missing. Output `v2/notes/r198_second_diff.md`.

## Step 7 (r199) [DONE]: independent check of r195/r198. Re-derive from main.tex alone (not reading r195_midfail_symbolic.py) the n^{-1} coefficient d_m = -m/4 of the weight -2 packages and the vanishing second difference, with a separate exact implementation; compare. Output `v2/notes/r199_second_diff_check.md`.

## Step 8 (r200) [DONE]: prove hyp:matching-cumulant (r193): second difference over the four hosts of the Isaev-McKay cumulant term is O((1+T)^k/n^2). Needs a finer expansion of the Gaussian covariance carried through every cumulant (rem:r193-status), esp. vertex-disjoint edge pairs. Closing it restores thm:matching-linear-rate and gives W1, hence the long-step window via prop:chain-budget. Output `v2/notes/r200_matching_cumulant.md`.
## Step 9 (r201) [DONE]: independent referee of lem:diagram-weights and the rewritten Step 6 of thm:mllt-sparse (r197), which now carry thm:long-step for L >= C0 sqrt n. Output `v2/notes/r201_diagram_weights_check.md`.

## Step 10 (r202) [DONE]: independent referee of r200: lem (ex-hyp) matching-cumulant, the interpolation + counting lemma (esp. vertex-disjoint pairs, covariance entry bounds along the whole path), the upgrade of thm:matching-linear-rate, and the window closure of thm:long-step via prop:chain-budget. Output `v2/notes/r202_matching_cumulant_check.md`.

# Plan: integrate into one cohesive proof (r180-r192) -- DONE (ledger, referees, skeleton, program.tex, rerun r191+r218-r220, whole-paper referee r192; gaps -> r221-r228)

## Where things stand (2026-12-04, after r179)
`v2/paper/main.tex` is ~10.2k lines and 123 pages. It is a record of every round, not one argument. It mixes proved theorems, results recorded from v1, conditional reductions, outlines, about 60 obstruction propositions and "merged from round rN" sections. No cohesive proof of Conjecture Q exists, and none is near: (U_k) has no counting tool (r176), (L_d) is stuck at F2/M3 (r175) and G1/G2 (r173, r174), and config-split is retired as a route to Q (r154). So the integration target is **a paper whose every theorem is proved or rests only on published results read at source**. The open program goes into a separate document.

### The proved spine (what the cohesive paper proves)
- **S1 Long step.** For linear d and n-d-L, and L=o(n) with L^2=o(n) or sqrt n=o(L), the coupling G_d ⊂ G_{d+L} exists (thm:long-step). **r181 (done):** thm:matching-linear-rate had a real gap and is now a conjecture. The long step no longer uses it: below sqrt n it is thm:deletion-below-sqrt, above it thm:factor-moment-sparse + thm:long-from-flat. So S1 now rests on S2 (r183, r184 carry it). **Open: the window L ≍ sqrt n** (notes/r181_matching_rate.md, W1/W2). Next task r181b: read thm:mllt-sparse for validity at a >= C0 n^{-1/2} with fixed C0, then lem:sparse-second-diff gives relvar O(1/L) there.
- **S2 Factor second moment at linear hosts, every L.** Below sqrt n: thm:linear-below-sqrt (Gao20). Past sqrt n: thm:mllt and thm:mllt-sparse (IM25). Short and near-complete ends: complementation and the dense-host theorems. Rate: thm:factor-rate. Mid-window failure: thm:factor-rate-mid-fail, which still needs r170's two checks (IM25 specialised form, independent Wick weights).
- **S3 Growing degree.** L-factor concentration for D^3=o(n) (thm:growing-degree-factor), and for D=o(n^{2/5}) via thm:growing-degree-gao, unconditional since r178.
- **S4 Exact-marginal nestings.** thm:unconditional-matching-gap-all, plus the Dirac, Hamilton and matching couplings (r179 citations checked).
- **S5 Ordered peel.** Theorem up to n^{1/3} (thm:peel-second-moment-third). The outline up to sqrt n can now be finished from r116 (IM25 uniformity), r125 (n0), r139 (A0), r177 (two-sided overlap) and r88 (R2*, hand steps unrefereed).
- **S6 Side results.** Residual matching moment at exact degree (thm:residual-moment), kappa_3/kappa_4 (r129), and the k=3 cycle variance (r167b).
- **S7 Obstructions.** The negative propositions (blocked second-moment routes, r176's proof that (U_k) is false for k=o(log n), etc.). They become one appendix.
- **Recorded from v1:** the +1 theorem, the o(n^{1/3}) deletion and free-splitting Chernoff. Either import and referee them (the +1 theorem rests on Gao20 Thm 6, which r178 read at source) or cite them and keep them out of the spine.

### Out of the paper (moves to `v2/paper/program.tex`)
This covers Conjecture Q and the reduction Q <= (U_k)+(L_d) (r154), the (L_d) program (r161 -> r163 -> r167/r167b/r172 -> r168 -> r173/r174/r175), config-split, the residual conjectures, peel-budget, and the retired routes ((Z_R)/gap 4, KP, Rouche, (Lam), Ursell).

Same rules for every step: `python -I`, asserts pass, one line in `v2/notes/STATUS.md`, outcome "proved", "partial (what is missing)" or "refuted". Up to 8 workers at a time, each with one short task.

## Phase 0: ledger (one worker, mechanical, everything else reads it)
### Step 1 (r180): dependency ledger.
Write `v2/scripts/r180_ledger.py`. It parses main.tex and lists every theorem, proposition, lemma, corollary, outline, hypothesis and conjecture with:
- its label and line;
- its environment;
- the labels \ref'd inside its proof;
- the \cite keys;
- whether a proof exists.

It builds the graph, assigns a status (proved / cited-published / recorded-v1 / conditional / outline / conjecture / obstruction) and propagates it: a "proved" node is downgraded if anything under it is weaker. It also flags proofs that defer to a note or use "checked numerically". Output: `v2/notes/r180_ledger.md` (table plus the S1-S6 subgraphs) and `v2/notes/r180_ledger.json`. Asserts: no cycles, and every \ref resolves.

## Phase 1: referee the spine (parallel, one theorem per worker, adversarial, fresh context)
Each worker re-derives one proof from main.tex alone, re-runs the scripts that proof cites, and reports sound / sound with fixes / gap. Fixes go into main.tex only for that statement.
### Step 2 (r181) -- DONE (gap: higher Laplace terms not derived; thm demoted to conjecture, long-step re-proved except L~sqrt n): thm:matching-linear-rate + lem:matching-step-l1 + prop:origin-linear + lem:mismatch-shift (S1 linchpin).
Prove the "reduction was checked" step by hand or by exact symbolic computation. Compare the O(1/n^2) claim with the literature on dense random-regular perfect-matching counts (Isaev-McKay); if published, cite it.
### Step 3 (r182): thm:long-step chain assembly.
Check the kernel composition, the empty-step bound and the uniformity of the constants across the L steps.
### Step 4 (r183): S2 below sqrt n.
thm:linear-below-sqrt, thm:half-below-sqrt and thm:deletion-below-sqrt, against Gao20 Thm 6 as read in r178.
### Step 5 (r184) -- DONE via r196+r197+r201: S2 past sqrt n.
thm:mllt-sparse: the n^{-3/8} remainder, lem:sparse-second-diff, and the r165 leftovers lem:avoid-overlap and the omega cap.
### Step 6 (r185) -- DONE (IM25 form OK; 287/216 refuted, theorem retracted): r170's two open inputs for thm:factor-rate-mid-fail.
Read the IM25 Thm 2.6/Lem 2.7 specialised form from page images. Re-derive gamma_eq, gamma_share and gamma_dis independently of the existing scripts. If this fails, demote the theorem to a conditional proposition.
### Step 7 (r186): S3.
Referee thm:growing-degree-factor and the r178 sequence-form Lemma (the diagonal argument for uniformity over H1).
### Step 8 (r187): S5.
Finish the peel-sqrt outline into a proof, or state the exact gap. Referee the r88 hand steps for (R2*) (open since r157 item 3) and r177's overlap lemma.
### Step 9 (r188): v1 recorded theorems.
Open `v1/paper/main.tex` and decide whether each of the three recorded theorems is sound against Gao20 Thm 6 as read in r178. Sound ones are imported with their proof; the rest stay cited-only and out of the spine. McK85 Thm 4.6 is read at source here too (r147: so far it was only reached via Gao21).

## Phase 2: restructure (sequential, after Phase 1 verdicts)
### Step 10 (r189): new skeleton.
`v2/paper/main.tex` becomes the following, built from r180's ledger:
1. Introduction, with the main theorems S1-S4 stated once.
2. Prior art and the status table (generated from the ledger).
3. Tools (cited published theorems with exact quotations: Gao20 Thm 6, IM25, McKay, Hamiltonicity).
4. Matching variance and the long step (S1).
5. Factor second moments at linear hosts (S2).
6. Growing degree (S3).
7. Exact-marginal nestings (S4).
8. The ordered peel (S5).
9. Side results (S6).
10. Appendix A: obstructions (S7).
11. Appendix B: computer checks (script -> statement map).

Delete the round-history narration ("Results merged from rounds ...", "Gap found and closed", superseded constants). Anything conditional that survives is labelled Proposition (conditional) with its hypothesis named. This finishes the r157 items that are still open.
### Step 11 (r190): program document.
`v2/paper/program.tex` holds Conjecture Q, the reductions (thm:process-to-Q, the r154 Q <= (U_k)+(L_d) reduction), the (L_d) program with each open input named (F2/M3, G1, G2, (CV) window, M1), config-split and what is known about it, the residual conjectures, and the retired routes with their refutations. main.tex keeps a one-page "Open problems" section that points to it.

## Phase 3: close out
### Step 12 (r191): mechanical rerun.
Run `scripts/check_all.py` and every script named in Appendix B with `python -I`. Build with pdflatex: 0 errors, 0 undefined references. Re-run the r180 ledger: every node in S1-S6 must be "proved" or "cited-published", with no "checked numerically" inside a proof.
### Step 13 (r192): whole-paper referee.
One fresh worker reads only the new main.tex, end to end, and lists every gap. Gaps go back into Phase 1, one task each.

### Ordering
r180 first. Then r181-r188 in parallel (8 workers). Then r189 -> r190 -> r191 -> r192. If r181 finds a real gap in thm:matching-linear-rate, the headline drops to S2+S3 (factor concentration) and thm:long-step becomes conditional. Settle that before r189.

# Plan: attack every remaining open item (r172-r179) -- DONE (r177 overlap, r178 gao6 proved; rest partial, r176 k=o(log n) refuted; see STATUS.md)

Same rules: `python -I`, asserts pass, one line in `v2/notes/STATUS.md`, outcome "proved", "partial (what is missing)" or "refuted". Retired routes stay retired (KP on slot graph r134, Rouche r103, S-gas/(Lam) r102/r106, config-split as a route to Q r154). (Z_R)/gap 4 feed no theorem (r143) and are not scheduled.

## Step 1 (r172): (CV) long-cycle window log n/log d <~ k <~ 2 log n/loglog n: prove (LV) local variance of NB cycle counts at an edge plus a non-bipartite Poincare (PI) or 4th-moment (QL) bound for the switch chain (r167, r167b). Output `v2/notes/r172_CV_window.md`.
## Step 2 (r173): r168 G1 -- Laplace analysis of the Gaussian integrals E psi^n, E Psi^n: second-moment ratio of the pairing model for eps > 2/sqrt d. Output `v2/notes/r173_laplace.md`.
## Step 3 (r174): r168 G2+G3 -- pairing -> simple graphs for growing d and the McKay lambda/mu_Y factors. Output `v2/notes/r174_simple.md`.
## Step 4 (r175): r163 M1+M3 -- beyond-one-loop expansion of R(G) and level F2 (no escape under nu). Output `v2/notes/r175_level.md`.
## Step 5 (r176): (U_k) upper half of Q (r154): uniform k-factor of G(n,(1+eps)k/n) TV-close to mu_k, any nontrivial range of k. Output `v2/notes/r176_Uk.md`.
## Step 6 (r177): peel recurrence of prop:peel-budget and the two-sided overlap lemma (r169: needs U_2 edge-disjoint from U_1). Fix main.tex. Output `v2/notes/r177_peel.md`.
## Step 7 (r178): remove conditions: r170's two mid-window inputs; r171's computer-algebra identity (verify by exact script) and Hypothesis gao6 for thm:growing-degree-gao. Output `v2/notes/r178_conditions.md`.
## Step 8 (r179): citations from page images: IM25 Thm 2.5 quotation, the Hamilton-cycle results behind thm:long-hamilton-wide ("Theorem 2.4"), GIM 2011.09449 Thm 2.6/2.14 explicit xi (r156). Fix main.tex. Output `v2/notes/r179_citations.md`.

# Plan: close (L_d) and finish the BIM25 uniformity reading (r162-r164) -- DONE (r162-r171, see STATUS.md)

Same rules: `python -I`, one line in `v2/notes/STATUS.md`, outcome "proved", "partial (what is missing)" or "refuted". Retired routes stay retired. Start from `v2/notes/r161_Ld_cycle_expansion.md`.

## Step 1 (r162): Monte Carlo spread check from r154: does the spread over d-regular hosts G of the McKay main term fall like (eps^2 d)^{-3/2}? Sample n up to ~200, d growing. Output `v2/notes/r162_spread_mc.md`, `v2/scripts/r162_spread_mc.py`.
## Step 2 (r163): prove or refute estimate (F) of r161 (host-averaged McKay main term is flat in L1(mu_d)), including the non-Gaussian g_i! factors and cycle-count moments for lengths up to log n/log log n. Output `v2/notes/r163_F.md`.
## Step 3 (r164): read BIM25 Sec 10 (lower half), the Sec 3 conversion and Kim-Vu (ref [19]) from page images; decide whether the whole sandwich is eps-uniform for d<n^sigma. Output `v2/notes/r164_bim25_lower.md`.

# Plan: fix the rate claims and test BIM25 uniformity (r152-r154) -- DONE (r152-r157, see STATUS.md)

Same rules: `python -I`, one line in `v2/notes/STATUS.md`, outcome "proved", "partial (what is missing)" or "refuted". Retired routes stay retired.

## Step 1 (r152): revise main.tex so every use of the sandwich rates 1/9, 1/5, 1/3 is labelled conjecture/unverified, per r150 and r151; remove "C0 <= 3" as stated; rebuild with no errors. Output `v2/notes/r152_rate_edit.md`.
## Step 2 (r153): check r151's lambda floor (log^-3 n <= lambda) against the BIM25 page images (not extracted text): is it a real limit or a proof artefact? Read BIM25 Cor 6.11, Lemmas 6.12-6.13. Output `v2/notes/r153_bim25_floor.md`.
## Step 3 (r154): with no rate assumed, state the weakest host-closeness hypothesis under which host-averaged config-split would reach Q, and which known results give it for d <= n^sigma. Output `v2/notes/r154_weak_host.md`.

# Plan: audit the premises and the direction (r143-r148) -- DONE (see STATUS.md r143-r148)

Audit only: no new proof attempts. Each step writes one note and one line in `v2/notes/STATUS.md`. Say plainly what is wrong, unsupported or not worth pursuing.

## Step 1 (r143): dependency map. For every open input ((Z_R), gap 4, (Z2), (iii'_D), (A2), H1, H2, N1, (M), (T), residual-factor-sharp, residual-moment-bim) name the main.tex statement that needs it and what closing it would change. For every theorem in main.tex list external assumptions and any proof step resting on a sketch/partial note. Output `v2/notes/r143_dependency.md`.
## Step 2 (r144): mechanical rerun. `python scripts/check_all.py`, every `v2/scripts/r8*..r14*` script with `python -I`, pdflatex build; PASS/FAIL table. Output `v2/notes/r144_rerun.md`.
## Step 3 (r145): chain config-split => Conjecture Q. List every link between conj:config-split and conj:Q (thm:window, thm:selection-reduces, canonical-peel marginal, lower window) and mark each proved / assumed / open. Output `v2/notes/r145_chain_to_Q.md`.
## Step 4 (r146): is config-split true? Collect all evidence on (iii'_D), (Z2), (A2), H1/H2/N1 and run the cheapest experiment that tests d growing with n. Output `v2/notes/r146_config_split_truth.md`.
## Step 5 (r147): citations. Compare Gao20 Thm 6, IM25 Thm 2.5, BIM25 Conj 1.3, McK85 Thm 4.6, McK11 Cor 5 as stated in the sources with how main.tex uses them (hypotheses, ranges, uniformity). Output `v2/notes/r147_citations.md`.
## Step 6 (r148): prior art. Which v1/v2 headline results are already in the literature (Gao21, Gao-Isaev-McKay, Hollom et al., BIM25)? Output `v2/notes/r148_prior_art.md`.

# Plan: the missing estimates (r140-r142) -- DONE (all partial, see STATUS.md)

Same rules: exact Fraction checks or MC, `python -I`, asserts pass, one line in `v2/notes/STATUS.md`, outcome "proved", "partial (what is missing)" or "refuted". Retired routes stay retired (KP on the slot conflict graph, r134; Rouche, r103; S-gas/(Lam), r102/r106).

## Step 1 (r140): inverse-moment / lower-tail lemma for factor counts -- needed by (iii'_D) and M3 of (A2). Output `v2/notes/r140_inv_moment.md`.
## Step 2 (r141): decoupling lemma for (G_Psi): write the omega(S)^2 weight as a mixture over one variable (as r92c's Beta mixture), then conclude zero-freeness. Closes (Z_R)/gap 4. Output `v2/notes/r141_decouple.md`.
## Step 3 (r142): cancellation (M) in Gao's error term for (Z2) at n^{2/5} <~ d; state the reachable range honestly. Output `v2/notes/r142_cancel.md`.

# Plan: close the open inputs to the full proof (r134-r139) -- DONE (r139 proved; r134-r138 partial, see STATUS.md)

Same rules as below. Each step: prove, or say exactly what is missing.

## Step 1 (r134): (G_Psi) -- Gamma-gas with weights omega(S)^2 zero-free for |lam| < gamma/(nL^3), by Kotecky-Preiss on the slot conflict graph Gamma (r128). Closes (Z_R), hence gap 4. Output `v2/notes/r134_gpsi.md`.
## Step 2 (r135): nu_D transfer of (Z2) -- uniform integrability of g*W under mu_D (r130 exact condition). Output `v2/notes/r135_ui.md`.
## Step 3 (r136): growing-D (Z2) for n^{2/5} <~ d = o(n) -- beat Gao's m D^2/n error (r130). Output `v2/notes/r136_window.md`.
## Step 4 (r137): (iii'_D) -- variance-reduced estimator of f(F)=E[1/N(F u R)]/mean (r131), then prove or refute. Output `v2/notes/r137_iii.md`.
## Step 5 (r138): (A2) -- concentration of N_m(X\G) over G under the reverse-peel law (r132, r117). Output `v2/notes/r138_a2.md`.
## Step 6 (r139): F1 -- interval-arithmetic A0(Y) for Y>3 with 1/Y as a third variable (r110, r133b). Output `v2/notes/r139_a0.md`.

# Plan: push every open item at once (r126-r133) -- DONE
r126-r128, r130-r132 partial; r129 kappa_3/kappa_4 PROVED (refereed sound r133b); r133 referee done.

Done: r119-r125 (below). Same rules: exact Fraction checks or MC, `python -I`,
asserts pass, one line in `v2/notes/STATUS.md`, outcome "proved", "partial
(what is missing)" or "refuted". Retired routes stay retired (see below and
STATUS.md), plus r119's stable-polynomial routes.

## Step 1 (r126): validate the f_CM proxy against exact E x^T at larger n
r121 put the nearest zero at ~0.4 n/L but checked the proxy only to n=10.
Compute exact E x^T (r90 definition) as far as possible (n=12..16, transfer
matrix / symmetry reduction) and compare coefficients and nearest zero.
Output: `v2/notes/r126_proxy_check.md`, `v2/scripts/r126_proxy_check.py`.

## Step 2 (r127): (Z_R) at radius c n/L by polymer / Kotecky-Preiss
Extend r92c's sigma-relabelling to all L <= sqrt(n)/3: write log E x^T as a
polymer gas with activities O(L|x-1|/n) and verify the KP criterion on
|x-1| < c n/L. Exact checks at n<=10.
Output: `v2/notes/r127_zr_kp.md`, `v2/scripts/r127_zr_kp.py`.

## Step 3 (r128): (Z_R) via the proxy: analytic disc + transfer
Prove f_CM has no zeros in |x-1| < c n/L (it is explicit), then bound
|E x^T - f_CM| on that disc tightly enough for Rouche (contrast r103).
Output: `v2/notes/r128_zr_proxy.md`, `v2/scripts/r128_zr_proxy.py`.

## Step 4 (r129): gap 4 kappa_3 directly, beyond r120
r120 found the Stein pair needs the same information as (Z_R). Identify that
missing input exactly and supply it from r63's sharp kappa_3 machinery
(r63 refereed sound in r108) or a second-order switching identity; target
|kappa_k| <= C_k L^{k+1}/n^{k-1}, k=3,4.
Output: `v2/notes/r129_kappa3.md`, `v2/scripts/r129_kappa3.py`.

## Step 5 (r130): (Z2) -- finish r122 (D -> infinity, transfer to nu_D)
Output: `v2/notes/r130_z2.md`, `v2/scripts/r130_z2.py`.

## Step 6 (r131): (iii'_D) dTV(nu_D, mu_D) -> 0
Output: `v2/notes/r131_tv.md`, `v2/scripts/r131_tv.py`.

## Step 7 (r132): (A2) inverse-count flatness on reverse-peel pairs
Output: `v2/notes/r132_a2.md`, `v2/scripts/r132_a2.py`.

## Step 8 (r133): referee pass on r100 and r119-r125
Re-run every script, check each claimed PASS and each key step of the notes;
fix or flag. Output: `v2/notes/r133_referee.md`.

## Sub-tasks for steps 4-8 (worker slots are scarce: one short task each)
Each sub-task is one worker; later letters read the earlier notes.
- r129a: name r120's missing input exactly (note only, no proof).
- r129b: exact n<=10 test of a second-order switching identity supplying it.
- r129c: prove kappa_3 bound from r129a/b (kappa_4 only if kappa_3 closes).
- r130a: D -> infinity limit of r122's short-cycle ratio.
- r130b: transfer of r130a to nu_D.
- r131a: dTV(nu_D, mu_D) trend at n=12..20 by MC (data only).
- r131b: prove or refute (iii'_D) from the r131a trend.
- r132a: exact (A2) check at n<=10 (data only).
- r132b: prove or refute (A2).
- r133a: re-run all r100, r119-r125 scripts, record PASS/FAIL (mechanical).
- r133b: referee r100's math (constants polynomial in Y).
- r133c: referee r121-r125 notes.
---

# Plan: new attacks on the open items (r119-r125) -- DONE (see STATUS.md)

Done: r112-r118 (previous plan, in git history). Open items after r118:
(Z_R) beyond L=o((log n)^{1/4}); gap 4 (kappa_k, k>=3); config-split inputs
(iii'_D), (Z2), (A2); residual-moment for the peel law; residual-factor-sharp
for delta in [n^{1/5}, n^{2/5}]; explicit n0 for thm:peel-second-moment-sqrt.
Every step below is a route NOT tried before (see STATUS.md). Each must put
its idea to a concrete test (exact Fraction checks at small n, or MC at
larger n) and report "proved", "partial (what is missing)" or "refuted".
Scripts run with `python -I`, asserts pass; append one line to
`v2/notes/STATUS.md`. Do not retry the retired routes: (Lam), (Lam#),
termwise Ursell/tilted switching, Lemma K as stated.

## Step 1 (r119): (Z_R) via stable polynomials / Heilmann-Lieb
Write E x^T (r90) as a specialisation of a multivariate generating
polynomial (matching/factor polynomial, multiaffine in edge weights) and test
whether real stability, Heilmann-Lieb, Asano contraction or Grace-Walsh-Szego
gives a zero-free disc |x-1|<R with R of order n/L. Test the predicted zero
locations against r90/r103 numerics.
Output: `v2/notes/r119_zr_stable.md`, `v2/scripts/r119_zr_stable.py`.

## Step 2 (r120): kappa_3 (gap 4) via Stein exchangeable pairs, no zeros
Bound kappa_3, kappa_4 of T directly with an exchangeable pair from one
switching step (Stein / size-bias cumulant bounds, e.g. Chatterjee-type or
Dobler moment identities), bypassing (Z_R). Target |kappa_k| <= C_k L^{k+1}/n^{k-1}.
Exact check of the pair identity at n<=10.
Output: `v2/notes/r120_kappa_stein.md`, `v2/scripts/r120_kappa_stein.py`.

## Step 3 (r121): true zero scaling of E x^T, n/L vs n/L^2
Settle r103's question numerically at larger n than r90 (n<=10): compute
low cumulants of T by MC / importance sampling at n up to ~200 and several L,
fit the nearest zero (Pade / ratio test) and decide which scaling holds.
Output: `v2/notes/r121_zero_scaling.md`, `v2/scripts/r121_zero_scaling.py`.

## Step 4 (r122): (Z2) via small subgraph conditioning
Compute E Z_d^2/(E Z_d)^2 under nu_D by the Robinson-Wormald short-cycle
method. If the limit is exp(sum lambda_k delta_k^2) with a nonzero sum,
(Z2) L^2-flatness is false as stated; if it is 1 (or the cycle-conditioned
version is), prove it. Test against exact n<=10 / MC.
Output: `v2/notes/r122_z2_ssc.md`, `v2/scripts/r122_z2_ssc.py`.

## Step 5 (r123): residual-factor-sharp via Liebenau-Wormald enumeration
Replace the Gao20 Thm 6 black box (error m delta^2/n, the r114 barrier) with
the Liebenau-Wormald asymptotic formula for graphs with a given degree
sequence and see how far delta can go (target delta=o(n^{2/5}) and beyond).
Output: `v2/notes/r123_residual_lw.md`, `v2/scripts/r123_residual_lw.py`.

## Step 6 (r124): residual-moment for the peel law, decide by MC
r118 left it undecided from exact n<=8. Sample the true peel law by MCMC at
n up to ~40 for m=Theta(sqrt(d log n)) and measure the relative variance
trend; then prove or refute whichever way the data point.
Output: `v2/notes/r124_bim_mc.md`, `v2/scripts/r124_bim_mc.py`.

## Step 7 (r125): explicit n0 for thm:peel-second-moment-sqrt
Re-derive the IM25 Thm 2.5 cumulant comparison with explicit constants (the
only non-explicit input after r116) and state n0(c) explicitly.
Output: `v2/notes/r125_peel_n0.md`, `v2/scripts/r125_peel_n0.py`.
---

# Plan: cash in (R2*) and attack the remaining conjectures (r112–r115)

Done: r88–r111 (previous plan, in git history). (R2*) is proved for fixed c,
2 <= L <= sqrt(n)/(3w), n >= n0(Y); L=1 exact (main.tex rem:r2star-status).
Gap 4 (kappa_k, k>=3) stays open and is not needed; not scheduled here
((Z_R) at radius n/L^2 would only reach L=o(n^{1/3}), r103).

All scripts: exact `fractions.Fraction` where possible, run with `python -I`,
asserts pass. Each step appends one line to `v2/notes/STATUS.md`.
Honest outcomes only: "proved", "partial (what is missing)", or "refuted".

## Step 1 (r112): peel past n^{1/3} as an unconditional theorem -- DONE r112+r116 (thm:peel-second-moment-sqrt; IM25 uniform)
The proposition ending at main.tex ~line 2726 says: if (R2*) then
Var P_L/(E P_L)^2 -> 0 throughout L=o(n^{1/2}). (R2*) is now proved.
Audit every other input of that proof (eq:peel-upper, Lemma containment-ratio,
the cubic cancellation, the y-range lambda^{-1}(1+O(L/n)) lying in [1/2,Y]),
fix or prove what is only checked numerically, and promote it to a theorem
with explicit hypotheses. Then state what this gives for the ordered peel
(PROGRAM.md workstream B item 5).
Output: `v2/notes/r112_peel.md`, `v2/scripts/r112_peel.py`, main.tex edit.

## Step 2 (r113): Conjecture config-split (main.tex conj:config-split) -- PARTIAL r113+r117 (CS-can <= (iii'_D)+(Z2)+(A2), all open)
Prove it, prove a weaker range, or find the obstruction. PROGRAM.md lists
what is blocked; do not retry those routes.
Output: `v2/notes/r113_config_split.md`, `v2/scripts/r113_config_split.py`.

## Step 3 (r114): Conjecture residual-factor-sharp, m > 1 -- PARTIAL r114 (thm:growing-degree-gao; large L* barrier)
The open part is the simple-graph transfer of the exact 1-D pairing sum for
delta -> infinity (PROGRAM.md item 3; Theorem growing-degree-factor closes
relvar -> 0 for delta^3=o(n)). Extend toward delta=o(n^{2/5}) or show the
barrier.
Output: `v2/notes/r114_residual_sharp.md`, `v2/scripts/r114_residual_sharp.py`.

## Step 4 (r115): Conjecture residual-moment-bim -- r115 refuted (Bernoulli residual); r118 peel law open
Relative variance o(1) for m-factors of the residual at m=Theta(sqrt(d log n)).
Prove, prove a partial range, or identify the obstruction.
Output: `v2/notes/r115_bim.md`, `v2/scripts/r115_bim.py`.

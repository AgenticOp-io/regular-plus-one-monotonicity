# r192 referee of v2/paper/main.tex (PLAN.md Step 13)

Fresh adversarial read. Scope: `v2/paper/main.tex` (10,787 lines), `v2/paper/program.tex` (546 lines), and `status_table.tex` (45 lines, which main.tex inputs). The `v2/notes/` files were not consulted. `STATUS.md` was opened only for its line format.

## Coverage

- main.tex, lines 1–10787, all read. Chunks: 1–900, 900–1500, 1500–2100, 2100–2700, 2700–3300, 3300–3900, 3900–4500, 4500–5100, 5100–5700, 5700–6300, 6300–6720, 6720–7100, 7100–7500, 7500–7900, 7900–8300, 8300–8700, 8700–9100, 9100–9500, 9500–9900, 9900–10300, 10300–10700, 10700–10787 (bibliography).
- program.tex, lines 1–546, all read (1–280, 280–546).
- Algebra spot-checked by hand (not by script): W(k)/c(k) (L1141–1165), the half-degree identity (L3111–3113), the origin formula at a=1/2 (L3053–3063), the Var K and off-host identities (L7449–7497), the six-vertex counts (L8545–8612), the λ-polynomial identity (L5948–5950), the TV identities in prop:long-exact-upper (L4166–4187), and the peel constants (L4297–4380). All of these agree with the text, except as noted in the table.

## Build

Clean copy in a temp directory with `*.aux`/`*.toc`/`*.out` removed. Three pdflatex passes, nonstopmode.

- Pass 1: 0 errors, undefined references and citations present (resolved in pass 2).
- Pass 2: 0 errors, one "Label(s) may have changed" notice.
- Pass 3: 0 errors, 0 LaTeX warnings, 0 undefined references, 0 undefined citations, 0 `??` in the PDF text. Output: 134 pages.
- program.tex, compiled against that `main.aux`: 2 passes, 0 errors, 8 pages, no unresolved `M-` references. Before my fix it had an undefined `\exttt` and a broken `~ef{...}` reference, so it did not compile.

## Fixes applied in place (LOW only)

1. main.tex, `prop:switch-not-bulk` (L9691–9692): the statement contained a subject-less fragment ("Here X≥D⁴/2 … give only"). Rewritten as "In the setting of Proposition~\ref{prop:host-switches}, with X≥D⁴/2 with probability 1−o(1), the bound N≥1+X … give only".
2. program.tex L486: `\exttt{hyp:cycle-first-order}` → `\texttt{…}`, and `Proposition~ef{prop:cycle-first-order}` → `Proposition~\ref{M-prop:cycle-first-order}`.

Nothing else in main.tex was changed.

## Gap table

Severity: HIGH = a claimed unconditional result is not proved (or the label contradicts the dependency). MEDIUM = fixable proof gap, a statement that overclaims or misstates its hypotheses, or a status contradiction. LOW = presentation.

### HIGH (4)

| ID | Label(s) | Line(s) | Gap | Suggested task |
|---|---|---|---|---|
| G1 | thm:peel-second-moment; lem:decomp-overlap | 5323–5372; 5233–5321 | Intro L62–65 lists this as unconditional. Its proof uses lem:decomp-overlap, which the text says "was not independently reviewed" (L5320). The lower-bound tilt argument is a sketch (L5277–5317). Cites McK11 (L5343). | Referee and complete the lower bound of lem:decomp-overlap, or relabel the theorem conditional until it is done. |
| G2 | lem:c35-delta; lem:k3xxw-delta; lem:k4-delta | 7255–7277; 7279–7297; 7299–7315 | Labelled Lemmas, stated for all 0<a<1/2. Proofs say the identities are "verified, not proved" at finitely many a (L7272–7276, L7296, L7314). prop:mid-window-residue (L10368–10433) says "the identity for all (a,λ) is proved" (L10430). | Give the symbolic derivation of the three identities in the text, or relabel them as numerical checks and remove the "proved" claim. |
| G3 | thm:fixed-degree-factor | 7922–7978 | Labelled Theorem (unconditional). The proof is a sketch: joint factorial-moment factorization "checked numerically for k=3,4,5" (L7955); the simple-graph transfer uses an asserted O(n^{-1/2}) approximation (L7963–7968); small-subgraph-conditioning theorems are cited. | Write out the joint-moment factorization and the planting step, or relabel as an outline conditional on the SSC transfer. |
| G4 | thm:tv-regular-host | 9527–9550 | Labelled Theorem (unconditional). Proof uses thm:growing-degree-factor (L9543), which is conditional on hyp:d2phi (numerical, L3427–3430, and L3535 says the stronger bound is false). Also assumes McK85 Thm 4.6, "not re-read" (L9529). | Relabel conditional on hyp:d2phi and McK85, or prove the second moment without the numerical hypothesis. |

### MEDIUM (27)

| ID | Label(s) | Line(s) | Gap | Suggested task |
|---|---|---|---|---|
| G5 | thm:uniform-moments | 4993–5065 | Unconditional (intro L63–64). Proof uses eq:mckay-hit (L4929–4942), a McK11 Thm 3/Cor 5 formula with O(n^{-b}) error. Hypotheses and ε(a,b) not verified in text (L5007–5017). McK11 is not in Tools. | Read McK11 Thm 3 and Cor 5 at source, verify ε and uniformity, add to Tools. |
| G6 | (undeclared inputs) | 131–156 vs 2383–2396, 5511–5544, 3996–4004, 4919–4944, 6268, 6394, 6758–6761 | Tools §2 says the statements there were "read at source", but the body also uses IM25 Thm 2.5, 2.6, Lemma 2.7 and A.1(a); McK11; CFR02 Thm 1(b), RW94, KSVW01 Thm 2.4 (said to be "transcribed", L4003); FJS19; Penrose's tree bound; Janson95, Wormald99, Hoeffding63. | Add each to Tools with a source-check status, or mark dependent statements conditional. |
| G7 | thm:mllt; thm:factor-moment-conditional | 2269–2381; 721–741 | c_m is used before it is defined (hyp:mllt L679–690, Theorem proof L2377, lem:cumulant-constant L692). It is defined only at L6653 (¼K4−T3/12−T1/4). The c_1,c_2,c_3 formulas (L692–704) are tied to c_m only by "symbolic algebra" (L707–709). Var X limits "by counting pairs" (L2369–2371) are not shown. | Define c_m once before hyp:mllt, state c_m = ¼K4−T3/12−T1/4 for each m, and show the computation that links it to the lemma formulas. |
| G8 | lem:a-minus-two-class | 948–994 | Cites lem:edge-cumulants, whose constants depend on ‖Σ_m^{-1}‖ at fixed c. The bound Cn(na)^{r−ℓ/2} (L970–972) is not derived for a→0, where ‖Σ^{-1}‖ grows like 1/a. | Derive the a-scaling of Σ_m^{-1} and of the cumulant bound inline. |
| G9 | prop:linear-below-sqrt | 230–342 | The tail K>κL² is said to be "removed before the Bernoulli step" (L312–313) with no argument. The 1/n coefficient identity "was checked" (L333–338). program.tex L371 says this tail is still open. | Prove the tail bound, or relabel conditional on it, and reconcile with program.tex. |
| G10 | prop:kappa34 | 6736–6765 | Unconditional. Step 3 rests on computer-algebra certificates (L6759–6761) and type-count formulas in a note (L6746). "No outside referee has read them" (L6765). | Put the type-count formulas and the certificate statement in the text, or relabel. |
| G11 | lem:sparse-second-diff; prop:mid-window-residue | 2782–2836; 10368–10433 | The weight −1 and −2 cancellations and the per-class limits are "asserted by the script" (L2818–2819, L2823–2824, L2827–2830). lem:sparse-second-diff is unlabelled. It feeds cor:factor-moment-sqrt (L2878–2893, Var→0 for L≥C₀√n). | Display the 50-class limit table and the d_m=−m/4 computation, and label lem:sparse-second-diff conditional on IM25 through prop:mllt-sparse. |
| G12 | prop:signed-matching-host; prop:triple-mass-order | 7714–7748; 7789–7847 | Labelled "computer-assisted", not conditional. O((L²+t)/n²) is supported by exact rationals at L∈{4,10} (L7745–7747). The L³ coefficient of q₃−p is "identified" from (L,n)=(5,400) and (5,1600) (L7816–7826). | Prove the expansions, or move them to a remark marked as numerical evidence. |
| G13 | prop:triangle-proxy | 9605–9667 | The claim |Ω_T|/|Ω_D| ~ π³, which drives "not asymptotic to |Ω_D|p³", is asserted from "usual configuration-model asymptotics" (L9676–9679). | Prove it, or state it as a hypothesis. |
| G14 | prop:sprinkle-posterior-gap | 9325–9371 | The TV ↛ 0 claim is argued only for variances with fixed positive limits (L9368–9370). The statement covers D→∞, where Var ~ εD diverges. | Prove the TV lower bound in the diverging-variance regime (local CLT), or restrict the statement. |
| G15 | prop:residual-nearly-regular-matching; prop:residual-moment-m1 | 5987–6027; 10133–10147 | Statements conclude uniformly over nonconstant residual degree sequences, but the body says the uniform ε_n error is unproved and the bound is conditional on H_ε (L6020–6026). The H_ε hypothesis is not in either statement. | Add H_ε as an explicit hypothesis in both statements. |
| G16 | prop:window | 6938–6968; header 4054–4059 | "This reduces nothing" (L6962), yet it sits under "Reductions already proved" (L4054–4059). Its hypothesis "the symmetric lower-window statement" is undefined and stated nowhere (L6950, L6965). | Remove from the "Reductions" section, and define or drop the lower-window hypothesis. |
| G17 | status_table.tex (thm:long-step, thm:linear-below-sqrt, thm:deletion-below-sqrt) | table rows; 230, 476, 10436 | The table says "recorded (cited only)". The body says "conditional on Prop. plus-one-recorded", and intro L66–68 calls the long step conditional. | Correct the ledger category and regenerate the table. |
| G18 | cor:long-step-linear; cor:long-step-all; rem:prior-art | 7060–7081; 7083–7107; 7109–7111; intro 89–91 | Intro and the prior-art remark say these two follow from BIM25's Ω(d)-nesting corollary. The proofs use the factor-moment route and cite no BIM25 corollary. | Choose one attribution and make the intro, remark and proofs agree. |
| G19 | rem:(after prop:long-from-moment) | 6981–6987 | Says thm:factor-moment-sparse gives the moment "unconditionally". Its body label is "conditional on IM25" (L996). | Correct the remark. |
| G20 | prop:long-matching-at-least-three; prop:unconditional-matching-gap-all; prop:long-matching-gap | 4017–4041; 4061–4084; 6857–6899 | Labelled "conditional on IM25, PlusOneV1". The proofs use only Hamiltonicity and Dirac. The inventory (L4100–4109) lists them as proved unconditionally. | Make the labels and the inventory agree. |
| G21 | rem:matching-trace-coefficient | 2967–3031 | Contradictory. The coefficient "vanishes at a=1/2" (L3013–3015), but the averaged coefficient "equals 1 at a=1/2" (L3021–3022). Unlabelled heuristic, which also says "a nonzero multiple of 1/n" remains (L3026). | Delete, or label as a heuristic and fix the contradiction. |
| G22 | (narrative) and lem:containment-ratio | 5464–5472; 5488–5655 | L5464–5472 says "no such expansion of the full count is carried out here". lem:containment-ratio (L5488–5655) performs one to cubic order. | Rewrite the narrative to match the lemma. |
| G23 | lem:avoid-overlap; rem:rounds-r52-r60 | 5129–5223; 6327, 6336–6337 | Name clash. The proved lem:avoid-overlap (L5129) is a different statement. The remark says "Lemma avoid-overlap … is not proved". | Rename one of the two lemmas and fix both references. |
| G24 | rem:weak-law-false | 6604–6627 | Title asserts the weak law "is false". The body is a pairing-level sketch, and the transfer to simple graphs is "not done" (L6615–6618). | Retitle as a conjecture or heuristic. |
| G25 | rem:r2star-status; prop:peel-cubic-cancels | 5840–5865; 5765–5803 | The conditional label of prop:peel-cubic-cancels cites only hyp:peel-kappa2. Its conclusion also needs (R2*) (L5798–5802), which the remark says is "proved modulo unrefereed r88 hand steps" (L5842). | Add (R2*) to the label and state its status in the remark. |
| G26 | prop:near-disjoint-miss | 8907–8947 | The negative conclusion ("cannot prove …") is derived under an edge-independence approximation (L8911) that is not stated as a hypothesis. | State the approximation as a hypothesis, or label the result heuristic. |
| G27 | prop:sharp-rate-short | 8058–8106 | Labelled conditional "on the error budget", but the four error sizes are "assumed" (L8077–8081) and not stated as hypotheses. | Add the four size assumptions to the statement. |
| G28 | prop:seq-gao; lem:gao6 | 3654–3668; 3599–3624 | prop:seq-gao is unlabelled. It depends on lem:gao6, a transcription of Gao20 Thm 6 "not re-read at source" (L3621). The intro (L60–61) does not list this dependence. | Label prop:seq-gao conditional on lem:gao6, and read Gao20 Thm 6 at source. |
| G29 | prop:peel-budget | 4383–4426; narrative 4469–4471 | Unlabelled. Its hypothesis is the recurrence, which the text calls unproved (L4428–4432). L4469–4471 says the formal recurrence "solves through every length o(n)". | Label conditional and delete the "solves" sentence. |
| G30 | lem:fixed-moments; prop:peel-moments | 4796–4834; 4836–4838 | lem:fixed-moments is unlabelled, and its proof is "the proof of Lemma band-fourth of PlusOneV1" plus pair-saddle. prop:peel-moments is titled "assumes IM25" but needs the PlusOne lemmas too. | Label both conditional on PlusOneV1 (and IM25 where needed). |
| G31 | program.tex (companion status) | program.tex 190–197, 407–416 | Calls prop:factor-complementary, prop:factor-rate-complementary, prop:factor-dense-host, prop:factor-rate-dense-host, prop:factor-sublinear-colength-one, prop:long-matching-growing, prop:long-matching-at-least-three "Theorems … settle". main.tex labels all of these conditional. | Align the program wording with the labels. |

### LOW (14)

| ID | Label(s) | Line(s) | Gap | Suggested task |
|---|---|---|---|---|
| G32 | (systemic) | 1095–1110; 2943–2944; 3026–3031; 4054–4059; 5840–5865; 6324–6726; 7317–7376; 9013–9015; 10514–10595; program.tex 37, 177 | Round-history narration ("r194", "r200", "r220b", "was refereed in r108") and withdrawn material ("retracted", "withdrawn") remain in statements and remarks. | Move history to notes; keep only current status in the paper. |
| G33 | (dangling text) | 3137–3138; 7883–7885; 3535–3536 | "The screen still blocks …" (undefined "screen"), and a sentence fragment with no subject. | Delete or complete. |
| G34 | (empty sections) | 6767–6771; 10274–10280; 3131–3138 | "Two size-bias reductions" defines ν and pl but states nothing. "An unconditional nesting theorem" promises content and gives none. The header at 3131 has no statement. | Delete, or fill with the intended statement. |
| G35 | (undefined companion names) | 1108; 3053; various | Cited by name with no pointer in this file: "Theorem band", "Lemma band-fourth", "pair-saddle", "laplace", "residual-sharp", "free-flat", "Prop contain-first", "bernoulli-moment", "support-disjoint", "origin-leftover", "cubic-not-identified", "factor-cubic", "config-loops", "pairwise-mass". | Cite each once as [PlusOneV1, label] in the bibliography notes. |
| G36 | lem:matching-cumulant; rem:bim-residual-scale; prop:(two-factor) | 1472–1473; 7368–7370; 618 vs 623–624 | Two labels on one lemma; two labels on one remark; "π_{4-state}" in a five-state sum. | Keep one label each; fix the notation. |
| G37 | (systemic) | 333–338; 2136–2137; 3118–3119; 5822; 7476–7477; 7578 | Identities asserted with "was checked" and no algebra shown. | Display the algebra, or cite the script by name. |
| G38 | cor:subgraph-bias; prop:intersection-var; prop:residual-two-gaps; prop:off-host; lem:deletion-density | 9566; 7449; 10188; 7480–7497; 7002, 7029 | cor:subgraph-bias says "conditional on PlusOneV1" but its proof is elementary. Three statements depend on conditional inputs but are unlabelled. prop:off-host's "with high probability" has no concentration argument. lem:deletion-density's label omits PlusOne. | Fix the labels, and add the whp argument. |
| G39 | (intro) | 75–76 | "The labels in the status table … give the status of every named statement". The table lists 20 labels. | Reword the sentence. |
| G40 | prop:residual-to-peel-weight | 6183–6216 | Its hypothesis is false at m=1 (L6206–6209), so the claim is vacuous there. | State that the m=1 case is not applicable. |
| G41 | prop:selection-reduces | 7378–7409 | Conditional on item (iii), which the text expects to fail as stated (L7389). | Say so in the statement. |
| G42 | prop:im-containment | 5407–5450 | Attributes item (b) to IM25 Thm 1.3 (L5427–5428), but (b) needs the Q⁻¹ bound of IM25 Thm A.1(a) (cited at L5541). | Cite A.1(a) for (b). |
| G43 | outline kcycle-r68 | 6678–6693 vs 6706 | Displayed constants (0.53k⁴ … 1.41·10⁴kD) differ from the status paragraph (0.351k⁴ … 3005kD). | Display one set of constants. |
| G44 | rem:small-n-inv; rem:iii-weighted-n6 | 8840–8855; 9169 | a(C₃∪C₃)/c_n interval [0.885, 0.942] vs the value 0.257 ≈ 0.883·c_n. Rounding inconsistency. | Recheck the rounding. |
| G45 | prop:residual-moment (proof) | 10149 vs statement 10292 | The proof of prop:residual-moment appears before its statement. | Move the proof after the statement. |

## Phase 1 tasks (one per HIGH or MEDIUM gap)

1. G1: Prove the lower bound in lem:decomp-overlap (L5277–5317) and remove "not independently reviewed"; until then, relabel thm:peel-second-moment conditional.
2. G2: Derive the three package identities (c35, k3xxw, k4) symbolically in the text; remove "proved" from prop:mid-window-residue, or label those claims numerical.
3. G3: Write out the joint factorial-moment factorization and the planting step for thm:fixed-degree-factor, or relabel it an outline.
4. G4: Relabel thm:tv-regular-host conditional on hyp:d2phi and McK85.
5. G5: Read McK11 Thm 3 and Cor 5 at source; verify hypotheses and ε for eq:mckay-hit; add to Tools.
6. G6: Add IM25 Thm 2.5/2.6/Lemma 2.7/A.1(a), McK11, CFR02/RW94/KSVW01, FJS19, Penrose and the Janson/Wormald/Hoeffding cites to Tools with source-check status.
7. G7: Define c_m before hyp:mllt; show c_m = ¼K4−T3/12−T1/4 matches the cumulant-constant formulas; show the Var X limits.
8. G8: Derive the a-scaling of Σ_m^{-1} and of the cumulant bound in lem:a-minus-two-class.
9. G9: Prove the tail K>κL² in prop:linear-below-sqrt, or label it conditional and reconcile with program.tex L371.
10. G10: Put prop:kappa34's type-count formulas and certificate statement into the text, or relabel.
11. G11: Display the 50-class limit table and the d_m computation; label lem:sparse-second-diff conditional on IM25.
12. G12: Prove the expansions in prop:signed-matching-host and prop:triple-mass-order, or move them to a numerical remark.
13. G13: Prove |Ω_T|/|Ω_D| ~ π³ in prop:triangle-proxy, or state it as a hypothesis.
14. G14: Prove the diverging-variance TV lower bound in prop:sprinkle-posterior-gap, or restrict the statement.
15. G15: Add H_ε as a hypothesis to prop:residual-nearly-regular-matching and prop:residual-moment-m1.
16. G16: Remove prop:window from "Reductions already proved"; define or drop the lower-window hypothesis.
17. G17: Correct the status-table categories for thm:long-step, thm:linear-below-sqrt, thm:deletion-below-sqrt; regenerate.
18. G18: Choose one attribution for cor:long-step-linear and cor:long-step-all; fix intro L89–91 and rem:prior-art.
19. G19: Correct rem (after prop:long-from-moment) on the unconditional status of thm:factor-moment-sparse.
20. G20: Make the labels and the inventory agree for the three matching statements.
21. G21: Resolve the a=1/2 contradiction in rem:matching-trace-coefficient; delete or label as a heuristic.
22. G22: Rewrite L5464–5472 to match lem:containment-ratio.
23. G23: Rename one of the two lem:avoid-overlap statements and fix both references.
24. G24: Retitle rem:weak-law-false as a conjecture or heuristic.
25. G25: Add (R2*) to the conditional label of prop:peel-cubic-cancels and state its status in rem:r2star-status.
26. G26: State the edge-independence approximation as a hypothesis in prop:near-disjoint-miss, or label heuristic.
27. G27: Add the four error-size assumptions as hypotheses to prop:sharp-rate-short.
28. G28: Label prop:seq-gao conditional on lem:gao6; read Gao20 Thm 6 at source.
29. G29: Label prop:peel-budget conditional; delete the "solves through every length o(n)" sentence.
30. G30: Label lem:fixed-moments and prop:peel-moments conditional on PlusOneV1 (and IM25 where needed).
31. G31: Align program.tex "Theorems … settle" wording with the conditional labels in main.tex.

## Headline

- HIGH: 4 entries (G1–G4), covering 6 statements: thm:peel-second-moment, lem:decomp-overlap, lem:c35-delta, lem:k3xxw-delta, lem:k4-delta, thm:fixed-degree-factor, thm:tv-regular-host.
- MEDIUM: 27 entries (G5–G31). LOW: 14 entries (G32–G45).
- Build: main.tex 134 pages, 0 errors, 0 undefined references or citations after three passes. program.tex compiles (8 pages) after the two fixes.
- The intro's "unconditional" list is not accurate. Item 3 (thm:peel-second-moment) depends on an unreviewed lemma (G1), and thm:uniform-moments depends on an unverified McK11 formula (G5).

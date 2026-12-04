# r145: chain from conj:config-split to conj:Q (audit only, no new proofs)

STATUS (2026-12-04): AUDIT. Result: **there is no chain.** conj:config-split concludes a statement about a *regular* upper graph;
every route to conj:Q in main.tex needs a *binomial* upper graph. The link is not stated anywhere, and main.tex says so itself.
Line numbers: `v2/paper/main.tex` (M) and `v1/paper/main.tex` (V1).

## 1. Link table

| # | Link | Where | Status |
|---|------|-------|--------|
| 1 | conj:config-split: TV(L_{d,m}, mu_D) -> 0 for canonical peel | M:225-237 | OPEN (inputs (iii'_D), (Z2), (A2) or H1/H2/N1 all open; r117 Prop R, r140 Lemma T) |
| 2 | thm:selection-reduces (iv): TV(L,nu_D)->0 plus (iii) gives config-split | M:4593-4624 | PROVED (triangle inequality). Hypotheses (iii), TV(L,nu_D)->0 OPEN |
| 3 | rate-1/3 sandwich G subset G*_0, G*_0 ~ G(n,(1+eps0)d/n), eps0=C3(log n/d)^{1/3}, all d>=C log n | V1:3195 (thm:quant-third-global), used M:4619 | ASSUMED from V1 (itself built on the Kim-Vu proof of BIM25) |
| 4 | matching peel: R=G*_0\G has an m-factor, m=floor(c sqrt(d log n)); G u H is (d+m)-regular inside G*_0 | V1:3680 (thm:matching-peel), V1:3722 | PROVED in V1, needs d >= (log n)^{5/2}. M:8478-8542 show its peel-weight flatnesses 2 and 3 fail as literal identities at n=6 |
| 5 | canonical peel replaces the sandwich posterior | M:239-273, prop:peel-first-not-free M:8456 | STATED. Canonical G-marginal lambda != mu_d (0.0557 at K_6, exact; r117 sec 2) |
| 6 | gluing: config-split + TV(lambda, mu_d)->0 => coupling G~mu_d subset F~mu_D | M:251-255, r117 Lemma 2 | PROVED as a one-line gluing. Input TV(lambda,mu_d)->0 is NOT PROVED and NOT TRACKED (sec 2c) |
| 7 | V1 thm:id-implies-Q: TV(L_{d,m}, mu_{d+m})->0 => G(n,d) subset G(n,d+m), P=1-o(1) | V1:3743-3761 | PROVED, but the conclusion is regular-to-regular (G(n,d+m)=mu_{d+m}). Its proof uses the BIM sandwich G, not the canonical G, so it does not transfer to the M:225 statement |
| 8 | regular increment mu_d subset mu_{d+m} => binomial sandwich G(n,(1-eps)d/n) subset mu_d subset G(n,(1+eps)d/n) | nowhere | NOT STATED ANYWHERE |
| 9 | thm:window | M:913-934 | PROVED, but vacuous (sec 2b). Its hypothesis is H ~ G(n,(1+eps)d/n), binomial, not mu_D |
| 10 | "symmetric lower-window statement" | M:925, M:933 ("the symmetric argument") | NOT STATED, NOT PROVED. No route in repo (sec 2d) |
| 11 | thm:process-to-Q: BIM25 Conj 1.3 (process version) => Q | M:887-911 | PROVED, but the premise is the open BIM25 Conj 1.3. Does not involve config-split |
| 12 | sec:peel-gaps | M:8444-8542 | RECORDS gaps. nm-not-flat (M:8478) and zd-not-flat (M:8519) show flatnesses 2, 3 fail literally at n=6 |
| 13 | conj:Q itself | M:217 | OPEN. Fixed-eps version is BIM25 Thm 1.1 (M:9603). eps->0 version open |

## 2. What follows if config-split is proved exactly as stated

(a) **Theorem obtained.** Canonical-peel F = G u H ~ mu_D (TV o(1)), with G subset F subset G*_0 (V1:3689).
With link 6 (extra input TV(lambda, mu_d)->0) one gets a coupling G ~ mu_d, F ~ mu_D, P(G subset F)=1-o(1), D=d+m, m=Theta(sqrt(d log n)).
That is a **regular-to-regular Chernoff-length increment** (the object of V1 thm:id-implies-Q). Nothing binomial.

(b) **Upper half of Q: no.** Q needs H ~ G(n,(1+eps)d/n) with G subset H. Config-split outputs F ~ mu_D (regular). Obstructions:
 - Type mismatch. A regular law and a binomial law have different supports (same argument as M:4630-4632), so F cannot be replaced by H.
   Putting F inside a binomial graph at rate eps needs a second sandwich "mu_D subset G(n,(1+eps)d/n)", which is Q's own content.
 - Rate. F lies in G*_0 at rate eps0=(log n/d)^{1/3}, not the target eps=sqrt(log n/d). Config-split does not shrink the host.
 - M:8566-8567 and M:9597-9598 say it directly: the remaining routes to Q are BIM25 Conj 1.3, or "a new coupling whose output is binomial rather than hybrid".
   M:94-96 lists "Chernoff-scale sandwich" and "identification of the matching peel" as separate remaining items.
 - thm:window is circular in practice: its hypothesis at eps=C sqrt(log n/d) (<= eps0) *is* the upper half of Q, and the (G,G*_0) coupling
   is never used in the proof (M:929-934). It reduces nothing.

(c) **Extra input: TV(lambda, mu_d)->0, i.e. (iii') at degree d.** Stated in prose (M:249-255; r117 Lemma 1, Lemma 2), tracked nowhere as an open item:
STATUS.md r131/r137 (iii'_D) and r132/r138 (A2) are at degree D; r113 mentions the G-marginal only as the reason the statement was rewritten;
PLAN.md r143-r148 do not list it. It is a separate open statement (no proof, no MC, any range). Add it to the r143 dependency map.

(d) **Lower half.** Nothing. Needed: G(n,(1-eps)d/n) subset G, G ~ mu_d. By complementation it becomes an upper-half statement at degree n-1-d,
but the repo never sets that up for the Chernoff window, and for sparse d the complement is dense, outside every range below.
M:1009 and M:6887 discuss "the lower graph" only for regular chains (reweighting by upper-graph counts). Link 10 is an unsupported "symmetric argument".

## 3. Range check

Inputs and their proved ranges:
 - rate-1/3 sandwich: all d >= C log n (V1:3195), assumed from V1/BIM25.
 - matching peel (link 4): d >= (log n)^{5/2} (V1:3682). conj:config-split (M:227) says only d->inf, wider than its own construction.
 - (Z2) relvar of Z_d under mu_D: d = o(n^{2/5}(log n)^{-1/5}) under Hyp gao6 (thm:growing-degree-gao, r130b); d^3=o(n) via thm:growing-degree-factor;
   linear d via thm:factor-moment (M:328-335, needs min(D,n-D)=Theta(n)). Window n^{2/5} <~ d = o(n) OPEN (r136; r142: (M) alone n^{1/2}/log n, wall n^{2/3}).
   This is under mu_D, not nu_D: the transfer needs (R1),(R2) (r135), open.
 - (iii'_D), (A2) / (H1,H2,N1): NO proved range (r131: MC n=12,14, D=3 only; r137: exact n<=8; r132: grows with n at fixed (d,m)). r140 Lemmas S/T are reductions, not ranges.
 - TV(lambda, mu_d): none.
Intersection of what is *proved*: **empty**, since (iii'_D) has no range at all.
Conditional on the open inputs the window would be (log n)^{5/2} <= d = o(n^{2/5}(log n)^{-1/5}), and only under Hyp gao6 (Gao20 Thm 6, a black box).
Versus BIM25 as main.tex describes it: Thm 1.1 gives the sandwich at fixed eps for every d >= C(eps) log n (M:9603-9605), which already covers that window at fixed eps.
Config-split's conclusion is a different (regular) statement, and the regular increment is already proved without it by thm:free-chernoff-recorded
(M:202-209, d+m=o(n^{1/3}), exact uniform marginals) and, for all-linear margins, thm:long-step. The only new slice is n^{1/3} <~ d+m, d = o(n^{2/5}): a regular increment, not Q.

## 4. Verdict
1. config-split is **disconnected from Q** as main.tex has it. It is a sufficient-but-far route to a different theorem (regular Chernoff increment).
2. No link turns a regular upper graph into a binomial one (link 8); thm:window is vacuous; the lower half has no route (link 10).
3. main.tex itself lists Q's routes as BIM25 Conj 1.3 or a binomial-output coupling (M:8566, M:9597). Config-split is neither.
4. Rounds r113-r142 work on inputs of a statement that, if proved, adds only n^{1/3} <~ d <= n^{2/5} to an already proved regular increment.
5. TV(lambda, mu_d)->0 is an untracked open input of even that weaker conclusion.
6. Shortest list for a publishable "regular Chernoff increment, (log n)^{5/2} <= d = o(n^{2/5}(log n)^{-1/5})": (iii') at D, (iii') at d, (Z2) under nu_D, and (A2) or H1+H2+N1. Four open statements, none proved at a growing range; small gain over thm:free-chernoff-recorded.
7. For Q itself: BIM25 Conj 1.3, or a binomial-output thinning of the rate-1/3 residual, or a quantitative-eps form of BIM25 Thm 1.1. None is touched by r113-r142.
8. Recommend: stop counting config-split as progress toward Q; decide in r148 (prior art) whether the regular-increment slice justifies four hard inputs.

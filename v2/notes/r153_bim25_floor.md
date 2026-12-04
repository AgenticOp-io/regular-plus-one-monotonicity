# r153: is BIM25's lambda floor real? (2026-12-04)

Source: arXiv:2510.20765, PDF pages rendered to PNG (pdftoppm, 110 dpi) and read as images, so the Greek letters are now certain.
Pages read in full: 7 (Thm 2.4), 17 (Thm 4.1, Claim 4.2), 19 (end of Thm 4.1 proof, Lemma 5.1), 20 (Lemma 5.2), 21 (Lemma 5.3 + proof),
23-39 (Thm 6.1, Lemma 6.3 + Claims 6.4-6.6, Lemmas 6.7/6.9 + Claims 6.8/6.10, Cor 6.11, Lemmas 6.12-6.15, proof of Thm 6.1,
Lemma 7.1 + Claim 7.2), 44-45 (Lemma 9.1, proof of Thm 2.4).
Not read: p18 (middle of Thm 4.1 proof), p22 (end of Lemma 5.3 proof), Section 8 proofs (pp 39-44), Section 3, Sections 10+.

## 1. The hypotheses, verified from the images
- Lemmas 6.3, 6.12, 6.13: `log^{-3} n <= lambda << 1`. Lemma 6.15: `log^{-3} n <= lambda, mu << 1`.
  Lemmas 6.7, 6.9 and Cor 6.11: `(1/64) log^{-4} n <= lambda << 1` (6.7), `log^{-4} n <= lambda` (6.9, 6.11).
  The text on p30 says the log^{-4} bound exists because 6.7/6.9 get applied at lambda/log n. r151 finding 2 was transcribed correctly.
- In Thm 6.1 (`1/n << 1/C << 1/C0 << eps <= 1`, `1/C << sigma, mu << 1`), `lambda = max{mu^2/log^2 n, (n log n/m)^{1/4}}`.
  Lemma 7.1 has `1/C << mu << 1/C0 << eps`, `eta = C0 max{mu/log n, (n log n/m)^{1/8}}`; Thm 2.4 has the same eta and quantifier order.
  So **mu is a fixed constant chosen before C**. It is not a parameter that can go to 0 with n as stated. v1's `mu = eps/(100 C0)` is fine
  only for fixed eps.

## 2. Where the floor is used: nowhere in a proof
I checked every step of each proof listed above for a use of `lambda >= log^{-c} n`. None uses it. What the proofs actually use:

| Lemma | condition actually used | where |
|---|---|---|
| 6.3 (Claims 6.4-6.6) | `lambda*delta >= C0 log n`; `l1 >= 1`, i.e. `delta^2 d^2 < lambda n/(2*10^7)` (uses `d, delta <= n^sigma`); `lambda << 1` | p24 (choice of l1), p25-29 |
| 6.7, 6.9 | `lambda*delta*d >= C log n`; `delta*d*m <= lambda n/(2*10^3)` | p30-33 |
| 6.12, 6.13 | `lambda*delta >= C log n`, `delta >= C eps log n`, `10^3 d <= lambda n` | p33-35 |
| 6.15 | `lambda*mu*n >= sqrt n >= 10 d`, `lambda^2 mu delta >= C log n` | p35-36 |
| 5.1/5.2/5.3 | no floor; Lemma 5.3 has none even in its statement | p19-23 |

Thm 6.1 applies 6.15 with `mu_{6.15} = lambda/10^8` (p37), so the 6.15 conditions become `lambda^2 >= 10^9 n^{-1/2}` and `lambda^3 delta >= 10^8 C' log n`.
All of these are **polynomial** conditions, and the `(n log n/m)^{1/4}` term satisfies them for `m <= n^{1+sigma}`, since it is `>= n^{-sigma/4}`.
In the proof of Thm 6.1 (pp36-37) the checks of I1, I2, I3 (via Cor 6.11 at `lambda/log n` and at `lambda`), I4, I6 all use only the
`(n log n/m)^{1/4}` term together with `delta >= eps C log n`. **The log^{-3}/log^{-4} floors are a proof artefact: stated, never invoked.**
The only job of the `mu^2/log^2 n` term inside Thm 6.1 is to keep lambda above those floors when `m >~ n log^{13} n`.

## 3. But the mu term has a real job: Thm 4.1 needs eta*d >= C0
Thm 4.1 (p17) has absolute constants: `0 < 1/C0, eta << 1`, `eta d >= C0`, `eta^2 delta >= C0 log n`. The footnote on p17 says
eta*d >= C0 is what forces the `mu/log n` term. Example: d = C log n and delta = omega(log^8 n) give eta = C0 mu/log n and eta*d = C0 mu C, which is >= C0 only because C >= 1/mu.
It is used in Claim 4.2 and at the end of the proof (p19, "eta d >= C0 implies eta n >= C0"). Reading the footnote: one vertex of Z in N(y) costs a
relative 1/d, which has to sit below eta. **So the true floor is eta >~ C0/d.** It is intrinsic to the Thm 4.1 switching (error is never below 1/d),
and it is not a polylog floor.

With mu dropped, `eta = C0 (2 log n/delta)^{1/8}`, and `eta d >= C0` iff `delta <= 2 d^8 log n`. That holds whenever `delta <= d`, which covers
`m <= dn/2`. In particular it holds in the sandwich regime v1 uses (`delta ~ eps d`, eps small). It fails only for `delta >> d^8 log n`, where mu (or an
explicit `C0/d` term) is needed.

## 4. Uniformity in eps (branch d < n^sigma)
In every proof read, eps appears only through `delta >= eps d >= eps C log n`, used to get `delta/log n` large:
- p36: `delta >= eps d >= eps C log n`
- p37: `(delta/log n)^{1/4} >= 10^8 C'`
- Lemmas 6.12/6.13: `delta >= C eps log n`
- p38: `(C eps)^{3/8}`

Thm 4.1, Lemma 5.2, Lemma 9.1: no eps. I found **no use of the ordering `1/C0 << eps`**: C0 only has to beat absolute numbers (20, 45, 400, ...).
So for d < n^sigma, the proof supports this restatement, which I have not written out line by line:
> Thm 2.4' (d < n^sigma branch). There are absolute C0, K such that if `d >= 4`, `delta = 2m/n >= K log n`, `m <= n^{1+sigma}`,
> `delta <= 2 d^8 log n`, then whp the edge-ratio bound holds with `eta = C0 (n log n/m)^{1/8}`.

Here eps enters only through m >= eps*dn/2, i.e. the condition is `eps d >= K log n`. **eps -> 0 is allowed provided eps*d/log n -> infinity
(or >= K).** The quantifier "C depends on eps" just encodes this.
Not covered: the d >= n^sigma branch (Lemma 8.1, p44). Its proof has an explicit `(8k/eps)^k` and `n-1-d >= eps n/3`, with k = k(sigma). That branch is
genuinely eps-dependent, and I did not read it.

## 5. Square-root loss in Lemma 7.1 (r151 finding 4), now checked on p38
The |B| bound is `|B| <= (2 C0 lambda + 2d^2/n) 10n/eta <= eta n/20`, which needs `eta^2 >= 400 C0 lambda`. It is a Markov bound on the excess
path count (bad set of measure lambda/eta, then require that measure <= eta). So **upper error ~ sqrt(lower error) is intrinsic to the Claim 7.2
mechanism**, not slack. r151's "1/5 is the ceiling from this mechanism" stands. Lemma 7.1 also needs `d <= n^sigma <= eta sqrt n/100`, which is
polynomial and harmless.

## Verdict
- **The log^{-3} n (and log^{-4} n) floor is a proof artefact.** It is stated in Lemmas 6.3/6.7/6.9/6.12/6.13/6.15 and Cor 6.11 but used in none of
  their proofs. The conditions actually used are polynomial and are met by the `(n log n/m)^{1/4}` term. r151's consequence, that mu cannot go below
  (log n)^{-1/2}, is withdrawn.
- **The mu/log n term in eta is not needed for the floor but is needed for Thm 4.1's `eta d >= C0`.** That condition is a real floor `eta >~ 1/d`.
  It is automatic when `delta <= 2 d^8 log n`, so in v1's regime (`delta ~ eps d`) mu can be dropped.
- **Uniformity in eps (d < n^sigma):** the proofs read depend on eps only through `delta >= K log n` with K absolute. So BIM25's upper bound for
  d < n^sigma plausibly holds with absolute constants and error `C0 (log n/delta)^{1/8}` whenever `eps d >= K log n`. This is what r150's exponent
  calculus assumed for the 1/9 rate.
- **Still unverified:** p18 and p22 (parts of the Thm 4.1 and Lemma 5.3 proofs), all of Section 8 (d >= n^sigma, explicitly eps-dependent), and how
  Thm 2.4 feeds Thm 1.1 (Section 3, Section 10 lower sandwich, which has its own `1/C << eta << eps`). The restated Thm 2.4' is an inference from
  reading, not a written proof. Nothing here raises the exponent: 1/8 (hence rate 1/9) is what the proof gives, and 1/5 or 1/3 still need the
  improvements listed in r151.

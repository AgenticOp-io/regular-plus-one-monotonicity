Outcome: PARTIAL. Exact chi^2 at fixed host edge count M is computed for n<=8 (all tiny, 1e-3 or less, no growth visible); the MC estimator at n=10,12 has noise 7e-3..4e-2, far above the signal, so it neither confirms nor refutes. (R1) is NOT proved.

# r137: (iii'_D), chi^2(nu_D | mu_D)

Script `scripts/r137_iii.py` (`python -I`, asserts, PASS, ~8.5 min).

## Set-up (from r135 Lemma H, exact)
The edge-count factor cancels, so condition the host on e(X)=M (G(n,M)). With k=Dn/2, m=M-k, K=C(n,2)-k:
h_M(F) = E[1/N_D(F u R)], R a uniform m-subset of the K edges off F (N>=1 automatically, F is a factor). nu_M = h_M/E_mu h_M * mu, and
1+chi^2_M = E_mu h_M^2/(E_mu h_M)^2 = |Omega_D| sum_F nu_M(F)^2 (asserted). dTV <= sqrt(chi^2_M)/2 (asserted).
Fixed-M is the cleaner object: no N=0 hosts, no Bernoulli mixing. The r135 chi^2 (Bernoulli p) is a mixture over M.

## A. Exact (all iso types, zeta transform over 2^K completions)
| n | D | M | #types | chi^2_M | TV |
|---|---|---|---|---|---|
| 6 | 2 | 10 / 13 | 2 | 4.0e-3 / 0 | 2.2e-2 / 0 |
| 7 | 2 | 14 / 17 | 2 | 1.1e-4 / 2.8e-7 | 4.5e-3 / 2.2e-4 |
| 8 | 2 | 18 / 23 | 3 | 1.2e-4 / 1.1e-8 | 3.8e-3 / 4.0e-5 |
| 6 | 3 | 12 / 13 | 2 | 9.6e-6 / 0 | 1.1e-3 / 0 |
| 8 | 3 | 20 / 24 | 6 | 9.3e-4 / 1.1e-6 | 1.2e-2 / 3.8e-4 |
(M = k + half or three quarters of the off-F edges; the second M is denser.) chi^2_M falls sharply with density. At fixed density 1/2 and D=2 it is 4e-3, 1e-4, 1e-4 for n=6,7,8: no growth.
n=6 is degenerate (2 types), so the trend rests on n=7,8. Data are far too small to say anything about n->infinity.

## B. Variance-reduced estimate at n=10,12 (did not resolve)
Estimator: chi^2 ~ (mean(a a') - mean(a)^2)/mean(a)^2 with a=1/N(F u R), a'=1/N(F u R') independent completions of the same F (unbiased numerator, F ~ mu by pairing model, delta-method se).
| n | D | M | S (F's) | estimate | se | cv of a |
|---|---|---|---|---|---|---|
| 10 | 2 | 28 | 20000 | +1.9e-3 | 6.6e-3 | 0.60 |
| 10 | 3 | 30 | 8653 | -2.6e-3 | 1.5e-2 | 0.89 |
| 12 | 2 | 39 | 2923 | -2.9e-3 | 1.6e-2 | 0.56 |
| 12 | 3 | 42 | 652 | -2.6e-2 | 4.1e-2 | 0.76 |
All consistent with 0 and with 1e-2. Noise ~ cv(a)^2/sqrt(S); the pure-Python DP costs 5-200 ms per N, so S ~ 1e6 (needed for 1e-3 at n=12) is out of reach. Needed next: a control variate for a (e.g. a cheap SSC predictor from triangle/4-cycle counts of F u R) or a compiled counter. The cv of a is O(1) at fixed M (versus lognormal in Bernoulli G(n,p)), which is the SSC picture, but it is a measurement at n<=12, not a bound.

## C. Proof of (R1): not obtained
What a proof needs: chi^2_M = E[h^2]/(Eh)^2 - 1 where h^2 = E_{R,R'}[1/(N(F u R) N(F u R'))]; by Lemma H this is a second-moment statement for
three D-factor counts of overlapping hosts (F u R, F u R', and, after averaging F, X1 n X2), with F pairing-model uniform. The pairing/switching second-moment method
(r129) controls moments of cycle counts of F, but here one also needs a *lower* tail for N (inverse moments, cf. r138's J = nbar*mean(1/N)), and a uniform-in-F version of
"N(F u R)/E N is a smooth function of cycle counts". Neither is in main.tex; I did not find a shortcut. Retire: no Jensen/CS trick works, since both sides of 1/(ab) vs 1/(a b') are within 1+O(chi^2) of each other (the bound would have to be sharp).

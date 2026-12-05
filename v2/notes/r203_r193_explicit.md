# r203: re-derivation of prop:r193-explicit

**Outcome: proved (no change to main.tex).** Delta^2 Psi0 = T log z - q/2 - q/(2n) + O((1+T)^2/n^2); the 1/n coefficient is -q/2 and its T-dependence cancels (2qT - qT - qT = 0).

Derived from main.tex (definitions, Lemma r193-hosts, IM25 Thm 1.3 for beta) without reading earlier scripts. Script: `v2/scripts/r203_r193_explicit.py` (`python -I`, asserts pass).

What the script checks:
1. Exact Fractions: Step 4 arithmetic for random q,T; n^2/(2N0)=1+1/n+1/(n(n-1)) and n^3/N0^2=4n/(n-1)^2 (Step 2); tr(K0 S_X)=2m/(n-1) exactly, sum x_j^2 = 4n-6T / n / 0 and m = n-T / n/2 / 0 for U, F_i, empty (Step 3), for n=8..12.
2. Brute force, all perfect matchings at n=6,8,10: E C(T,t) = (1/(2^t t!)) prod_{i<t}(1+1/(n-2i-1)) exactly (lem:r193-overlap).
3. Psi0 computed straight from the definitions (beta = b1 + eta, eta=-lambda^-1 Q^-1 v, M, W, mpmath 40 digits, no Taylor expansion), D=round(0.4n), n=12..32, T=0,1,3: n^2 R/(1+T)^2 with R = Delta^2 Psi0 - T log z + q/2 + q/(2n) stays bounded and stops growing (T=0: 10.1, 12.1, 7.0, 7.0 for n=12,16,24,32; T=1,3: |.|<0.7); n(Delta^2 Psi0 - T log z + q/2) + q/2 -> 0 (e.g. 0.84, 0.76, 0.29, 0.22 at T=0). So the coefficient -q/2 is right.

Hand re-derivation of Step 2: f''(0)/2*(n^2/2-2nT+T^2) gives -q/2(1+1/n)+2qT/n; f'''(0)/6*(3n^3/4) gives -q(q+2)/(2n). Step 3: Delta^2 log|Q| = 2T/n - 1/n; Delta^2(n log Lambda) and the log M term -qT/n as in the text. All agree.

Caveat: the O(.) error bounds (Lemma r193-hosts bounds on eta, cubic sums, tr H^2) were re-read, not re-proved independently; step 3 in the numerics supports them only at n<=32. The O(1) cancellation is not a tuned fit: it is the exact algebra in item 1.

# r85: re-audit of sec 4(f) of thm:kcycle-r68 (first-run marginals p_us)
Script: `v2/scripts/r85_sec4f.py` (exact Fractions, `python -I`, asserts pass, prints `r85 PASS`). Regime k>=3, 3<=D<=n/(10k), n>=100k^2+1000k. b=1.2D/n<=1/25, lam=1.44D^2/n, c1=25/24, x=D/n<=1/30.
Laws: the first run uses base beta_j (max deg<=D, |F|<=2, deficit<=2k-2, W exchangeable) and its Q = beta_j with us forbidden (|F_s|=3, d_s>=D-3, deficit<=2k). r82's Lemma A'_gen covers both. Roles: v-role = chain vertex u=v_{j-1} (d_v>=D-1>=2), u-role = s (d_s>=D-2, so D/d_s<=3, D=3,d_s=1 worst).

## Step table (r68 sec 4(f)); status
| step | text | derived by | r85 |
|---|---|---|---|
| p=(t-z)/(1+delta(1-q)) | identity | r84 (separate) | TAKEN AS GIVEN; n=8 brute force consistent (8 cases, D=3,4, j=3,4, all first-run pairs) |
| t=(d_u-sigma_u)/(n-k), W-exchangeable | exact | r82 sec 1 | rechecked exactly at n=8 |
| sigma_u<=(k-1)b, P(us)<=b | Lemma A'_gen, h=0 | r82 | den>=0.9nD rechecked incl. |F|=3, h<=2D+2 (part 1) |
| 1+eps=(1+tau)(1-zeta)/(1+eta), eta=(d_v/D)[(delta-a_v/d_v)-delta q] | algebra | r77 | exact at n=8; eps=(tau-zeta-tau zeta-eta)/(1+eta) |
| tau: |tn/d_u-1|<=3.7k/n | r77: 3.604k | r77, here | tau=(k-n sigma/d_u)/(n-k), opposite signs: <=3.6036k/n |
| b/t<=4.1 | t>=(d_u-0.12)/n | r68 | sup=3.6/0.88=4.0909 (D=3,d_u=1) |
| zeta=z/t<=20/n | z<=2b lam^d/d! | r77 18.14 | 18.137 (factor 2); 16.589 with r82's 11/6 |
| delta-a_v/d_v=A-B, A,B>=0 | 1/(d-K)-1/d=K/(d(d-K)) | r77 | exact at n=8 (signs, K<=d_v-1 on A) |
| A small-K 30.7/n | a_v(2/d^2)E[K|A], E[K|A]<=c1(lam+b) | r77 | 30.67 (D=3) |
| A tail 18/n | a_v P(K>=m|A), T=129.6 | r77 | 18.00 with ct=2c1; 16.50 with r82's 275/144 |
| B: E f/d 5.0, small 2.5, tail 18 | f<=2, Q(ws)<=b, E[1_ws K|A]<=2.1b(lam+b) | r77 | 5.00, 2.47, 18.00 (r82: 16.50) = 25.47/n (23.97) |
| |delta-a_v/d_v|<=100/n | | r77 48.67 | 48.67/n (r82 tails: 47.17/n) |
| |eta| | dd+(2+dd x)1.2 | r77 53.1 | 53.01/n (51.45/n) |
| |eps_us|<=(3.7k+150)/n | | r77 (3.653k+72.2) | (3.653k+72.18)/n; with r82 tails (3.652k+69.00)/n |
| R_sigma<=k(3.7k+150)/n^2 | sigma_u/d_u=sum d_s(1+eps)/(nD) | r77 | holds (d_s<=D, k-1 terms) |
| orientation d_v>=2 | | r68 sec 6, r82 | confirmed (u=v_{j-1} has d>=D-1) |
| T=129.6, Zs=66.3552 | | r74, r79 | recomputed D<=400 exactly; larger D from r74/r79 |

## Findings
- **No stated (f) constant fails.** 3.7k, 150, 100/n, 20/n, 4.1 all hold with room (~2x). The theorem's coefficients are unaffected.
- (f) uses only the FIRST moment E[K|A] and the tails P(K>=m|A), not E(K)_2, so the r78/r81 slip (dropped 1{vw} in E_Q(K)_2) does not touch (f). The vw term is in the first moment too: E[K|A]<=c1(lam+b), b=lam/(1.2D), already included.
- The first-run |F_s|=3 case: only Lemma A'_gen's denominators matter (|F_x|+|F_y|<=6); den/(nD)>=0.9 holds with h<=2D+2 and deficit<=4k for all k tested (part 1). Fine.
- f<=|F_v|<=2 and a_v<=2 are crude: in the first run v-role is a path end, so |F_v|<=1 and a_v<=1. Slack only.
- Minor: text's tail factor 2c1=2.083 is above r82's derived 275/144=1.910; using r82 improves (3.7k+150) to (3.652k+69.0).
- Part 1 is checked for sampled k (3..399, 10^3, 10^4, 10^6), a sum-of-separate-maxima bound that is decreasing in k; not a closed-form monotonicity proof.

## PROVED vs TAKEN AS GIVEN
PROVED here/by cited rounds: every (f) bound above, conditional only on the inputs below. TAKEN AS GIVEN: (1) two-switch identity with f-term (r84); (2) Lemma A'_gen, W-exchangeability, moment bound E[(K)_m|A], z<=(11/6)b lam^d/d! (r82, proved there); (3) T, Zs for all D (r74/r79); (4) sec 4(e),(g) bookkeeping that consumes R_sigma (r86), and the product sec 5. The n=8 brute force checks identities/algebra only (large-n inequalities are vacuous there; the |F_s|=3 Q is not enumerated here, r82 did that). Unrefereed.

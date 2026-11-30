# r75: check of Lemma A' and of the r68 sec 2/4/5 constants
Scripts: `scripts/r75_lemmaA_driver.py`, `scripts/r75_constants_exact.py` (exact Fractions, no floats in asserts). main.tex untouched.

## 1. Lemma A' (exhaustive)
r69's `r69_lemmaA_brute.py` is NOT new to this round (r68's "no brute-force" note is stale). Its `__main__` dies silently (rc=1, no traceback) mid-run
on this ARM64 box (memory in `r66b_brute.graphs`), so `r75_lemmaA_driver.py` runs each (degree sequence, seed) in its own subprocess.
Result: 10 degree sequences (n=8,9; D<=4; regular and non-regular), 2 seeds, F with 0..4 random pairs, H0 with 0..3 edges, random x,y:
**20/20 runs pass, 0 assertion failures, 376 nonempty instances.** Checked: images land in S0, (G,a,b)->G' injective, #forward >= M-excl per graph,
#preimages <= d_x d_y, hence |S1|(M-excl) <= |S0| d_x d_y. Not tested: the final inequality at large n (vacuous at n<=9; the counting steps are n-free),
and the regime step "denominator >= 0.9 nD" (checked arithmetically in sec 2 below). Also F sets with 3-4 pairs at one vertex were included (the paper assumes |F_s|<=2; excl uses the true |F_x|,|F_y|), still pass.

## 2. Constants re-derived exactly
PASS (exact): denominator >= 0.9nD on regime corners (k<=1000, n up to 1000 n_min, D=3 and D_max); b=1.2D/n<=0.04; E(K)_m factor<=2;
b/t<=4.1 (tight at D=3: 4.0909); dv>=D/3 and dv(dv-1)>=D^2/18 for all D<5000; 3.74 and 4.7 (actual 3.65, 4.64); 135k+170D; R2 constants 466 (true sup 138), 37.5, 932, 75
(the stray "18" is valid, since (K)_2/(dv(dv-1)(dv-K))<=1); T=129.6, Zs=66.3552 (direct scan at x=1/30, D<400, exact match; h(j+1)/h(j)<0.34; h(3)=39.8);
sigma/d_u constants; Sigma<=0.02; 0.52; b_j sum and f1 (exact); sec 5 k-only collection: true coefficients 0.3561k^4+9.543k^3+361.78k^2 <= 0.36, 9.6, 365.

FLAGS (plain):
 1. **Omitted cross term (already found in r73, confirmed here exactly).** The bound in the task, 0.36k^4+9.6k^3+365k^2+1.4e4kD, drops -Sigma*k(k-1)/(2n); its n^-2 size is k^4/6+5k^3/6-k^2.
    Corrected k-only part: 0.5228k^4+10.377k^3+360.78k^2 <= 0.53k^4+10.5k^3 (+365k^2). Matches main.tex's corrected constant. The numerical eps is far smaller, so only proof validity was affected.
 2. **c_D margin is 0.24 out of 14000.** 1.1*c_D = 13999.76 with exact Zs=66.3552, but 14000.18 with Zs rounded to 66.4 (what r68/r73 print uses). The 1.4e4 is true only with exact Zs; safer to state 1.41e4.
 3. **NOT reproducible from the text:** the constants in sec 4(e), (g): 13.8k+18D, 85D, 4.2T, 7k^2+153k, 8.5Zs, 153k, 1260D, 82.4T, 4.5(k+1), and the final 7.1k^2+327k, 1270, 8.6, 84.
    The (g) line contains a literal "..." and the derivation is not written out. Only consistency was checked: sums of the pieces I could reproduce (170+932+85+18=1205 <=1270; 75+4.2 <= 84; 8.2<=8.6) fit under the stated totals.
    So these remain hand-unverified; I did not independently derive them.
 4. r73's check script prints "1.1*c_D=14000 <= 1.4e4" without asserting it (see flag 2).
 5. Only a sample of (D,dv,x) were scanned for T (D<400); the closed-form argument (r69 sec 1) covers all D, and I re-checked its ratio steps exactly.

## 3. Verdict
Lemma A' counting steps: verified. Reproduced constants: all correct, no sign/factor slip found among them. Unverified: the sec 4(e)/(g) assembly constants (flag 3). One tight margin (flag 2).

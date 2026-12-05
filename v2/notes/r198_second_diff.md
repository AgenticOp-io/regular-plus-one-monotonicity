# r198: lem:sparse-second-diff (2026-12-04). Verdict: PROVED (given Step 5 of thm:mllt-sparse; the annulus step is not used)

## Does r195 cover every a^{-2} contribution? Yes
`r195_midfail_symbolic.py` uses `contraction(law, ells, M, tens)`, which is an einsum over **all** colour indices. Its inputs are
the full symmetric cumulant tensors of pi_m (every joint cumulant, one-colour factor kappa_6 included) and the **full** exact
Sigma_m^{-1} (host-host, host-factor and factor-factor entries). It never splits Sigma^{-1} into J/a + O(1), and never sorts
diagrams by "J used twice". So both r196 objections (three-factor-edge kappa_6 diagrams, O(1) Sigma^{-1} entries) are in its
input by construction. The script proves more than the a^{-2} cancellation: the complete n^{-1} coefficient is d_m(a,lam) = -m/4,
identically in Q(a,lam), for each m.

`v2/scripts/r198_second_diff.py` (`python -I`, ~1 min, asserts only) reruns r195 and adds three checks:
1. Coverage. Sigma^{-1}_{GG} and Sigma^{-1}_{GF} are nonzero, the one-colour factor kappa_6 is nonzero, and Sigma^{-1}_{FF} = lam/(a(lam-a)).
   Zeroing the host row and column of Sigma_2^{-1} changes d_2 (the result is a rational function, not -1/2). So the O(1)
   entries matter, and r195's identity contracts them.
2. Weight -1. The n^0 limit of {4} and {3,3} equals the c_m of lem:cumulant-constant exactly, and c_3+c_1-2c_2 = 0 in Q(a,lam).
3. Edge sums. For all 50 Wick classes M of the weight -1 and weight -2 packages, n^{-w-1} W_M(n) is a rational function of n
   with a finite limit. So W_M = n^{w+1}(w_M + O(1/n)), with a constant that depends on M only.

## Proof (now in main.tex)
Re h_m (Step 5, exact Gaussian, s=16, ell_0=220) is a finite sum of multiset packages of weight w = r - sum(ell)/2 <= -r/2.
- Packages with w <= -3 total O(n^{-2}a^{-3}) by lem:edge-cumulants.
- Each package with w in {-1,-2} equals sum_M c_M(a,lam) W_M(n). Here |c_M| <= C a^w after rescaling, uniformly for
  lam-a>=c and 1-lam>=c, and W_M(n) depends on n only. So the package is n^{w+1} sum_M c_M w_M + O(n^w a^w).
- At w=-1 the main part is c_m, whose second difference is 0; the remainder is O(n^{-1}a^{-1}).
- At w=-2 the main part is n^{-1} d_m = -m/(4n), whose second difference is 0; the remainder is O(n^{-2}a^{-2}).
- Total: Delta Re h = O(n^{-1}a^{-1}), since na^2 >= omega^2.

The old structural proof is kept in main.tex as "superseded". Remark rem:long-step-window point (ii) and route (c) are updated.

## Not done / caveats
- Correctness rests on the r185/r195 Wick machinery. Its checks: a brute-force Gaussian selftest, McKay-Wormald c_1,
  exact counts of regular graphs, and agreement between the r185 grid and the r195 field computation. I did not re-derive
  the machinery independently.
- prop:mid-window-residue's "Consequence" claims a sharper Delta Re h = O(n^{-1}+n^{-2}a^{-3}). That still needs the
  O(1/n) corrections at weight -1 to have a pole-free second difference, and it is not proved here. The lemma only needs O(n^{-1}a^{-1}).
- Downstream theorems still inherit the annulus gap (A) of thm:mllt-sparse (r197).

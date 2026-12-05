# r217: residual window, nearly-regular matching moment

Verdict: **downgraded** (not repaired, not sound as written).

## Who is right
- lem:residual-window-means (Lemma, ~10075): E_g Y = #PM(K_n) * N(g-1)/N(g) (McKay count, containment of a fixed perfect matching). Between constant sequences delta*1 and (delta+2)*1 the mean ratio is exp((1+o(1)) n log(n/delta)). This is a direct consequence of the configuration prefactor and is the one that holds.
- prop:residual-nearly-regular-matching (~9939) claims Var Y/(E Y)^2 -> 0 uniformly over g in the eps_n window, with error O(eps_n) "tracking the principal term shift". That error term was never derived. The window lemma shows the principal term moves at scale n log(n/delta) in the mean, so the remark is not a valid explanation of an O(eps_n) error.
- A first-order sensitivity estimate (not verified, no script run) of log(E[Y^2]/(EY)^2) under a per-vertex shift of size eps*delta suggests a movement of order n*eps/delta, not eps. Treat as a warning, not a proof.

So the lemma stands; the proposition's uniform error bound does not.

## What changed (v2/paper/main.tex)
1. prop:residual-nearly-regular-matching: title marked conditional; proof's error sentence replaced by an explicit "not established" paragraph; the bound is conditional on an unproved uniform error bound (H_eps). Proved only for constant g.
2. thm:residual-moment-m1 (corollary): uniformity over the window is marked conditional; constant-g case stays proved via thm:residual-matching-constrained.
3. prop:residual-to-peel-weight: title marked conditional; its m=1 input is the downgraded proposition.
4. Program paragraph (~10484): "settle unconstrained (nearly) regular matching moments" now says only regular moments are settled; nearly regular is conditional.

Build: pdflatex twice, 0 errors, 0 undefined or multiply defined refs, 137 pages.

## Not done
- No script, no numerical check. The sensitivity estimate above was done by hand and is not verified.
- Not repaired: normalising by the window mean or restricting the window would need the per-g second-moment expansion, which is not derived here.
- The "conditional" status is only in the text; cor:residual-moment-m1's constant-g part is unchanged.

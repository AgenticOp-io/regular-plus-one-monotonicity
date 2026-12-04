Outcome: PARTIAL. Nothing new is proved about (G_Psi); (Z_R) stays open. Two diagnostic findings: r128's cycle-rank heuristic for omega is wrong as written, and KP on Gamma cannot work with a non-product omega because of a mean-field coupling.

Script `v2/scripts/r134_gpsi.py` (`python -I`, assert on graph counts 70/3507/70, ~1 min). Exact omega(S) = p(S)/(c_k prod_v (L)_{d_v}) for nu_L at (n,L) = (6,2),(8,2),(6,3).

## What was established
1. **Proved already (r128), unchanged:** rho(f) >= (N/10)^2 rho(g_Psi). If omega were a product over connected components of S with each omega(C) = 1 + phi_C summable in KP form, KP on Gamma would give (G_Psi). That is the only thing missing.
2. **omega is not a product over components (exact data).** Max |omega(S)/prod omega(comp) - 1| over disconnected S is 0.52 (n=6,L=2), 1.12 (n=8,L=2), 1.44 (n=6,L=3). For k-matchings the ratio omega(M_k)/omega(M_1)^k is 1.02, 0.93 (n=6, k=2,3) and 1.01, 1.03, 0.98 (n=8, k=2,3,4). These are finite-size effects, but they show the structure: a global coupling of order |S1||S2|/N between *all* components (the fixed edge count nL/2 and the simplicity constraint). This is the same non-local 1/n coupling r127 found for the sigma-relabelling gas.
3. **Size of that coupling at the relevant scale.** At |lambda| ~ gamma/(nL^3) a typical independent set of Gamma has |S| ~ gamma*nL hyperedges, so exp(O(|S|^2/N)) = exp(O(gamma^2 N)) is not O(1). Any absolutely convergent cluster expansion (KP, Dobrushin, Fernandez-Procacci) must bound this globally and cannot. L = 1 escapes because omega == 1 exactly (a perfect matching is exchangeable); for L >= 2 the cure is a mean-field mixture variable, as in r92c 6.4, applied to omega. I did not find one.
4. **r128 section 4's cycle formula is refuted at small n.** The heuristic omega(C_l) ~ 1 + (-1)^l (L-1)^{1-l} (which predicts omega(C_3) = 0 for L=2) fails: at (8,2) omega(C_3) = 0.918, omega(C_4) = 1.032 (heuristic 2.0), omega(C_5) = 1.204; at (6,3) omega(C_l) = 1.32, 2.41, 3.01, 2.81 for l = 3..6 vs heuristic 0.75, 1.13, 0.94, 1.03. n is tiny (omega also carries finite-n simplicity effects), so this does not refute the large-n limit, but the decay (L-1)^{-rank} is unsupported and its constants cannot be read off. Do not rely on it.
5. omega is not bounded near 1 on connected S either: range [0.92, 2.26] at (8,2), [1.13, 10.6] at (6,3).

## Consequence for (Z_R) and gap 4
No radius is newly closed. The proved range stays r92c's L = o((log n)^{1/4}) (radius ~ n/L via sigma-relabelling), plus r128's unconditional zero-free disc for f_CM (proxy only, not for f).

## What would close it
A decoupling lemma: omega(S)^2 = E_theta[prod over components C of S of omega_theta(C)^2] with a one-dimensional mixture variable theta (analogue of r92c 6.4 Beta mixture), and per-component clusters with decay in the component size. Then KP applies conditionally on theta and the GWS step transports the zero-free disc through the mixture only if the mixture is coefficientwise in the form handled by section 1 of r128, which is also unchecked. Retired routes (Lemma K, Rouche vs f_CM, S-gas/(Lam)) are not used.

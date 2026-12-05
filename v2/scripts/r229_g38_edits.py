"""r229 G38: fix mislabelled conditionals; add the whp argument for prop:off-host.
In this file '@' stands for a backslash. Each (old, new) pair must match exactly once."""
import sys, pathlib
ROOT = pathlib.Path(sys.argv[1])
def L(s):
    return s.replace("@", chr(92))

EDITS = [
 # cor:subgraph-bias: its proof uses only unconditional propositions (nu-rn, target-cn)
 (L("@begin{proposition}[Subgraph densities track inverse-count oscillation; (conditional on PlusOneV1)]"),
  L("@begin{proposition}[Subgraph densities track inverse-count oscillation]")),
 # prop:intersection-var: the variance uses the pairwise mass S of PlusOneV1
 (L("@begin{proposition}[Intersection of a fixed factor with @(G(n,L)@)]"),
  L("@begin{proposition}[Intersection of a fixed factor with @(G(n,L)@); (conditional on PlusOneV1)]")),
 # prop:residual-two-gaps: its m=1 part rests on thm:residual-moment (conditional on PlusOneV1)
 (L("@begin{proposition}[General @(m@): two remaining estimates]"),
  L("@begin{proposition}[General @(m@): two remaining estimates; (conditional on PlusOneV1)]")),
 # prop:off-host
 (L("@begin{proposition}[Off-host intersection]"),
  L("@begin{proposition}[Off-host intersection; (conditional on PlusOneV1, via Proposition~@ref{prop:intersection-var})]")),
 (L("The identity\n@(@EE K_{12}-@EE K_{012}=nL^2/(2(n-1))-nL^3/(2(n-1)^2)@)\nhas difference @(0@)."),
  L("This is the difference of the two means computed in the proof, since\n@(@EE K_{12}=nL^2/(2(n-1))@) and @(@EE K_{012}=nL^3/(2(n-1)^2)@).")),
 (L("Chebyshev on @(K_{12}@) uses relative variance @(2/L^2+O(1/n)@).\n"
    "The mean of @(K_{012}@) is @(o(L^2)@) throughout @(L=o(n)@).\n"),
  L("Conditional on @(H@), the graph @(H'@) is an independent copy of @(G(n,L)@), so @(K_{12}@) is the\n"
    "quantity @(K@) of Proposition~@ref{prop:intersection-var} with @(F_1=H@), an @(L@)-regular graph.\n"
    "Hence @(@EE[K_{12}@mid H]=nL^2/(2(n-1))@) and @(@Var(K_{12}@mid H)=L^2/2+O(L^3/n)@) for every @(H@).\n"
    "The conditional mean does not depend on @(H@), so the law of total variance gives\n"
    "@(@EE K_{12}=nL^2/(2(n-1))@) and @(@Var K_{12}=L^2/2+O(L^3/n)@), a relative variance of @(2/L^2+O(1/n)@).\n"
    "Chebyshev then gives @(@PP(|K_{12}-@EE K_{12}|>@varepsilon@EE K_{12})=O(@varepsilon^{-2}L^{-2})@to0@), since\n"
    "@(L^3/n=o(L^2)@) when @(L=o(n)@).\n"
    "Next, @(K_{012}@) counts the edges of @(G_0@) lying in both @(H@) and @(H'@), and @(@EE K_{012}=o(L^2)@).\n"
    "Markov's inequality gives @(@PP(K_{012}>@varepsilon L^2)@le@EE K_{012}/(@varepsilon L^2)@to0@).\n"
    "So with probability @(1-o(1)@), @(K_{12}-K_{012}@) lies between @((@tfrac12-@varepsilon)L^2(1+o(1))-@varepsilon L^2@)\n"
    "and @((@tfrac12+@varepsilon)L^2(1+o(1))@), which is @(@Theta(L^2)@) with high probability.\n")),
 # lem:deletion-density: label and title name the companion result it rests on
 (L("@begin{lemma}[Size-biased deletion density; the @(O(1/n^2)@) bounds are conditional on Proposition~@ref{thm:matching-linear-rate}]\n@label{lem:deletion-density}"),
  L("@begin{lemma}[Size-biased deletion density; the @(O(1/n^2)@) bounds are conditional on PlusOneV1 and Proposition~@ref{thm:matching-linear-rate}]\n@label{lem:deletion-density-plusone}")),
]
REF_EDITS = [(L("lem:deletion-density}"), L("lem:deletion-density-plusone}"))]

def apply(path, pairs, exact):
    s = path.read_text(encoding="utf-8")
    for old, new in pairs:
        n = s.count(old)
        if exact:
            assert n == 1, (path.name, n, old[:70])
        else:
            assert n >= 0
        s = s.replace(old, new)
    path.write_text(s, encoding="utf-8", newline="\n")
    print(path.name, "applied", len(pairs))

apply(ROOT / "main.tex", EDITS, exact=True)
apply(ROOT / "main.tex", REF_EDITS, exact=False)

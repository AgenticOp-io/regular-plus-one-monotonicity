"""r229 G32: strip round-history tags and withdrawn-claim narration from
statement titles and remarks in main.tex and program.tex. Each (old, new)
pair must match exactly once; the script asserts this and aborts otherwise."""
import sys, pathlib

ROOT = pathlib.Path(sys.argv[1])  # v2/paper directory

MAIN = [
 (r"\begin{proposition}[Matching variance throughout the linear band; assumes Theorems~1.2 and~1.3 of~\cite{IM25} (r200)]",
  r"\begin{proposition}[Matching variance throughout the linear band; assumes Theorems~1.2 and~1.3 of~\cite{IM25}]"),
 (r"\begin{remark}[Heuristic derivation of Proposition~\ref{thm:matching-linear-rate}; not a proof (r181)]",
  r"\begin{remark}[Heuristic derivation of Proposition~\ref{thm:matching-linear-rate}; not a proof]"),
 ("The computation below was formerly presented as a proof. It is a formal",
  "The computation below is a formal"),
 ("The statement is now proved (r200), assuming Theorems~1.2 and~1.3 of~\\cite{IM25}:",
  "The statement is proved below, assuming Theorems~1.2 and~1.3 of~\\cite{IM25}:"),
 (r"\begin{lemma}[Wick diagrams with vertex weights (r197)]", r"\begin{lemma}[Wick diagrams with vertex weights]"),
 (r"\begin{hypothesis}[Large-overlap tail and uniform series remainder (r225)]", r"\begin{hypothesis}[Large-overlap tail and uniform series remainder]"),
 (r"\begin{remark}[History and checks (r193, r200)]", r"\begin{remark}[Checks of the cumulant estimate]"),
 ("r200 proved Lemma~\\ref{lem:matching-cumulant}; the paragraph below is the r193\nheuristic and the reason the direct comparison fails, kept for the record.\n",
  "The direct comparison of whole hosts fails for the reason given below; Lemma~\\ref{lem:matching-cumulant} avoids it.\n"),
 ("r193 wrote: the cumulant estimate", "Heuristic: the cumulant estimate"),
 ("estimate (Lemma~\\ref{lem:matching-cumulant}, r200). The reduction", "estimate (Lemma~\\ref{lem:matching-cumulant}). The reduction"),
 (r"\begin{lemma}[Second difference of the cumulant term (r200)]", r"\begin{lemma}[Second difference of the cumulant term]"),
 (r"\subsection{The matching variance from the cumulant expansion (r193)}", r"\subsection{The matching variance from the cumulant expansion}"),
 (r"\begin{lemma}[A factor tilt of any size is an \(O(a)\) perturbation (r194)]", r"\begin{lemma}[A factor tilt of any size is an \(O(a)\) perturbation]"),
 (r"\begin{proposition}[Local limit at the square-root scale (r197); (conditional on IM25)]", r"\begin{proposition}[Local limit at the square-root scale; (conditional on IM25)]"),
 (r"\begin{proposition}[Factor second moment for \(L\ge C_0\sqrt n\) (r197); (conditional on IM25)]", r"\begin{proposition}[Factor second moment for \(L\ge C_0\sqrt n\); (conditional on IM25)]"),
 ("Gao20, Theorem~6, r217]", "Gao20, Theorem~6]"),
 ("--- conditional, r217]", "--- conditional]"),
 (r"\begin{outline}[\(k\)-cycle expectation; r67c; deferred, not refereed externally]", r"\begin{outline}[\(k\)-cycle expectation; deferred, not refereed externally]"),
 (r"\begin{remark}[Status of Proposition~\ref{thm:window} (r145, r157)]", r"\begin{remark}[Status of Proposition~\ref{thm:window}]"),
 (r"\begin{remark}[The window \(L\asymp\sqrt n\) (r181; closed under~\cite{IM25} in r200)]", r"\begin{remark}[The window \(L\asymp\sqrt n\) (conditional on~\cite{IM25})]"),
 (r"\begin{proposition}[Chained deletions with an explicit budget (r194)]", r"\begin{proposition}[Chained deletions with an explicit budget]"),
 (r"\begin{proposition}[Every \(L=o(n)\) by matching steps; assumes Theorems~1.2 and~1.3 of~\cite{IM25} (r200)]", r"\begin{proposition}[Every \(L=o(n)\) by matching steps; assumes Theorems~1.2 and~1.3 of~\cite{IM25}]"),
 ("An earlier version claimed the residue \\(\\frac{287(1-\\lambda)}{216\\lambda\\,na}\\) here, so that the\nmid-window \\(o(a^3)\\) rate fails; that claim is withdrawn (Proposition~\\ref{prop:mid-window-residue}).\n", ""),
 ("(Lemmas~\\ref{lem:phi6-varw-delta}--\\ref{lem:k4-delta}); they sum to \\(0\\). The earlier lemma here\nclaimed persistence as \\(\\lambda\\to0\\) from closed forms that were wrong, and is withdrawn. These residues do not by",
  "(Lemmas~\\ref{lem:phi6-varw-delta}--\\ref{lem:k4-delta}); they sum to \\(0\\). These residues do not by"),
 ("\\begin{remark}[Retracted: formal BIM variance scale]\n\\label{prop:bim-residual-scale}\n\\label{prop:package-not-persist}\nEarlier versions had a formal variance scale \\(\\Theta(n/(\\delta m))\\) obtained by letting the\nresidue \\(287(1-\\lambda)/(216\\lambda\\,na)\\) persist as \\(\\lambda\\to0\\), and a proposition showing\nthat this persistence fails at matching length. Both rested on the wrong residue of\nProposition~\\ref{prop:mid-window-residue} (the true weight \\(-2\\) residue sums to \\(0\\) identically) and are\nwithdrawn. Nothing about the BIM scale follows from them.\n\\end{remark}\n\n", ""),
 ("Remark~\\ref{prop:bim-residual-scale} records that the formal package-residue scale\nonce stated here was withdrawn.\n", ""),
 (r"\begin{proposition}[Weight \(-2\) cancellation: the \(287/216\) residue is replaced by \(0\); (conditional on IM25)]",
  r"\begin{proposition}[Weight \(-2\) cancellation; (conditional on IM25)]"),
 ("\\emph{(Retraction and proof.)} Earlier versions stated that for\n\\(n^{1/2}\\ll L=O(n^{3/4})\\) one has\n\\(\\Var Z/(\\EE Z)^2\\sim 287(1-\\lambda)/(216\\lambda L)\\ne o(L^3/n^3)\\). That claim is false.\n",
  "\\emph{Proof.}\n"),
 ("only the lift to the\nwindow is withdrawn. This corrects the earlier ``flat means'' step\n(Lemma~\\ref{lem:residual-window-means} as previously stated), whose error was to treat\n\\(n/2\\) factors \\(1+O(\\varepsilon_n)\\) as a single \\(1+o(1)\\) factor.",
  "only the lift to the\nwindow is not claimed."),
]

PROG = [
 ("theorem; Proposition~\\ref{M-prop:overlap-mass} withdraws that argument.",
  "theorem; Proposition~\\ref{M-prop:overlap-mass} gives the overlap bound instead."),
 ("The earlier claim that the mid-window rate fails is withdrawn\n(Proposition~\\ref{M-prop:mid-window-residue}); the weight \\(-2\\) residue vanishes.",
  "The weight \\(-2\\) residue vanishes (Proposition~\\ref{M-prop:mid-window-residue})."),
 ("Proposition~\\ref{M-prop:overlap-mass} withdraws the overlap leftover",
  "Proposition~\\ref{M-prop:overlap-mass} bounds the overlap leftover"),
 ("The formal variance scale once derived from the five-package residue is withdrawn\n(Remark~\\ref{M-prop:bim-residual-scale}). ", ""),
 ("Proposition~\\ref{M-prop:mid-window-residue} retracts an earlier claim that the rate fails in the mid window\n(relative variance \\(\\sim 287(1-\\lambda)/(216\\lambda L)\\)); the weight \\(-2\\) residue is \\(0\\) identically (r195).",
  "The weight \\(-2\\) residue is \\(0\\) identically (Proposition~\\ref{M-prop:mid-window-residue})."),
 ("of~\\cite{IM25} (r200), and then closes the window", "of~\\cite{IM25}, and then closes the window"),
 ("This file holds what \\texttt{main.tex} moved out of its Open problems section (round r190).",
  "This file holds what \\texttt{main.tex} moved out of its Open problems section."),
]

def apply(path, pairs):
    s = path.read_text(encoding="utf-8")
    for old, new in pairs:
        n = s.count(old)
        assert n == 1, (path.name, n, old[:70])
        s = s.replace(old, new)
    path.write_text(s, encoding="utf-8", newline="\n")
    print(path.name, "applied", len(pairs))

apply(ROOT / "main.tex", MAIN)
apply(ROOT / "program.tex", PROG)

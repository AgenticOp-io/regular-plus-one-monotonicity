"""r229 G34, G35, G36 edits to v2/paper/main.tex and program.tex.
In this file '@' stands for a backslash, so no Python escape is ever needed.
Every (old, new) pair must match; the script asserts the counts."""
import sys, pathlib
ROOT = pathlib.Path(sys.argv[1])

def L(s):
    return s.replace("@", chr(92))

ALIASES = ["factor-moment", "factor-rate", "long-step"]

MAIN = [
 # G34: headers with no statement
 (L("@subsection{Two size-bias reductions}"), L("@paragraph{Notation for the size-biased laws.}")),
 (L("@subsection{Further cumulant and size-bias lemmas}\n@label{sec:r129-r140}\n\n"), ""),
 (L("@subsection{An unconditional nesting theorem}\n@label{sec:unconditional}\n\n"
    "This section isolates what is proved here with no companion result, no\n"
    "sandwich-rate reading of~@cite{BIM25}, no Lemma~@ref{hyp:gao6} and no\n"
    "numerics. The only inputs are Dirac's theorem, the $S_n$-invariance argument, and\n"
    "the published Hamiltonicity of random regular graphs.\n\n"), ""),
 # G36: one label per lemma; the five-state law
 (L("@label{lem:matching-cumulant}\n@label{hyp:matching-cumulant}\n"), L("@label{lem:matching-cumulant}\n")),
 (L("@Bigl[@sum h(@pi_{4@text{-}@mathrm{state}})@Bigr]"), L("@Bigl[@sum h(@pi_{5@text{-}@mathrm{state}})@Bigr]")),
]
for name in ALIASES:
    MAIN.append((L("@label{conj:%s}\n" % name), ""))

REFS = [(L("hyp:matching-cumulant}"), L("lem:matching-cumulant}"))]
for name in ALIASES:
    REFS.append((L("conj:%s}" % name), L("thm:%s}" % name)))

# G35: companion-label list in the bibliography notes, before the bibliography
LIST = (
 L("@paragraph{Companion labels of @cite{PlusOneV1}.} The labels below are cited by name in this paper and are "
   "not defined here. Each is cited once, as [PlusOneV1, label]: "
   "[PlusOneV1, Theorem band]; [PlusOneV1, Lemma band-fourth]; [PlusOneV1, Lemma pair-saddle]; "
   "[PlusOneV1, Lemma laplace]; [PlusOneV1, Lemma residual-sharp]; [PlusOneV1, Lemma free-flat]; "
   "[PlusOneV1, Proposition contain-first]; [PlusOneV1, Proposition bernoulli-moment]; "
   "[PlusOneV1, Proposition support-disjoint]; [PlusOneV1, Proposition origin-leftover]; "
   "[PlusOneV1, Proposition cubic-not-identified]; [PlusOneV1, Proposition factor-cubic]; "
   "[PlusOneV1, Proposition config-loops]; [PlusOneV1, Proposition pairwise-mass].\n\n"))
BIB = L("@begin{thebibliography}{99}")
MAIN.append((BIB, LIST + BIB))

def apply(path, pairs, exact):
    s = path.read_text(encoding="utf-8")
    for old, new in pairs:
        n = s.count(old)
        assert n >= 1, (path.name, old[:60])
        if exact:
            assert n == 1, (path.name, n, old[:60])
        s = s.replace(old, new)
    path.write_text(s, encoding="utf-8", newline="\n")
    print(path.name, "applied", len(pairs))

apply(ROOT / "main.tex", MAIN, exact=True)
apply(ROOT / "main.tex", REFS, exact=False)
apply(ROOT / "program.tex", REFS, exact=False)

"""r229 G32 part 2: move the round-by-round status list of the k-cycle outline
(main.tex, 'Status; what is not rigorous') to v2/notes/r229_history.md and
replace it with a pointer. Asserts each anchor occurs exactly once."""
import sys, pathlib

paper = pathlib.Path(sys.argv[1]) / "main.tex"
notes = pathlib.Path(sys.argv[2]) / "r229_history.md"
s = paper.read_text(encoding="utf-8")

start_tag = "\emph{Status; what is not rigorous.}\n"
end_tag = "\end{itemize}\n\end{remark}\n"
assert s.count(start_tag) == 1 and s.count(end_tag) == 1
i = s.index(start_tag); j = s.index(end_tag, i) + len(end_tag)
moved = s[i:j]
pointer = ("\emph{Status.} The round-by-round log behind this outline (rounds r69--r86, with the "
           "exact-arithmetic scripts) is in \texttt{v2/notes/r229\_history.md}. Lemma (M) as originally "
           "phrased (fourth cumulant) is neither proved nor needed here; (M) on general non-regular bases, "
           "(R\(2^*\)) and the other open items are untouched. The result has not been refereed outside "
           "these notes.\n\end{remark}\n")
s = s[:i] + pointer + s[j:]

rep = [
 ("After r86 the coefficients are \emph{derived modulo the hand proofs} listed below (r77, r82, r84, r85), which no outside referee has read;",
  "The coefficients are \emph{derived modulo the hand proofs} listed in the log, which no outside referee has read;"),
 ("The constants are hand-derived, were re-derived over rounds r69--r86 with several corrections, and rest on hand proofs (r77, r82, r84, r85) that\nno outside referee has read; the ``referee-checked in r68'' of earlier versions was an internal check.",
  "The constants are hand-derived, were re-derived with several corrections, and rest on hand proofs that\nno outside referee has read; an earlier internal check is not a referee report."),
 ("The \(k^4,k^3\) coefficients include the cross term \(-\Sigma\,k(k-1)/(2n)\) omitted in r68 (found by the machine check r73; r68 printed \(0.36k^4+9.6k^3\)).",
  "The \(k^4,k^3\) coefficients include the cross term \(-\Sigma\,k(k-1)/(2n)\), which an earlier version omitted."),
]
for old, new in rep:
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
paper.write_text(s, encoding="utf-8", newline="\n")
notes.write_text("# r229: moved from v2/paper/main.tex (k-cycle outline, round-by-round status list)\n\n"
                 "Moved verbatim; the statements of the outline are unchanged.\n\n" + moved, encoding="utf-8", newline="\n")
print("moved", len(moved), "chars to", notes.name)

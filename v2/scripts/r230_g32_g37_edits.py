"""r230: G32 (round tags out of statements/remarks) and G37 (display algebra for
identities that were only asserted as 'was checked'). Each replacement must match exactly once.
Run: python -I v2/scripts/r230_g32_g37_edits.py  (from repo root)
"""
import pathlib
import sys

p = pathlib.Path(__file__).resolve().parents[1] / "paper" / "main.tex"
src = p.read_bytes().decode("utf-8")

R = []
# G32: round-history narration -> removed from statements/remarks; script/notes citations kept.
R += [
    (r'\emph{r200.} Lemma~', r'Lemma~'),
    (r'Proposition~\ref{cor:factor-moment-sqrt}, r197):', r'Proposition~\ref{cor:factor-moment-sqrt}):'),
    (r'which is proved (r200) assuming', r'which is proved assuming'),
    (r'Two points were unchecked (r196 now reports on them).',
     r'Two points were open at an earlier stage; both are settled below.'),
    (r'r197 replaced it by Step~6 of that proof.', r'A later revision replaces it by Step~6 of that proof.'),
    (r'cancellation is now proved (r198).', r'cancellation is now proved.'),
    (r'Proposition~\ref{cor:factor-moment-sqrt} (r197), which give', r'Proposition~\ref{cor:factor-moment-sqrt}, which give'),
    (r'\emph{Round r194: what each route gives', r'\emph{What each route gives'),
    (r'The argument was refereed in r108 (sound, with the fixes in Remark~\ref{rem:r2star-status}).',
     r'The argument was refereed internally (notes \texttt{v2/notes/r108\_referee\_r63.md}): sound, with the fixes in Remark~\ref{rem:r2star-status}.'),
    (r'(iii) r63 was refereed (r108, \texttt{v2/notes/r108\_referee\_r63.md}): sound',
     r'(iii) r63 was refereed internally (\texttt{v2/notes/r108\_referee\_r63.md}): sound'),
    (r'(Proposition~\ref{cor:long-step-all-L}, r200).', r'(Proposition~\ref{cor:long-step-all-L}).'),
    (r'The r200 proof avoids', r'The matching-cumulant proof avoids'),
    (r'route, from~\cite{IM25}, in r200).', r'route, from~\cite{IM25}).'),
]
# G37: identities previously only asserted as 'was checked'; algebra now shown (verified by hand).
R += [
    (r'\(\lim_{n\to\infty}(n/2-n^{1/3})/n^{1/2}=\infty\) was checked.',
     r'\((n/2-n^{1/3})/n^{1/2}=\sqrt n/2-n^{-1/6}\to\infty\).'),
    (r'\(\lim_{n\to\infty}(s+\ell)/\sqrt{n}=0\) under that assumption was checked.',
     r'\((s+\ell)/\sqrt{n}\to0\) under that assumption, by the definition of \(o(\cdot)\).'),
    (r'\(\lim_{n\to\infty}(n^{2/3}-1)/n^{1/2}=\infty\) was checked, so',
     r'\((n^{2/3}-1)/n^{1/2}=n^{1/6}-n^{-1/2}\to\infty\), so'),
    (r'the identity \((n^{1/3})^3/n=1\) was checked, so', r'since \((n^{1/3})^3/n=1\), so'),
    (r'The identity \(\lim_{n\to\infty}(n-1-n^{1/3})/n^{1/2}=\infty\) was checked, so',
     r'Since \((n-1-n^{1/3})/n^{1/2}=\sqrt n-n^{-1/2}-n^{-1/6}\to\infty\), so'),
    (r'\(\lim_{n\to\infty}(n/2-1)/n^{1/2}=\infty\) was checked, so',
     r'\((n/2-1)/n^{1/2}=\sqrt n/2-n^{-1/2}\to\infty\), so'),
    (r'\((n^{-3/2})^{1/3}(n^{-3/2})^{2/3}=n^{-3/2}\) was checked.',
     r'\((n^{-3/2})^{1/3}(n^{-3/2})^{2/3}=n^{-3/2}\), since the exponents add to \(-\tfrac12-1=-\tfrac32\).'),
]

for old, new in R:
    n = src.count(old)
    assert n == 1, (n, old[:70])
    src = src.replace(old, new)

p.write_bytes(src.encode("utf-8"))
print("applied", len(R), "replacements")

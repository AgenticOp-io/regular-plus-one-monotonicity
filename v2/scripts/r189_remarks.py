"""r189 stage 3: list round-history remarks and whether their label is referenced.

Usage: python -I v2/scripts/r189_remarks.py <main.tex>
Prints, for each remark whose title mentions rounds, the line, label, and the number of
\\ref uses of that label outside the remark. Deletion is done by hand from this list.
"""
import re
import sys

text = open(sys.argv[1], encoding="utf8").read()
pat = re.compile(r"\\begin\{remark\}\[([^\n]*?)\]\s*\n\\label\{([^}]*)\}.*?\\end\{remark\}", re.S)
for m in pat.finditer(text):
    title, lbl = m.group(1), m.group(2)
    rest = text[:m.start()] + text[m.end():]
    uses = rest.count("\\ref{" + lbl + "}")
    if re.search(r"[Rr]ounds?\s+r\d", title):
        line = text[:m.start()].count("\n") + 1
        print(f"{line}\t{uses}\t{lbl}\t{title[:80]}")

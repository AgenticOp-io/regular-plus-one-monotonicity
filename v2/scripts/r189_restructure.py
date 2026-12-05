"""r189 stage 1: reorder main.tex into the Step 10 skeleton, no text deleted.

Usage: python -I v2/scripts/r189_restructure.py <in main.tex> <out main.tex> <ledger.json>

Each line is assigned to a group. Ledger nodes (theorem-like environments) set the
group of the text that follows them until the next node. Group of a node:
  recorded-v1 (own status)      -> TOOLS  (companion results, cited only)
  conjecture                    -> PROG   (open problems and program)
  in a spine S1..S6             -> first spine in order that lists it
  otherwise                     -> APPX   (Appendix A: obstructions and remaining results)
Fixed regions: lines 269-313 -> TOOLS, 314-779 -> PROG (old Open problems),
10837-11083 -> PROG (old Program and What would close), 11142-end -> END (Acknowledgements).
Section headings inside moved text are demoted one level.
"""
import json, re, sys

src, dst, ledger = sys.argv[1], sys.argv[2], sys.argv[3]
L = open(src, encoding="utf8").read().split("\n")
nodes = json.load(open(ledger, encoding="utf8"))["nodes"]
spine = json.load(open(ledger, encoding="utf8"))["spine"]
order = ["S1", "S2", "S3", "S4", "S5", "S6"]

def primary(label):
    for s in order:
        if label in spine[s]["seeds"]:
            return s
    for s in order:
        if label in spine[s]["nodes"]:
            return s
    return None

group_at = {}
for n in nodes:
    if n["own_status"] == "recorded-v1":
        g = "TOOLS"
    elif n["own_status"] == "conjecture" or n["env"] == "conjecture":
        g = "PROG"
    else:
        g = primary(n["label"]) or "APPX"
    group_at[n["line"]] = (g, n["label"])

FIRST_BODY = 269          # 1-based, companion section begins
OPEN_PROB = 314           # old Open problems section
CLOSED_CASES = 780
PROGRAM = 10837
NESTING = 11084
ACK = 11142

assign = []
cur = "APPX"
for i in range(1, len(L) + 1):
    if i < FIRST_BODY:
        assign.append("PRE")
        continue
    if i in group_at:
        cur = group_at[i][0]
    if FIRST_BODY <= i < OPEN_PROB:
        g = "TOOLS"
    elif OPEN_PROB <= i < CLOSED_CASES:
        g = "PROG"
    elif PROGRAM <= i < NESTING:
        g = "PROG"
    elif i >= ACK:
        g = "END"
    else:
        g = cur
    assign.append(g)

def demote(line):
    m = re.match(r"\\(section\*?|subsection\*?|subsubsection\*?)(\{.*)", line)
    if not m:
        return line
    lvl = {"section": "subsection", "subsection": "subsubsection",
           "subsubsection": "paragraph"}
    name = m.group(1).rstrip("*")
    star = "*" if m.group(1).endswith("*") else ""
    return "\\" + lvl.get(name, "paragraph") + star + m.group(2)

heads = {
    "TOOLS": "\\section{Tools: cited published results and recorded companion results}",
    "S1": "\\section{Matching variance and the long step (S1)}",
    "S2": "\\section{Factor second moments at linear hosts (S2)}",
    "S3": "\\section{Growing degree (S3)}",
    "S4": "\\section{Exact-marginal nestings (S4)}",
    "S5": "\\section{The ordered peel (S5)}",
    "S6": "\\section{Side results (S6)}",
    "APPX": "\\section*{Appendix A: Obstructions and remaining results (S7)}",
    "PROG": "\\section*{Open problems and program}",
}
out = []
pre = [l for l, g in zip(L, assign) if g == "PRE"]
out += pre
for g in ["TOOLS", "S1", "S2", "S3", "S4", "S5", "S6", "APPX", "PROG"]:
    body = [demote(l) if l.startswith("\\section") else l
            for l, a in zip(L, assign) if a == g]
    if not body:
        continue
    out += ["", heads[g], ""] + body
out += [""] + [l for l, a in zip(L, assign) if a == "END"]
open(dst, "w", encoding="utf8").write("\n".join(out))
counts = {g: sum(1 for a in assign if a == g) for g in set(assign)}
print("lines", len(L), "->", len(out), counts)

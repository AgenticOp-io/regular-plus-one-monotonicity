"""r189 stage 2: honest status of every theorem-like node.

Usage: python -I v2/scripts/r189_status.py <main.tex> <ledger.json> <out.json> [<new main.tex>]

A node is CONDITIONAL if its external-input closure (its own cites plus every node it
depends on, via the ledger's deps) contains PlusOneV1 (unpublished companion) or IM25
(unrefereed preprint, Thms 1.2/1.3), or if it depends on a node whose status is
recorded-v1, conjecture or outline.
With a 4th argument, conditional theorem/corollary environments are renamed to
`proposition` with "(conditional on ...)" in the title, and `Theorem~\\ref{X}` /
`Corollary~\\ref{X}` for such X become `Proposition~\\ref{X}`.
"""
import json
import os
import re
import sys

_NOTES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "notes")
_TEX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "paper", "main.tex")
# defaults: paper/main.tex, notes/r180_ledger.json, notes/r189_status.json (run from repo root)
src = sys.argv[1] if len(sys.argv) > 1 else _TEX
ledger = sys.argv[2] if len(sys.argv) > 2 else os.path.join(_NOTES, "r180_ledger.json")
out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(_NOTES, "r189_status.json")
apply_to = sys.argv[4] if len(sys.argv) > 4 else None
D = json.load(open(ledger, encoding="utf8"))
nodes = {n["label"]: n for n in D["nodes"]}
EXT = {"PlusOneV1", "IM25"}
BAD = {"recorded-v1", "conjecture", "outline"}

memo = {}


def closure(lbl, stack=()):
    if lbl in memo:
        return memo[lbl]
    n = nodes.get(lbl)
    if n is None or lbl in stack:
        return (frozenset(), False)
    ext = set(c for c in n["cites"] if c in EXT)
    if n["own_status"] in BAD | {"conditional"}:
        ext.add(lbl)
    cond = bool(ext) or n["effective_status"] in BAD | {"conditional"}
    if re.search(r"conditional|assumes", n["title"], re.I):
        cond = True
    for dep in n["deps"]:
        e, c = closure(dep, stack + (lbl,))
        ext |= e
        cond = cond or c
    memo[lbl] = (frozenset(ext), cond)
    return memo[lbl]


res = {}
for lbl, n in nodes.items():
    ext, cond = closure(lbl)
    res[lbl] = {"env": n["env"], "line": n["line"], "conditional": cond,
                "inputs": sorted(ext)}
json.dump(res, open(out, "w", encoding="utf8"), indent=1)
c = [l for l, r in res.items() if r["conditional"]]
print("nodes", len(res), "conditional", len(c), "unconditional", len(res) - len(c))

if apply_to:
    lines = open(src, encoding="utf8").read().split("\n")
    flip = sorted((l for l in c if res[l]["env"] in ("theorem", "corollary")),
                  key=lambda l: res[l]["line"])
    for lbl in flip:
        r = res[lbl]
        env = r["env"]
        s0 = r["line"] - 1
        tag = ("(conditional on " + ", ".join(r["inputs"]) + ")") if r["inputs"] else "(conditional)"
        m = re.match(r"\\begin\{" + env + r"\}(\[(.*)\])?\s*$", lines[s0])
        assert m, (lbl, lines[s0])
        title = m.group(2)
        if re.search(r"conditional|assumes", title or "", re.I):
            tag = ""
        body = "; ".join(x for x in (title, tag) if x)
        lines[s0] = "\\begin{proposition}" + ("[" + body + "]" if body else "")
        depth = 0
        for j in range(s0 + 1, len(lines)):
            depth += len(re.findall(r"\\begin\{" + env + r"\}", lines[j]))
            if re.search(r"\\end\{" + env + r"\}", lines[j]):
                if depth == 0:
                    lines[j] = lines[j].replace("\\end{" + env + "}", "\\end{proposition}", 1)
                    break
                depth -= 1
    text = "\n".join(lines)
    for lbl in flip:
        q = re.escape(lbl)
        text = re.sub(r"\b(Theorem|Corollary)(~|\s)(\\ref\{" + q + r"\})",
                      r"Proposition\2\3", text)
    open(apply_to, "w", encoding="utf8").write(text)
    print("renamed", len(flip))

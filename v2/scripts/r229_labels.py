"""r229 G36 helper: report labels defined twice and consecutive double labels (no regex)."""
import sys, pathlib, collections
BS = chr(92)
LAB = BS + "label{"
txt = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
labs = []
pos = txt.find(LAB)
while pos != -1:
    end = txt.index("}", pos)
    labs.append(txt[pos + len(LAB):end])
    pos = txt.find(LAB, end)
c = collections.Counter(labs)
print("duplicated labels:", sorted(k for k, v in c.items() if v > 1))
lines = txt.split("\n")
for i in range(len(lines) - 1):
    if lines[i].startswith(LAB) and lines[i + 1].startswith(LAB):
        print("consecutive:", i + 1, lines[i], "|", lines[i + 1])

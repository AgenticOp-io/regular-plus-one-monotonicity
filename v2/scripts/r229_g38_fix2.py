"""r229 G38 follow-up: drop the dangling 'Subtract from E K12' sentence in prop:off-host's proof."""
import sys, pathlib
p = pathlib.Path(sys.argv[1])
s = p.read_text(encoding="utf-8")
old = "\(p^2\).\nSubtract from \(\EE K_{12}\).\n"
new = "\(p^2\). Subtracting this from \(\EE K_{12}\) gives the mean of \(K_{12}-K_{012}\).\n"
assert s.count(old) == 1, s.count(old)
p.write_text(s.replace(old, new), encoding="utf-8", newline="\n")
print("ok")

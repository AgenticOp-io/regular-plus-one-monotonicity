"""r229 G45: move the proof headed 'Proof of Proposition ref residual-moment' (which precedes its
statement) to directly after that statement. In this file '@' stands for a backslash."""
import sys, pathlib
def L(t):
    return t.replace("@", chr(92))
p = pathlib.Path(sys.argv[1])
s = p.read_text(encoding="utf-8")
BEGIN = L("@begin{proof}[Proof of Proposition~@ref{thm:residual-moment}]")
END = L("@end{proof}")
LAB = L("@label{thm:residual-moment}")
ENDP = L("@end{proposition}")
assert s.count(BEGIN) == 1, s.count(BEGIN)
i = s.index(BEGIN)
j = s.index(END, i) + len(END) + 1
proof = s[i:j]
s = s[:i] + s[j:]
assert s.count(LAB) == 1
k = s.index(LAB)
e = s.index(ENDP, k) + len(ENDP) + 1
s = s[:e] + "\n" + proof + s[e:]
p.write_text(s, encoding="utf-8", newline="\n")
print("moved proof of", len(proof), "chars")

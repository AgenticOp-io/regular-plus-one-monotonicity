"""r229 G44: the remark quotes a(C3 u C3)~0.257 and a(C6)~0.296 without the c_n they are divided by.
Exact ratios at p=1/2 come from v2/scripts/r171_small_n_inv.py (printed: a6/cn 1.0191, a33/cn 0.8853);
they give c_n~0.290 and reproduce the quoted values. '@' stands for a backslash in this file."""
import sys, pathlib
def L(t):
    return t.replace("@", chr(92))
p = pathlib.Path(sys.argv[1])
s = p.read_text(encoding="utf-8")
OLD = L("(@(a(C_6)@approx 0.296@), @(a(C_3@cup C_3)@approx 0.257@))")
NEW = L("(at @(p=@tfrac12@), where the exact ratios are @(a(C_6)/c_n=1.0191@) and @(a(C_3@cup C_3)/c_n=0.8853@), "
        "so @(c_n@approx 0.290@), @(a(C_6)@approx 0.296@) and @(a(C_3@cup C_3)@approx 0.257@))")
assert s.count(OLD) == 1, s.count(OLD)
s = s.replace(OLD, NEW)
p.write_text(s, encoding="utf-8", newline="\n")
print("G44 applied")

"""r229 G34: list section headers whose body (up to the next header) has at most two non-label lines."""
import sys, pathlib
L = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").split("\n")
HEADS = ("\section", "\subsection", "\appendix")
hdr = [i for i, l in enumerate(L) if l.startswith(HEADS)]
for k, i in enumerate(hdr):
    j = hdr[k + 1] if k + 1 < len(hdr) else len(L)
    body = [l for l in L[i + 1:j] if l.strip() and not l.startswith("\label")]
    if len(body) <= 2:
        print(i + 1, L[i][:90], "| body lines:", len(body))

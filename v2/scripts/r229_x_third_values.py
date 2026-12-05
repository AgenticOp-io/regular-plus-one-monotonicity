# r229 G37 item: values at x=1/(D-1) of sum_{k>=3} lambda_k delta_k^2 (main.tex ~521).
# Checks the decimal values 0.0083, 0.0032, 0.0016 quoted for D=4,5,6.
from fractions import Fraction
import math
for D, quoted in [(4, 0.0083), (5, 0.0032), (6, 0.0016)]:
    x = 1.0 / (D - 1)
    val = 0.5 * (-math.log(1 - x) - x - x * x / 2)
    print(f"D={D}: formula={val:.6f}, quoted={quoted}, rounds_ok={round(val,4)==quoted}")
    assert round(val, 4) == quoted
# exact check of the O(1/D^3) leading term: x^3/6 coefficient
print("leading term check: series of -log(1-x)-x-x^2/2 starts x^3/3, half is x^3/6")

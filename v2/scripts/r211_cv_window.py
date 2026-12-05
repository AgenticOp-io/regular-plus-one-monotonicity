"""r211: exponent check for the (CV)-type one-loop window from r167 Lemma B + Thm C.

Setting: d-regular, q=d-1, u ~ theta/sqrt(q), theta = 1/(eps*sqrt(d)) (slack eps).
Thm C needs k0 with  n*theta^(k0+1) -> 0          (lower bound  k0 > log n / log(1/theta))
Lemma B gives sd(Ntilde_k) <= C_k (q^{k/2} + d^k/sqrt(n)) (plus d^{k+1}/n terms),
so sum_{k<=k0} u^k sd -> 0 needs  (theta*sqrt(d))^k0 = (1/eps)^k0 = o(sqrt n)
                                  (upper bound k0 < log(sqrt n)/log(1/eps)).
Both hold iff eps > d^{-1/6}.  Checked here by exact comparison on a grid (no asymptotics).
Pure arithmetic; no MC, no expansion.
"""
import math

def window(n, d, eps):
    theta = 1.0 / (eps * math.sqrt(d))
    lo = math.log(n) / math.log(1.0 / theta)            # need k0 > lo
    hi = math.log(math.sqrt(n)) / math.log(1.0 / eps)    # need k0 < hi
    return lo, hi

def main():
    # 1. the algebra: window nonempty iff 3 log(1/eps) < (1/2) log d, i.e. eps > d^{-1/6}
    for d in [10**3, 10**6, 10**9]:
        for e in [d**-0.1, d**-0.15, d**-0.17, d**-0.2, d**-0.3]:
            n = 10**300  # huge n, to see the asymptotic sign
            lo, hi = window(n, d, e)
            nonempty = hi > lo
            assert nonempty == (e > d ** (-1.0 / 6.0)) or abs(math.log(e) + math.log(d)/6) < 1e-9, (d, e, lo, hi)
    # 2. Chernoff slack eps = sqrt(log n / d): empty window for large d
    for n in [10**6, 10**12]:
        for d in [int(n ** 0.4), int(n ** 0.6)]:
            e = math.sqrt(math.log(n) / d)
            lo, hi = window(n, d, e)
            assert hi <= lo, (n, d, lo, hi)
    # 3. polynomial slack eps = d^{-0.1}, d = n^{0.1}: window nonempty and contains a fixed k0
    n = 10**30; d = int(n ** 0.1); e = d ** -0.1
    lo, hi = window(n, d, e)
    assert hi > lo and math.floor(hi) >= math.ceil(lo), (lo, hi)
    print("r211 window check passed")
    print(f"example n=1e30, d=1e3, eps=d^-0.1: k0 in ({lo:.1f}, {hi:.1f})")

if __name__ == "__main__":
    main()

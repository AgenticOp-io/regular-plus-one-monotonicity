"""r181: Monte Carlo test of thm:matching-linear-rate (Var Y/(EY)^2 = O(1/n^2)).

Y = number of perfect matchings of a uniform D-regular graph on n vertices.
Samples come from the switch chain; Y is counted exactly (integers).
Prints n, D, relvar, n*relvar, n^2*relvar with a standard error.
If the rate is 1/n^2, the last column is flat in n; if 1/n, it grows like n.
Run: python -I v2/scripts/r181_matching_relvar_mc.py
"""
import random
import sys


def count_pm(adj, n):
    """Exact perfect-matching count; adj[i] = bitmask of neighbours."""
    full = (1 << n) - 1
    memo = {0: 1}

    def f(mask):
        r = memo.get(mask)
        if r is not None:
            return r
        low = mask & -mask
        i = low.bit_length() - 1
        rest = mask ^ low
        nb = adj[i] & rest
        tot = 0
        while nb:
            b = nb & -nb
            tot += f(rest ^ b)
            nb ^= b
        memo[mask] = tot
        return tot

    return f(full)


def circulant(n, D):
    """A D-regular starting graph (D even: +-1..D/2; D odd: plus antipode)."""
    adj = [0] * n
    for i in range(n):
        for s in range(1, D // 2 + 1):
            adj[i] |= 1 << ((i + s) % n)
            adj[i] |= 1 << ((i - s) % n)
        if D % 2:
            adj[i] |= 1 << ((i + n // 2) % n)
    return adj


def switch(adj, edges, rng):
    """One attempted switch ab,cd -> ac,bd. Keeps the degree sequence."""
    i, j = rng.randrange(len(edges)), rng.randrange(len(edges))
    if i == j:
        return
    a, b = edges[i]
    c, d = edges[j]
    if rng.random() < 0.5:
        c, d = d, c
    if len({a, b, c, d}) < 4 or adj[a] >> c & 1 or adj[b] >> d & 1:
        return
    for x, y in ((a, b), (c, d)):
        adj[x] ^= 1 << y
        adj[y] ^= 1 << x
    for x, y in ((a, c), (b, d)):
        adj[x] |= 1 << y
        adj[y] |= 1 << x
    edges[i], edges[j] = (a, c), (b, d)


def relvar(n, D, samples, rng):
    adj = circulant(n, D)
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if adj[i] >> j & 1]
    assert len(edges) == n * D // 2
    m = len(edges)
    for _ in range(20 * m):
        switch(adj, edges, rng)
    ys = []
    for _ in range(samples):
        for _ in range(3 * m):
            switch(adj, edges, rng)
        ys.append(count_pm(adj, n))
    assert all(bin(a).count("1") == D for a in adj)
    N = len(ys)
    mean = sum(ys) / N
    z = [(y / mean - 1) ** 2 for y in ys]
    v = sum(z) / N
    se = (sum((t - v) ** 2 for t in z) / N / N) ** 0.5
    return v, se


def main():
    # self-checks: K_n has (n-1)!! perfect matchings; C_6 has 2
    for n, want in ((6, 15), (8, 105), (10, 945)):
        assert count_pm([((1 << n) - 1) ^ (1 << i) for i in range(n)], n) == want
    assert count_pm(circulant(6, 2), 6) == 2
    rng = random.Random(181)
    plan = {8: 6000, 10: 5000, 12: 4000, 14: 2500, 16: 1500, 18: 1000, 20: 600}
    for num, den, name in ((1, 2, "a=1/2"), (3, 4, "a=3/4")):
        print(name)
        print("  n   D   relvar      se        n*relvar  n^2*relvar")
        for n, S in plan.items():
            D = n * num // den
            if n * D % 2 or n * num % den:
                continue
            v, se = relvar(n, D, S, rng)
            print(f"  {n:2d}  {D:2d}  {v:.3e}  {se:.1e}  {n*v:.4f}    {n*n*v:.4f}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()

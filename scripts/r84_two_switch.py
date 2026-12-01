r"""r84: exact brute-force re-check of the corrected two-switch identity P(B)=P(A)rho+z (python -I).
Base = (degrees d, forbidden pair set F); uniform on simple graphs avoiding F.  For every triple u,v,w distinct
with uv,uw not in F: builds the map (G,x)->G'=G-uv-wx+uw+vx explicitly, checks it is a bijection onto
{(G',x): G' in B, x in N(v)\(N[w] u F_w)}, preserves (K,f,g), counts, and the identity
 |B| = sum_A (d_w-K-f)/(d_v-K-g) + #{B: K+g=d_v}.  (F_w empty => g=0: the form used in sec 4(f).)
Also runs on the conditioned bases Q=(d-e_u-e_v,F+uv) and law(G|A)=(d-e_u-e_v,F+uv+uw)."""
import itertools, random
random.seed(1)
from fractions import Fraction
pc = lambda m: bin(m).count("1")

def graphs(n, d, F):
    E = [(i, j) for i in range(n) for j in range(i+1, n) if (i, j) not in F]
    suf = [[0]*n for _ in range(len(E)+1)]
    for t in range(len(E)-1, -1, -1):
        suf[t] = suf[t+1][:]; suf[t][E[t][0]] += 1; suf[t][E[t][1]] += 1
    out = []; rem = list(d); adj = [0]*n
    def rec(t):
        if t == len(E):
            if not any(rem): out.append(tuple(adj))
            return
        if any(rem[i] > suf[t][i] for i in range(n)): return
        i, j = E[t]
        if rem[i] and rem[j]:
            rem[i] -= 1; rem[j] -= 1; adj[i] |= 1 << j; adj[j] |= 1 << i
            rec(t+1)
            rem[i] += 1; rem[j] += 1; adj[i] &= ~(1 << j); adj[j] &= ~(1 << i)
        rec(t+1)
    rec(0); return out

stats = dict(triples=0, z_pos=0, f_needed=0, g_needed=0, nofz_fails=0)

def check(n, d, F):
    Gs = graphs(n, d, F); S = set(Gs); full = (1 << n) - 1
    Fm = [sum(1 << b for (a, b2) in F for b in ((b2,) if a == i else (a,) if b2 == i else ())) for i in range(n)]
    trip = list(itertools.permutations(range(n), 3))
    if n >= 8: trip = random.sample(trip, 3)   # n=8 is slow in pure Python: 3 random triples per base
    for u, v, w in trip:
        if (min(u, v), max(u, v)) in F or (min(u, w), max(u, w)) in F: continue
        stats["triples"] += 1
        Fv, Fw = Fm[v], Fm[w]
        def inv(a):  # K, f, g of a graph
            K = pc(a[v] & a[w]) + (a[v] >> w & 1)
            return K, pc(a[w] & Fv), pc(a[v] & Fw)
        A = [a for a in Gs if a[u] >> v & 1 and not a[u] >> w & 1]
        B = [a for a in Gs if a[u] >> w & 1 and not a[u] >> v & 1]
        image = set(); rho = Fraction(0); nB = 0
        for a in A:
            K, f, g = inv(a)
            xs = [x for x in range(n) if a[w] >> x & 1 and not (a[v] >> x & 1 or x == v or Fv >> x & 1)]
            assert len(xs) == d[w]-K-f and d[v]-K-g >= 1   # forward count; K+g<=d_v-1 on A
            rho += Fraction(d[w]-K-f, d[v]-K-g)
            for x in xs:
                b = list(a)
                for p, q, s in ((u, v, 0), (w, x, 0), (u, w, 1), (v, x, 1)):
                    b[p] ^= 1 << q; b[q] ^= 1 << p
                b = tuple(b)
                assert b in S and b in B and inv(b) == (K, f, g)   # valid, in B, (K,f,g) preserved
                assert (b, x) not in image; image.add((b, x))
        target = set()
        z = 0
        for b in B:
            K, f, g = inv(b)
            ys = [y for y in range(n) if b[v] >> y & 1 and not (b[w] >> y & 1 or y == w or Fw >> y & 1)]
            assert len(ys) == d[v]-K-g                           # backward count
            target |= {(b, y) for y in ys}; z += (K+g == d[v])
        assert image == target                                   # exact bijection of pairs
        assert len(B) == rho + z                                 # P(B)=P(A)rho+z (common factor 1/N)
        stats["z_pos"] += z > 0; stats["f_needed"] += any(inv(a)[1] for a in A)
        stats["g_needed"] += any(inv(a)[2] for a in A)
        stats["nofz_fails"] += z > 0 and len(B) != rho

def conditioned(n, d, F):
    """Q and law(G|A) are uniform on bases: check the identity there too (other triples)."""
    pairs = list(itertools.permutations(range(n), 2))
    if n >= 7: pairs = random.sample(pairs, 1)   # keep runtime short
    for u, v in pairs:
        if (min(u, v), max(u, v)) in F or d[u] < 1 or d[v] < 1: continue
        d2 = list(d); d2[u] -= 1; d2[v] -= 1
        F2 = F | {(min(u, v), max(u, v))}
        check(n, d2, F2)
        for w in range(n):
            if w in (u, v) or (min(u, w), max(u, w)) in F2 or d2[u] < 0: continue
            check(n, d2, F2 | {(min(u, w), max(u, w))})  # law(G|A) as a base (needs uw absent)

bases = [(6, [2]*6), (6, [3]*6), (6, [4]*6), (7, [2]*7), (7, [4]*7), (8, [3]*8), (8, [4]*8),
         (8, [3, 3, 2, 2, 4, 3, 1, 2]), (7, [3, 3, 3, 3, 2, 2, 2])]
for n, d in bases:
    print(n, d, flush=True)
    check(n, d, set())                                           # unconditioned, F empty
    for _ in range(0 if n >= 8 else 2):                                           # random forbidden sets (w in W has none by default)
        F = {(i, j) for i in range(n) for j in range(i+1, n) if random.random() < 0.15}
        check(n, d, F)
for n, d in [(6, [3]*6), (6, [4]*6)]:
    conditioned(n, d, set())
print(stats); assert stats["z_pos"] > 0 and stats["f_needed"] > 0 and stats["nofz_fails"] > 0
print("r84 PASS")

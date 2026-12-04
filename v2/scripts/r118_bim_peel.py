r"""r118: exact law of the residual R given G in the peel model G*_0~G(n,p), G uniform d-factor of G*_0.
P(R | G=F) ∝ p^|R| (1-p)^(|C|-|R|) / N(F ∪ R),  N(H) = #d-factors of H,  C = K_n \ F.
Compares with the Bernoulli null (weight 1). Z = # m-factors of R.  Run: python -I v2/scripts/r118_bim_peel.py"""
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations

def nfactors(edges, n, r):
    """# r-regular spanning subgraphs of the edge list (DP over vertices, state = remaining degrees)."""
    up = [[] for _ in range(n)]
    for u, v in edges: up[min(u, v)].append(max(u, v))
    @lru_cache(None)
    def go(v, need):
        if v == n: return int(all(x == 0 for x in need))
        nv = need[v]; cand = [u for u in up[v] if need[u] > 0]
        t = 0
        for S in combinations(cand, nv):
            nd = list(need); nd[v] = 0
            for u in S: nd[u] -= 1
            t += go(v + 1, tuple(nd))
        return t
    return go(0, (r,) * n)

def ff(x, j):
    r = 1
    for i in range(j): r *= x - i
    return r

def run(n, F, d, p, ms):
    C = [(u, v) for u in range(n) for v in range(u + 1, n) if (u, v) not in F and (v, u) not in F]
    N = len(C); F = list(F)
    assert nfactors(F, n, d) >= 1
    subs = []
    for mask in range(1 << N):
        R = [C[i] for i in range(N) if mask >> i & 1]
        subs.append((R, nfactors(F + R, n, d)))
    out = {}
    for tag in ("bern", "tilt"):
        W = [(len(R), (p**len(R)) * (1 - p)**(N - len(R)) / (1 if tag == "bern" else Nh)) for R, Nh in subs]
        Zt = sum(w for _, w in W); assert tag == "tilt" or Zt == 1
        Ek = sum(k * w for k, w in W) / Zt; Vk = sum(k * k * w for k, w in W) / Zt - Ek**2
        res = {"Ek": Ek, "Vk": Vk, "Zt": Zt}
        for m in ms:
            j = n * m // 2; FC = nfactors(C, n, m)
            zs = [nfactors(R, n, m) if len(R) >= j else 0 for R, _ in subs]
            EZ = sum(z * w for z, (_, w) in zip(zs, W)) / Zt; EZ2 = sum(z * z * w for z, (_, w) in zip(zs, W)) / Zt
            byk = {}
            for z, (k, w) in zip(zs, W):
                a = byk.setdefault(k, [0, 0]); a[0] += w; a[1] += z * w
            Ekz = {k: b / a for k, (a, b) in byk.items()}
            varE = sum(byk[k][0] * Ekz[k]**2 for k in byk) / Zt - EZ**2   # Var(E[Z|k])
            res[m] = dict(relvar=EZ2 / EZ**2 - 1, relvarEk=varE / EZ**2,
                          dev=max(abs(Ekz[k] / (FC * Fr(ff(k, j), ff(N, j))) - 1) for k in Ekz if ff(N, j) and byk[k][0] and FC and k >= j) if FC else None)
        out[tag] = res
    # single-edge conditional inclusion under tilt is <= p (N(H+e) >= N(H))
    q = []
    index = {tuple(R): Nh for R, Nh in subs}
    for R, Nh in subs:
        for e in C:
            if e in R: continue
            R1 = tuple(sorted(R + [e])); rho = Fr(index[R1] if R1 in index else nfactors(F + list(R1), n, d), Nh)
            assert rho >= 1
            q.append(p / (p + (1 - p) * rho))
    return N, out, (min(q), max(q))

if __name__ == "__main__":
    p = Fr(1, 2)
    cases = [("n=6 d=2 C6", 6, [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)], 2, (1, 2)),
             ("n=6 d=2 2K3", 6, [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3)], 2, (1, 2)),
             ("n=7 d=2 C7", 7, [(i, (i+1) % 7) for i in range(7)], 2, (2,)),
             ("n=8 d=3 cube", 8, [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)], 3, (1, 2))]
    for name, n, F, d, ms in cases:
        N, out, (qlo, qhi) = run(n, [tuple(sorted(e)) for e in F], d, p, ms)
        assert qhi <= p and 0 < qlo
        b, t = out["bern"], out["tilt"]
        print(f"{name}: |C|={N} p={p}  inclusion prob under tilt in [{float(qlo):.3f},{float(qhi):.3f}]")
        print(f"  Var k: bern {float(b['Vk']):.3f}  tilt {float(t['Vk']):.3f}   E k: bern {float(b['Ek']):.2f} tilt {float(t['Ek']):.2f}")
        for m in ms:
            if b[m]["dev"] is None: continue
            print(f"  m={m}: relvar Z bern {float(b[m]['relvar']):.3f} tilt {float(t[m]['relvar']):.3f}; "
                  f"Var(E[Z|k])/E^2 bern {float(b[m]['relvarEk']):.3f} tilt {float(t[m]['relvarEk']):.3f}; "
                  f"max rel dev of E_tilt[Z|k] from F(C)(k)_j/(N)_j: {float(t[m]['dev']):.3f} (bern {float(b[m]['dev'])})")
            assert b[m]["dev"] == 0  # r115 identity exact for Bernoulli
            assert t[m]["relvar"] > b[m]["relvar"]  # tilt does not tame Z at these sizes
        assert t["Vk"] > 0 and t["Vk"] < b["Vk"]
    print("PASS")

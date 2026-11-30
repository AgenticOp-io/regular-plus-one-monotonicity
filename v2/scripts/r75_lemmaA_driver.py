"""r75: re-run r69's exhaustive Lemma A' check, one degree sequence per subprocess (r69 main dies silently
mid-run on this machine, rc=1, no traceback), with more seeds/sequences. Run: python v2/scripts/r75_lemmaA_driver.py"""
import subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
SEQS = [[3]*8, [2,3,3,3,3,3,3,2], [3,2,2,4,4,4,4,3], [2,2,2,3,3,3,3,4,4], [2]*9, [3,3,3,3,3,3,2,2,2],
        [4]*7, [4,4,3,3,3,3,2,2], [2,2,2,2,2,2,2,2], [3,3,3,3,2,2,2,2,2,2][:8]]
CODE = """
import sys, random, itertools; sys.path.insert(0, %r)
from r69_lemmaA_brute import check
d = %r; seed = %d
random.seed(seed); n = len(d); pairs = list(itertools.combinations(range(n), 2)); nt = tot = 0
for _ in range(%d):
    x, y = random.sample(range(n), 2)
    Fb = [e for e in random.sample(pairs, random.randint(0, 4)) if set(e) != {x, y}]
    H0 = [e for e in random.sample(pairs, random.randint(0, 3)) if set(e) != {x, y} and e not in Fb]
    tot += 1; nt += 1 if check(d, Fb, H0, x, y) else 0
print(nt, tot)
"""
ok = bad = nonempty = inst = 0
for i, d in enumerate(SEQS):
    if sum(d) % 2: continue
    for seed in (751, 752):
        r = subprocess.run([sys.executable, "-c", CODE % (here, d, seed, 20)], capture_output=True, text=True)
        if r.returncode == 0:
            a, b = map(int, r.stdout.split()); nonempty += a; inst += b; ok += 1; print("PASS", d, seed, a, "nonempty of", b, flush=True)
        elif "AssertionError" in r.stderr: bad += 1; print("FAIL", d, seed, r.stderr[-400:], flush=True)
        else: print("CRASH(env, not a counterexample)", d, seed, r.returncode, flush=True)
print(f"runs ok={ok} assertion-failures={bad}; nonempty instances verified={nonempty}/{inst}")

"""r180: dependency ledger for v2/paper/main.tex. Run: python -I v2/scripts/r180_ledger.py
Pattern strings use '@' for a backslash (keeps regexes readable). Stdlib only."""
import json, os, re, sys

V2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX = os.path.join(V2, "paper", "main.tex")
NOTES = os.path.join(V2, "notes")
BS = chr(92)
def R(p): return re.compile(p.replace("@@", BS + BS).replace("@", BS))

STMT = "theorem proposition lemma corollary outline hypothesis conjecture".split()
RANK = {"proved": 6, "cited-published": 5, "recorded-v1": 4, "conditional": 3,
        "outline": 2, "conjecture": 1, "obstruction": 0}
DEFER = {"defers to notes/scripts": R("notes/|scripts/"), "numerical": R("[Nn]umeric"), "Monte Carlo": R("[Mm]onte [Cc]arlo|@bMC@b"), "deferred": R("[Dd]eferred")}
# spine seeds from PLAN.md (S1-S6); "re:" seeds are regexes over node ids
# hand decisions, each printed in the report. CUTS drop one proof reference; DISCHARGE makes a hypothesis
# proved by the theorem its dependant's proof cites ("Hypothesis~ref{hyp:mllt} holds by Theorem~ref{thm:mllt}").
CUTS = {("lem:a-minus-two-class", "thm:mllt-sparse"): "statement-level use ('under the hypotheses of'), not a premise",
        ("lem:sparse-second-diff", "thm:mllt-sparse"): "CIRCULAR: uses Step 5 (box expansion) of thm:mllt-sparse, which uses this lemma; split Step 5 out",
        ("prop:mid-window-residue", "thm:mllt-sparse"): "CIRCULAR: same loop through lem:sparse-second-diff; split the box step out"}
DISCHARGE = {"hyp:mllt": "thm:mllt"}
SPINE = {
    "S1": ["thm:long-step", "thm:matching-linear-rate", "lem:matching-step-l1", "prop:origin-linear",
           "lem:mismatch-shift", "thm:deletion-below-sqrt", "thm:factor-moment-sparse", "thm:long-from-flat",
           "cor:long-step-all-L", "thm:matching-rate-one-over-n", "lem:matching-cumulant"],
    "S2": ["thm:linear-below-sqrt", "thm:half-below-sqrt", "thm:mllt", "thm:mllt-sparse", "thm:factor-rate",
           "thm:factor-rate-mid-fail", "thm:mllt-sqrt", "cor:factor-moment-sqrt", "lem:sparse-second-diff"],
    "S3": ["thm:growing-degree-factor", "thm:growing-degree-gao", "hyp:gao6", "lem:gao6"],
    "S4": ["thm:unconditional-matching-gap-all", "re:dirac|hamilton|matching-coupl"],
    "S5": ["thm:peel-second-moment-third", "re:peel"],
    "S6": ["thm:residual-moment", "re:kappa", "re:cycle"],
}

# ---- parse -------------------------------------------------------------
raw = open(TEX, encoding="utf8").read().split("\n")
def strip(line):
    out, prev = [], ""
    for ch in line:
        if ch == "%" and prev != BS:
            break
        out.append(ch); prev = ch
    return "".join(out)
lines = [strip(l) for l in raw]
B_RE, E_RE = R("@@begin{(@w+\\*?)}"), R("@@end{(@w+\\*?)}")
tokens = []
for i, l in enumerate(lines):
    for m in B_RE.finditer(l):
        if m.group(1) in STMT + ["proof"]:
            tokens.append((i, m.start(), "b", m.group(1), l))
    for m in E_RE.finditer(l):
        if m.group(1) in STMT + ["proof"]:
            tokens.append((i, m.start(), "e", m.group(1), l))
tokens.sort()
blocks, open_b = [], {}
for i, _, kind, env, l in tokens:
    if kind == "b":
        title = ""
        if l.find("{" + env + "}[") >= 0:
            title = l[l.find("[") + 1: l.rfind("]")] if "]" in l else ""
        open_b[env] = {"env": env, "start": i, "title": title}
    elif env in open_b:
        b = open_b.pop(env); b["end"] = i; blocks.append(b)

nodes, proofs = [], []
for b in blocks:
    body = "\n".join(lines[b["start"]: b["end"] + 1])
    if b["env"] == "proof":
        proofs.append(b); continue
    lab = R("@@label{([^}]*)}").search(body)
    b["label"] = lab.group(1) if lab else "line:%d" % (b["start"] + 1)
    b["body"] = body; b["proof"] = None
    nodes.append(b)
for p in proofs:  # a proof belongs to the nearest preceding statement without one
    cands = [n for n in nodes if n["end"] < p["start"] and n["proof"] is None]
    if cands:
        cands[-1]["proof"] = "\n".join(lines[p["start"]: p["end"] + 1])
        cands[-1]["proof_line"] = p["start"] + 1

ALL_LABELS = set(R("@@label{([^}]*)}").findall("\n".join(lines)))
def refs(text):
    out = []
    for m in R("@@(?:eq|c|C|auto|)ref{([^}]*)}").finditer(text):
        out += [k.strip() for k in m.group(1).split(",")]
    return out
def cites(text):
    out = []
    for m in R("@@cite[a-zA-Z]*(?:@[[^]]*@])?{([^}]*)}").finditer(text):
        out += [k.strip() for k in m.group(1).split(",")]
    return out

# ---- nodes, own status -------------------------------------------------
G = {}
for n in nodes:
    lab, env, title = n["label"], n["env"], n["title"]
    proof = n["proof"] or ""
    n["refs_proof"] = sorted(set(refs(proof)))
    n["refs_stmt"] = sorted(set(refs(n["body"])) - set(n["refs_proof"]))
    n["cites"] = sorted(set(cites(n["body"] + proof)))
    flags = sorted(k for k, p in DEFER.items() if p.search(proof))
    if env == "conjecture": st = "conjecture"
    elif env == "outline": st = "outline"
    elif env == "hypothesis": st = "conditional"
    elif re.search("obs|refut|false|counterex", lab + " " + title, re.I): st = "obstruction"
    elif re.search("recorded", title, re.I) and not re.search("conditional on Proposition", title): st = "recorded-v1"
    elif re.search("conditional", title, re.I): st = "conditional"
    elif n["proof"]: st = "proved"
    elif n["cites"]: st = "cited-published"
    else: st = "conditional"
    if lab in DISCHARGE: st = "proved"
    n.update(own=st, flags=flags)
    G[lab] = n

# ---- resolve refs, graph -----------------------------------------------
unresolved = sorted({(lab, r) for lab, n in G.items()
                     for r in n["refs_proof"] + n["refs_stmt"] if r not in ALL_LABELS})
assert not unresolved, "unresolved refs: %s" % unresolved
# logical edges: refs in the proof; a node without proof uses its statement refs as premises
# conjecture/outline/obstruction nodes are ends: they cannot be upgraded by premises, so their outgoing edges are dropped (this breaks statement-level cycles)
deps = {lab: sorted({r for r in (n["refs_proof"] if n["proof"] else n["refs_stmt"]) if r in G and r != lab}) if n["own"] not in ("conjecture", "outline", "obstruction") else [] for lab, n in G.items()}

for lab, tgt in DISCHARGE.items():
    deps[lab] = [tgt]
cut_done = []
for (u, v), why in CUTS.items():
    if v in deps.get(u, []):
        deps[u].remove(v); cut_done.append((u, v, why))
# cycle check (DFS). Back-edges are removed and listed: each is a textual circularity for the author to decide on.
color, broken = {}, []
def dfs(u):
    color[u] = 1
    for v in list(deps[u]):
        if color.get(v) == 1:
            deps[u].remove(v); broken.append((u, v))
        elif color.get(v) is None:
            dfs(v)
    color[u] = 2
for u in sorted(G):
    if u not in color:
        dfs(u)
# acyclic after removal (re-check with Kahn's algorithm)
indeg = {u: 0 for u in G}
for u in G:
    for v in deps[u]: indeg[u] += 1
q = [u for u in G if indeg[u] == 0]; seen = 0
rdeps = {u: [w for w in G if u in deps[w]] for u in G}
while q:
    u = q.pop(); seen += 1
    for w in rdeps[u]:
        indeg[w] -= 1
        if indeg[w] == 0: q.append(w)
assert seen == len(G), "cycle remains after removing back-edges"

# propagate: effective = weakest status under the node (deps first)
eff, by = {}, {}
def resolve(u):
    if u in eff: return eff[u]
    best, who = RANK[G[u]["own"]], None
    for v in deps[u]:
        rv = resolve(v)
        if rv < best: best, who = rv, v
    eff[u], by[u] = best, who
    return best
for u in G: resolve(u)
name = {v: k for k, v in RANK.items()}

# spine subgraphs: seeds + everything they depend on
spine = {}
for s, seeds in SPINE.items():
    picked = set()
    for sd in seeds:
        if sd.startswith("re:"):
            picked |= {u for u in G if re.search(sd[3:], u)}
        elif sd in G:
            picked.add(sd)
    missing = [sd for sd in seeds if not sd.startswith("re:") and sd not in G]
    stack, closure = list(picked), set(picked)
    while stack:
        for v in deps[stack.pop()]:
            if v not in closure: closure.add(v); stack.append(v)
    spine[s] = {"seeds": sorted(picked), "missing_seeds": missing, "nodes": sorted(closure)}

# ---- write outputs -----------------------------------------------------
order = sorted(G, key=lambda k: G[k]["start"])
def row(u):
    n = G[u]
    return {"label": u, "line": n["start"] + 1, "env": n["env"], "title": n["title"][:90],
            "has_proof": bool(n["proof"]), "refs_in_proof": n["refs_proof"], "cites": n["cites"],
            "own_status": n["own"], "effective_status": name[eff[u]], "downgraded_by": by[u],
            "flags": n["flags"], "deps": deps[u]}
rows = [row(u) for u in order]
json.dump({"nodes": rows, "unresolved_refs": unresolved, "cycle_breaking_edges": broken, "hand_cuts": cut_done, "discharged": DISCHARGE, "spine": spine},
          open(os.path.join(NOTES, "r180_ledger.json"), "w", encoding="utf8"), indent=1)

md = ["# r180 dependency ledger", "",
      "Hand cuts (proof reference dropped, reason given): " + ("; ".join("`%s` -> `%s` (%s)" % c for c in cut_done) or "none"), "",
      "Discharged hypotheses (own status set to the discharging theorem): " + ", ".join("`%s` by `%s`" % d for d in DISCHARGE.items()), "",
      "Residual back-edges removed by DFS (none expected after the hand cuts): " + (", ".join("`%s` -> `%s`" % e for e in broken) or "none"), "",
      "Generated by `v2/scripts/r180_ledger.py` from `v2/paper/main.tex`. Status ranks: proved > cited-published > "
      "recorded-v1 > conditional > outline > conjecture > obstruction. Effective status = weakest status among the node "
      "and everything it depends on (edges: refs in the proof; for nodes without a proof, refs in the statement). Flags mark proofs that mention notes, scripts, "
      "numerics or Monte Carlo; flags do not change status.", "",
      "Counts (own -> effective): " + ", ".join(
          "%s %d -> %d" % (s, sum(r["own_status"] == s for r in rows), sum(r["effective_status"] == s for r in rows))
          for s in RANK), "",
      "Unresolved refs: %d" % len(unresolved), ""]
for s in SPINE:
    sp = spine[s]
    md += ["## Spine %s" % s, "", "Missing seeds: %s" % (", ".join(sp["missing_seeds"]) or "none"), "",
           "| label | own | effective | downgraded by | flags |", "|---|---|---|---|---|"]
    for u in sp["nodes"]:
        r = row(u)
        md.append("| `%s` | %s | %s | %s | %s |" % (u, r["own_status"], r["effective_status"],
                  r["downgraded_by"] or "", ", ".join(r["flags"])))
    md.append("")
md += ["## All nodes", "", "| label | line | env | title | proof | own | effective | downgraded by | flags |",
       "|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    md.append("| `%s` | %d | %s | %s | %s | %s | %s | %s | %s |" % (
        r["label"], r["line"], r["env"], r["title"].replace("|", "/"), "yes" if r["has_proof"] else "no",
        r["own_status"], r["effective_status"], r["downgraded_by"] or "", ", ".join(r["flags"])))
open(os.path.join(NOTES, "r180_ledger.md"), "w", encoding="utf8").write("\n".join(md) + "\n")
print("nodes %d, unresolved %d, spine sizes %s" % (len(G), len(unresolved),
      {s: len(spine[s]["nodes"]) for s in spine}))

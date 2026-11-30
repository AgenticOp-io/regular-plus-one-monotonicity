# Plan: Complete remaining open proofs (r78–r80)

**Status:** 3 steps remaining, no worker has been assigned yet.

## Work state at start of session

- **Last completed:** r77 (committed `507303d`), which re-derived the inputs to r76 as exact Fractions.
- **Paper:** `v2/paper/main.tex` compiles 108 pages, 0 errors (per r77 worker report).
- **Fully proved:** r62–r77 (Gap 2, L1′, main theorem, all §4(e),(g),(f) constants, all §4(c) constants).

## Open items (must be worker-driven)

### Step 1: Re-derive §4(d) constants 932 and 466 exactly

**What:** Lines 57–58 of `v2/notes/r68_verified.md` define two constants in section 4(d) of the proof that have not been re-derived since r68. The two constants are:
- **932:** appears in the bound `a_v R2 ≤ (932 + 75T) D/n²`
- **466:** appears in the bound `a_v R2 ≤ 466 D/n²` (the K ≤ d_v/2 part)

**How:** Create a Python script `scripts/r78_sec4d.py` using exact Fraction arithmetic that:
1. Verifies the derivation of both constants from first principles
2. Checks the proof against the exact bounds stated in r68
3. For the 932 constant: re-derive from "170 + 932 + 18 + 85" piece structure (see `v2/notes/r76_sec4eg.md` line 15)
4. For the 466 constant: re-derive from "(2/d_v)(2.08 λ²)/(d_v(d_v−1)) ≤ 466 D/n²" with the full regime

**Output:** 
- Script file: `scripts/r78_sec4d.py` (runs with `python -I`, asserts pass)
- Note file: `v2/notes/r78_sec4d.md` documenting the derivation, intermediate checks, and all constants
- **Merge into:** `v2/paper/main.tex` section 4(d) to replace the unproved constants with exact references
- **Update:** `v2/notes/STATUS.md` to mark r78 as closed

**Dependencies:** None. This can run independently and in parallel.

---

### Step 2: Prove Lemma A′ for all n

**What:** Lemma A′ ("P(H|H₀) ≤ b^|H|") has been brute-force tested for n ≤ 9 (r75) but no general proof exists. It is currently an open gap blocking the full r68 proof.

**How:** Choose one of two routes:
1. **Combinatorial proof:** derive from first principles without computational checking
2. **Extended computational proof:** brute-force check for n ≤ some larger threshold (e.g., n ≤ 20–30) + asymptotic argument

**Output:**
- Note file: `v2/notes/r79_lemmaA.md` with the proof or proof sketch
- If computational: script file `scripts/r79_lemmaA.py` with all checks and asserts
- **Merge into:** `v2/paper/main.tex` section 2 (where Lemma A′ is stated) to include the full proof
- **Update:** `v2/notes/STATUS.md` to mark r79 as closed

**Dependencies:** None. This can run independently and in parallel.

---

### Step 3: Reprove the moment bound P(K ≥ m) ≤ 2λ^m/m!

**What:** The moment bound on the codegree random variable K is used throughout r68–r77 but was proved only in r74 and not revisited. It needs to be re-proved to close all gaps.

**How:** 
1. Re-derive the proof from r74, with exact Fraction arithmetic where applicable
2. Use the full regime: k ≥ 3, 3 ≤ D ≤ n/(10k), n ≥ 100k² + 1000k
3. Verify against numerical bounds for small n

**Output:**
- Note file: `v2/notes/r80_moment_bound.md` with the full proof
- Script file (if applicable): `scripts/r80_moment_bound.py` with numerical checks
- **Merge into:** `v2/paper/main.tex` section 2 (where the moment bound is stated) to include the full proof or reference
- **Update:** `v2/notes/STATUS.md` to mark r80 as closed

**Dependencies:** None. This can run independently and in parallel.

---

## Workflow

1. **Start workers:** Launch 3 independent worker chats, one for each step above.
2. **Monitor:** As each worker completes their step, check that:
   - All scripts run with `python -I` without errors
   - All asserts pass
   - Notes are clear and self-contained
   - LaTeX merge compiles with no errors
3. **Merge:** Once all 3 workers report completion:
   - Merge their note files into the main notes directory
   - Fold their derivations into `v2/paper/main.tex`
   - Update `v2/notes/STATUS.md` with all 3 as closed
   - Commit and push to `master`
4. **Final check:** Recompile `v2/paper/main.tex`, verify it still has 0 undefined refs, 0 errors.

---

## Context for workers

**Repo layout:**
```
v2/paper/main.tex          — The active manuscript (108 pages, compiles clean)
v2/notes/STATUS.md         — High-level status (to be updated after each step)
v2/notes/r77_inputs.md     — Most recent completed work (inputs to r76, Exact Fractions)
v2/notes/r76_sec4eg.md     — Prior work (re-derivation of §4(e), (g) constants)
v2/notes/r68_verified.md   — The bounds being re-derived (source of 932, 466)
scripts/r77_inputs.py      — Example of Exact Fraction script style to follow
```

**Key regime (applies to all steps):**
- k ≥ 3 (cluster size ≥ 3)
- 3 ≤ D ≤ n/(10k) (host degree in range)
- n ≥ 100k² + 1000k (host size floor)
- b = 1.2D/n ≤ 1/25 (bias parameter)
- λ = nb² (scaling parameter)

**Key papers/refs:**
- Lemma A′: r68 sec 2 (to be completed in r79)
- Moment bound: r74 (to be completed in r80)
- §4(d) constants: r68 lines 57–58 (to be completed in r78)

**All work is in Python using `fractions.Fraction` for exact arithmetic.** Run with `python -I` and ensure all asserts pass.

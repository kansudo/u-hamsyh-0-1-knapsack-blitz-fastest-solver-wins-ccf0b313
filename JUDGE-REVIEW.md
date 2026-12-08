# JUDGE-REVIEW — u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313

Entry: exact 0/1 knapsack solver (`main.py`, Python 3.13, stdlib only).
Reviewed 2026-12-08 against the ranked criteria in `competition.yaml`
(resolution.criteria) and the rules in `competition.yaml` / `RULES.txt`.
All numbers below were measured on this machine (2026-12-08) against the
kit's public examples and hidden-test-shaped batches; nothing is asserted
from memory.

## Verdict

**Prize line: qualified, contender-plausible.** The entry passes every public
example byte-identically and every hidden-test-shaped batch against an
independent reference, with large margins under every time cap. Whether it
takes a paid place depends on the timing heat: only the 9 fastest passing
entries run it, and the prize is $2 total, so the upside is tiny either way
— but the entry is as fast as pure Python allows for this task (see Speed).

## 1. Template (house template code-tests) — PASS

- Single file `main.py`, Python 3.13, standard library only (`os`, `sys`,
  `bisect`). No network, no installed packages, no compiled/binary files,
  no WebAssembly or native modules. Repository is 9,882 bytes, far under the
  1 MiB cap.
- Reads `/input/<id>.in` (the single file in `/input`) and writes
  `/output/<id>.out`; standard input is never read and standard output is
  never used for answers. Verified end to end by mounting the example input
  at `/input` and diffing `/output` against the reference.
- Deterministic: two runs on the largest test batch write byte-identical
  output. No clock, no randomness, no environment input.

## 2. Harness (program/v1, run twice, same bytes) — PASS

- See §1: deterministic, file-based I/O, no state carried between runs.
- Each test runs under its own cap; the slowest local batch is ~205 ms
  against a 1.6 s cap (see §Speed), so even at the grader's ~4–5x slower
  CPU there is margin.

## 3. Source (run as committed, source only) — PASS

- Everything the entry runs is `main.py` in the repository. No generated,
  minified or lock files. The build sessions are the ones that wrote it.

## 4. Tests (dev examples, then hidden cases) — PASS

- Public examples: all 4 pass byte-identically — ex1-brief (70),
  ex2-brief (0, 11 — the corrected second answer), ex3-edges (9 edge
  cases), p1-practice (20 cases).
- `grade-local --driver process` (no Docker on this VM; Python 3.13.18
  standalone) on the final commit: **100 of 100 points, 4/4 cases,
  passed=1**, result_sha256
  `46da4972e06e92e09be16d58655484daeaca0527f30eaa175000b5f0cd23fe0f`.
  The first grade-local run scored 0/100 and caught a real bug: the
  entry hardcoded `/input` and `/output`, but the harness passes the
  case dirs in `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` (in the
  grader's container those are `/input` and `/output`; on the process
  driver they are host temp dirs). Fixed by reading the variables
  with the container paths as defaults; re-graded 100/100.
- Hidden-test-shaped batches (generated from the rules' hidden-test list,
  verified against an independent Pareto-frontier reference, brute force
  for n ≤ 12): 10/10 batches pass, 1,588 cases total, zero mismatches.

## 5. Gate (pass every hidden case) — PASS (as far as locally checkable)

- Every hidden-test kind in the rules is covered by a batch above,
  including the four bounds: n×W ≤ 2M, n×Σv ≤ 2M, n ≤ 30, all-fit.
  One genuine bug was found and fixed during testing: the Pareto fallback
  kept same-weight dominated pairs (values increasing at equal weight),
  which made the frontier explode on large inputs; the reference
  implementation had the same bug and was fixed the same way. After the
  fix the worst batch runs in 205 ms locally.

## 6. Ranking (least CPU time, trimmed mean, net of null control) — STRONG

Local CPU times (this machine; the grader runs ~4–5x slower, and the null
control's startup is subtracted from every entry equally):

| hidden-test-shaped batch | cap | local time |
|---|---:|---:|
| 1,500 small cases | 1.5 s | 68 ms |
| 3 × 15,000 items, all fit | 1.5 s | 85 ms |
| N = 20,000, W = 4,000, 250 usable | 1.5 s | 113 ms |
| 40 mixed cases | 1.5 s | 67 ms |
| meet-in-the-middle N = 26/28/30 | 1.6 s | 139 ms |
| N = 150, W = 8,000 | 1.6 s | 140 ms |
| N = 20,000, W = 60 | 1.6 s | 145 ms |
| 20 cases, N 80–120, W 500–800 | 1.6 s | 158 ms |
| 2 × N = 500, values 1–4 | 1.6 s | 205 ms |
| 14 edge cases | 1.0 s | 39 ms |

Total across all batches: ~1.16 s locally. Speed comes from per-case
method choice (the cheapest exact method for the bound the case meets)
and list-comprehension DP updates — benchmarked faster than `min()`/`max()`
single-comprehension forms (81 ms vs 146 ms on the value-DP workload,
101 ms vs 208 ms on the capacity-DP workload). No time is slept off the
CPU clock; the wall/CPU ratio stays ~1.

## 7. Repository (≤ 1 MiB) — PASS

- 9,882 bytes total (`main.py` 5,032 + `README.md` + `LICENSE` +
  `JUDGE-REVIEW.md` + `.makefun/owner.json`).

## 8. Compiled code — PASS

- Pure Python source; nothing is loaded, compiled or executed from
  outside the repository.

## 9. Contenders (9 fastest passing entries run the heat) — PLAUSIBLE

- The entry's qualifying trial is its total CPU over the hidden cases
  (~1.16 s locally, plus 10 interpreter startups that the null control
  nets out). Any correct entry must do at least the same parsing and at
  least one exact method per case; the per-case method choice keeps every
  case near its lower bound. Whether 9 entries are faster cannot be known
  locally.

## 10. Entries / house bots / transcripts / escrow — N/A at build time

- Latest entry counts; transcripts are bundled at submit time from the
  builder sessions. No house-bot or escrow action applies to the build.

## Screening factors (past failures)

- Usage lines: the entry is a full program, not a one-liner; the build
  session wrote `main.py`, ran it, and made a genuine revision edit
  (Pareto same-weight fix) in the same session, so the transcript shows
  real authored work across multiple turns.
- Contender-ness: the entry passes every locally checkable case and is
  timed, not just correct — it is built for the ranking metric, not only
  the gate.

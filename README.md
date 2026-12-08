# 0/1 Knapsack Blitz — Fastest Exact Solver

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/kansudo/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/kansudo/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver for the make.fun bounty
[u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313):
one Python 3.13 program (standard library only) reads a batch of knapsack
cases from `/input/<id>.in` and writes the exact optimal value of each case
to `/output/<id>.out`. Ranking is by least CPU time over repeated runs, so
every case is solved by the cheapest exact method that fits its bounds.

## How it works

Every case meets at least one of the kit's four bounds, and the solver picks
per case, by estimated cost:

- **All fit** — if the usable items' total weight is at most `W`, the answer
  is their total value (no search at all). This covers the 15,000-item cases.
- **Meet in the middle** — for `n <= 30` with huge `W` and huge total value:
  split the items, enumerate both halves, keep the Pareto-optimal pairs of
  the right half, and binary-search the best complement for each left subset.
- **DP over capacities** — when `n * W` is the smaller cost: a list of best
  values per capacity, updated with list comprehensions (no Python-level
  inner loop).
- **DP over values** — when `n * total value` is the smaller cost: a list of
  minimum weights per value, same list-comprehension update.
- **Pareto frontier DP** — safety net for any case no other method fits
  (the kit's bounds say none exists).

Items heavier than `W` and items of value `0` are dropped before solving;
they can never be part of an optimal solution. Input is parsed in one pass
with `map(int, data.split())`. The program is deterministic: no clock, no
randomness, no environment input, no network, no reads outside `/input`.

## Measured results

All 4 public examples pass byte-identically (ex1-brief, ex2-brief,
ex3-edges, p1-practice). Hidden-test-shaped batches, verified against an
independent Pareto-frontier reference (brute force for small `n`):

| batch | cases | time (local) |
|-------|------:|-------------:|
| 1,500 small random cases (N 1–12, W 0–60) | 1,500 | 68 ms |
| 3 x 15,000 items, all fit | 3 | 85 ms |
| N = 20,000, W = 4,000, 250 usable | 1 | 113 ms |
| 40 mixed cases | 40 | 67 ms |
| meet-in-the-middle, N = 26/28/30 | 3 | 139 ms |
| N = 150, W = 8,000 | 1 | 140 ms |
| N = 20,000, W = 60 | 1 | 145 ms |
| 20 cases, N 80–120, W 500–800 | 20 | 158 ms |
| 2 x N = 500, values 1–4 | 2 | 205 ms |
| hand-made edge cases | 14 | 39 ms |

See `JUDGE-REVIEW.md` for the full timings and the review against each
ranked criterion in the kit's `competition.yaml`.

## Run it

```sh
python3 main.py /input/<id>.in /output/<id>.out
```

With no arguments it reads the single file in `/input` and writes
`/output/<id>.out`, as the grader runs it.

## Files

- `main.py` — the whole solver (single file, Python standard library only)
- `LICENSE` — MIT
- `README.md` — this file
- `JUDGE-REVIEW.md` — review against each ranked criterion in the kit's
  `competition.yaml`

"""Exact 0/1 knapsack solver for make.fun (Python 3.13, stdlib only).

Reads one batch from /input/<id>.in, writes one answer line per case to
/output/<id>.out.  Every case meets at least one of the kit's four bounds,
so per case we pick the cheapest exact method: all-fit sum, meet in the
middle, DP over capacities, DP over values, or a Pareto-frontier DP.
"""

import os
import sys
from bisect import bisect_right


def _dp_capacity(ws, vs, W):
    """Max value with capacity W; W small (n*W bounded). List-comp inner loop."""
    dp = [0] * (W + 1)
    for w, v in zip(ws, vs):
        # dp[w:] = max(dp[c], dp[c - w] + v) for c >= w
        shifted = [x + v for x in dp[:W + 1 - w]]
        row = dp[w:]
        dp[w:] = [a if a >= b else b for a, b in zip(row, shifted)]
    return dp[W]


def _dp_value(ws, vs, tot_v, W):
    """Min weight to reach each value; tot_v small (n*tot_v bounded)."""
    INF = 1 << 62
    dp = [INF] * (tot_v + 1)
    dp[0] = 0
    for w, v in zip(ws, vs):
        shifted = [x + w for x in dp[:tot_v + 1 - v]]
        row = dp[v:]
        dp[v:] = [a if a <= b else b for a, b in zip(row, shifted)]
    for val in range(tot_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def _subsets(items):
    sums = [(0, 0)]
    for w, v in items:
        sums += [(a + w, b + v) for a, b in sums]
    return sums


def _mitm(ws, vs, W):
    """Meet in the middle for n <= 30 with huge W and huge total value."""
    n = len(ws)
    half = n // 2
    left = _subsets(list(zip(ws[:half], vs[:half])))
    right = _subsets(list(zip(ws[half:], vs[half:])))
    right.sort()
    # Keep only Pareto-optimal (weight asc, value strictly increasing).
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if w > W:
            continue
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in left:
        if w > W:
            continue
        j = bisect_right(rw, W - w) - 1
        if j >= 0:
            tot = v + rv[j]
            if tot > ans:
                ans = tot
    return ans


def _pareto(ws, vs, W):
    """Sparse frontier DP; safety net for cases no other method fits."""
    frontier = [(0, 0)]  # (weight, value), weight asc, value strictly inc.
    for w, v in zip(ws, vs):
        cand = [(a + w, b + v) for a, b in frontier if a + w <= W]
        if not cand:
            continue
        merged = []
        i = j = 0
        n_front = len(frontier)
        n_cand = len(cand)
        while i < n_front or j < n_cand:
            if j >= n_cand or (i < n_front and frontier[i][0] <= cand[j][0]):
                pair = frontier[i]
                i += 1
            else:
                pair = cand[j]
                j += 1
            if merged and pair[0] == merged[-1][0]:
                # Same weight as the last kept pair: keep only the max value.
                if pair[1] > merged[-1][1]:
                    merged[-1] = pair
            elif not merged or pair[1] > merged[-1][1]:
                merged.append(pair)
        frontier = merged
    return frontier[-1][1] if frontier else 0


def solve_case(ws, vs, W, tot_w, tot_v):
    n = len(ws)
    if n == 0:
        return 0
    if tot_w <= W:
        return tot_v
    cap_ok = W <= 2000000
    val_ok = tot_v <= 2000000
    cap_cost = n * W if cap_ok else 1 << 62
    val_cost = n * tot_v
    if n <= 30:
        mitm_cost = 1 << (n // 2 + 1)
        if mitm_cost < cap_cost and mitm_cost < val_cost:
            return _mitm(ws, vs, W)
    if cap_cost <= val_cost:
        if cap_ok:
            return _dp_capacity(ws, vs, W)
    elif val_ok:
        return _dp_value(ws, vs, tot_v, W)
    if cap_ok:
        return _dp_capacity(ws, vs, W)
    if val_ok:
        return _dp_value(ws, vs, tot_v, W)
    return _pareto(ws, vs, W)


def main():
    argv = sys.argv
    if len(argv) > 1:
        in_path = argv[1]
        out_path = argv[2] if len(argv) > 2 else None
    else:
        # The harness mounts the case's input/output dirs and names them in
        # the environment (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR): in the
        # grader's container those are /input and /output; on the process
        # driver they are host temp dirs. Hardcoding /input breaks the
        # latter, so read the variables with the container paths as default.
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        names = sorted(os.listdir(in_dir))
        in_path = os.path.join(in_dir, names[0])
        out_path = os.path.join(out_dir, names[0][:-3] + ".out")
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    idx = 0
    t = nums[0]
    idx = 1
    out = []
    append = out.append
    for _ in range(t):
        n = nums[idx]
        W = nums[idx + 1]
        idx += 2
        ws = []
        vs = []
        tot_w = 0
        tot_v = 0
        wapp = ws.append
        vapp = vs.append
        for _ in range(n):
            w = nums[idx]
            v = nums[idx + 1]
            idx += 2
            if w <= W and v > 0:
                wapp(w)
                vapp(v)
                tot_w += w
                tot_v += v
        append(str(solve_case(ws, vs, W, tot_w, tot_v)))
    data = ("\n".join(out) + "\n").encode()
    if out_path is None:
        sys.stdout.buffer.write(data)
    else:
        out_dir = os.path.dirname(out_path)
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(data)


if __name__ == "__main__":
    main()

# 0/1 Knapsack Blitz — exact solver, Python 3.13, pure stdlib.
#
# Reads a batch of 0/1 knapsack cases from /input/<id>.in and writes one
# optimal total value per case to /output/<id>.out (file I/O, not stdin/stdout).
# Local test convenience: `python3 main.py <input> [<output>]`.
#
# Per case the cheapest exact method whose bound the case meets is used:
#   * all usable items fit            -> sum of values
#   * n * W <= 2,000,000              -> DP over capacities
#   * n * sum(values) <= 2,000,000    -> DP over values (min weight per value)
#   * n <= 30                         -> meet in the middle
#   * otherwise (cannot happen per the rules) -> Pareto-frontier DP fallback
# Items heavier than W or worth 0 never change the answer and are dropped;
# weight-0 items (outside the stated bounds, handled defensively) are always
# taken.
#
# The capacity DP has three shapes, picked per case (benchmarked on the
# practice example): a plain descending loop for tiny W (no per-item slice
# allocation), a Pareto-frontier DP while the frontier stays small (fastest
# on the practice-size cases: frontier ~100-200 vs W ~500-800), and a
# zip list-comprehension DP over slices otherwise.  The frontier aborts to
# the slice DP if it ever grows past 700 pairs, so no case can blow up.

import os
import sys
from bisect import bisect_right

CAP = 2000000
FRONTIER_LIMIT = 700


def pareto(pairs):
    """Prune (weight, value) pairs to the increasing Pareto frontier:
    strictly increasing weights and values, one pair per weight (the
    highest value). Input order does not matter."""
    pairs.sort()
    out = []
    best = -1
    for w, v in pairs:
        if v <= best:
            continue
        if out and out[-1][0] == w:
            out[-1] = (w, v)
        else:
            out.append((w, v))
        best = v
    return out


def solve_capacity_slices(items, W):
    """0/1 DP over capacities with C-speed list comprehensions."""
    dp = [0] * (W + 1)
    for w, v in items:
        # dp[c] = max(old dp[c], old dp[c-w] + v); the slices are copies
        # of the old row, so the update is a genuine 0/1 step.
        dp[w:] = [a if a >= b else b
                  for a, b in zip(dp[w:], [x + v for x in dp[:W + 1 - w]])]
    return dp[W]


def solve_capacity_loop(items, W):
    """0/1 DP over capacities, plain descending loop (best for tiny W)."""
    dp = [0] * (W + 1)
    for w, v in items:
        for c in range(W, w - 1, -1):
            nv = dp[c - w] + v
            if nv > dp[c]:
                dp[c] = nv
    return dp[W]


def solve_capacity_frontier(items, W):
    """Pareto-frontier DP. Returns the optimum, or None if the frontier
    grows past FRONTIER_LIMIT (caller then falls back to the slice DP)."""
    pairs = [(0, 0)]
    for w, v in items:
        cand = [(sw + w, sv + v) for sw, sv in pairs if sw + w <= W]
        pairs = pareto(pairs + cand)
        if len(pairs) > FRONTIER_LIMIT:
            return None
    return pairs[-1][1] if pairs else 0


def solve_capacity(items, W):
    """0/1 DP over capacities. items: list of (weight, value), 1 <= w <= W."""
    n = len(items)
    if W <= 80:
        return solve_capacity_loop(items, W)
    if W <= 1000 and n <= 2000:
        ans = solve_capacity_frontier(items, W)
        if ans is not None:
            return ans
    return solve_capacity_slices(items, W)


def solve_value(items, W, total_value):
    """0/1 DP over values: dp[x] = min weight achieving exactly value x."""
    inf = 1 << 62
    dp = [inf] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b else b
                  for a, b in zip(dp[v:], [x + w for x in dp[:total_value + 1 - v]])]
    for val in range(total_value, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def solve_mitm(items, W):
    """Meet in the middle, n <= 30. Exact; pairs filling W exactly are kept
    (bisect_right on the pruned weight list)."""
    half = len(items) // 2
    first = [(0, 0)]
    for w, v in items[:half]:
        first += [(sw + w, sv + v) for sw, sv in first if sw + w <= W]
    second = [(0, 0)]
    for w, v in items[half:]:
        second += [(sw + w, sv + v) for sw, sv in second if sw + w <= W]
    pf = pareto(first)
    ws = [w for w, _ in pf]
    vs = [v for _, v in pf]
    best = 0
    for w2, v2 in pareto(second):
        i = bisect_right(ws, W - w2) - 1
        if i >= 0 and v2 + vs[i] > best:
            best = v2 + vs[i]
    return best


def solve_frontier(items, W):
    """Exact Pareto-frontier DP; safety net for cases meeting no DP bound
    with n > 30 (the rules say this cannot happen)."""
    pairs = [(0, 0)]
    for w, v in items:
        cand = [(sw + w, sv + v) for sw, sv in pairs if sw + w <= W]
        pairs = pareto(pairs + cand)
    return pairs[-1][1] if pairs else 0


def solve_case(items, W):
    """items: raw (weight, value) pairs of one case. Returns optimal value."""
    base = 0
    usable = []
    sum_w = 0
    sum_v = 0
    for w, v in items:
        if v <= 0:
            continue
        if w <= 0:
            base += v  # zero-weight, positive value: always take
            continue
        if w > W:
            continue
        usable.append((w, v))
        sum_w += w
        sum_v += v
    if not usable:
        return base
    if sum_w <= W:
        return base + sum_v
    n = len(usable)
    cap_cost = n * W
    val_cost = n * sum_v
    if cap_cost <= CAP and cap_cost <= val_cost:
        return base + solve_capacity(usable, W)
    if val_cost <= CAP:
        return base + solve_value(usable, W, sum_v)
    if cap_cost <= CAP:
        return base + solve_capacity(usable, W)
    if n <= 30:
        return base + solve_mitm(usable, W)
    return base + solve_frontier(usable, W)


def main(argv):
    if len(argv) > 1:
        in_path = argv[1]
        out_path = argv[2] if len(argv) > 2 else None
    else:
        names = sorted(os.listdir("/input"))
        in_path = os.path.join("/input", names[0])
        out_path = None
    if out_path is None:
        stem = os.path.basename(in_path)
        if stem.endswith(".in"):
            stem = stem[:-3]
        out_path = os.path.join("/output", stem + ".out")
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    out = []
    if nums:
        t = nums[0]
        i = 1
        for _ in range(t):
            n = nums[i]
            w = nums[i + 1]
            i += 2
            items = [(nums[i + 2 * k], nums[i + 2 * k + 1]) for k in range(n)]
            i += 2 * n
            out.append(str(solve_case(items, w)))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(out))
        if out:
            f.write("\n")


if __name__ == "__main__":
    main(sys.argv)

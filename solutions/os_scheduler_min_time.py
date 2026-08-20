"""
OS Scheduler — Minimum Total Execution Time (HackerRank)

Signature (all ints, no array):
    minTime(n, high_priority, normal_time, priority_time)

Processes are implicitly [1, 2, ..., n].
Process i is high-priority iff i >= high_priority.

For any contiguous segment:
  - EXECUTE: normal_time if no highs; else priority_time * x * l
  - SPLIT (len > 1 and even): two equal halves, recurse, sum costs
Minimize total cost.
"""


def minTime(n, high_priority, normal_time, priority_time):
    if n <= 0:
        return 0

    memo = {}

    def high_count(lo, hi):
        # process ids in (lo, hi]; high if id >= high_priority
        first = max(lo + 1, high_priority)
        if first > hi:
            return 0
        return hi - first + 1

    def exec_cost(lo, hi):
        x = high_count(lo, hi)
        if x == 0:
            return normal_time
        return priority_time * x * (hi - lo)

    def dp(lo, hi):
        key = (lo, hi)
        if key in memo:
            return memo[key]

        best = exec_cost(lo, hi)
        length = hi - lo
        if length > 1 and length % 2 == 0:
            mid = (lo + hi) // 2
            split = dp(lo, mid) + dp(mid, hi)
            if split < best:
                best = split

        memo[key] = best
        return best

    return dp(0, n)


if __name__ == "__main__":
    assert minTime(1, 1, 5, 2) == 2
    assert minTime(1, 2, 5, 2) == 5
    assert minTime(2, 2, 5, 2) == 4
    assert minTime(4, 5, 3, 2) == 3
    assert minTime(4, 1, 10, 1) == 4
    assert minTime(4, 3, 5, 1) == 7
    assert minTime(3, 2, 100, 1) == 6
    print("All tests passed.")

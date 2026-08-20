"""
OS Scheduler — Minimum Total Execution Time (HackerRank)

Signature:
    minTime(n, high_priority, normal_time, priority_time)

Parameters
----------
n : int
    Number of processes.
high_priority : list[int]
    Array of length n. Process i is high-priority iff high_priority[i] == 1
    (0 = normal).
normal_time : int
    Cost to execute a segment with zero high-priority processes.
priority_time : int
    Cost = priority_time * x * l when the segment has x highs and length l.

Rules
-----
For any contiguous segment of the process array:
  1. EXECUTE on one processor (costs above).
  2. SPLIT if length > 1 and even into two equal contiguous halves; recurse.
Minimize sum of processor costs. No external imports.
"""


def minTime(n, high_priority, normal_time, priority_time):
    if n <= 0:
        return 0

    # prefix[i] = number of high-priority processes in high_priority[0:i]
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + (1 if high_priority[i] == 1 else 0)

    memo = {}

    def exec_cost(lo, hi):
        length = hi - lo
        x = prefix[hi] - prefix[lo]
        if x == 0:
            return normal_time
        return priority_time * x * length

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
    # All normal → normal_time
    assert minTime(4, [0, 0, 0, 0], 3, 2) == 3

    # Single high process
    assert minTime(1, [1], 5, 2) == 2

    # [0, 1]: execute = 2*1*2=4; split = 5+2=7 → 4
    assert minTime(2, [0, 1], 5, 2) == 4

    # All high: best is fully split to singles → 4 * (1*1*1) = 4
    assert minTime(4, [1, 1, 1, 1], 10, 1) == 4

    # [0,0,1,1], nt=5, pt=1
    # execute all = 1*2*4 = 8
    # split [0,0]|[1,1] = 5 + min(4, 1+1) = 5+2 = 7
    assert minTime(4, [0, 0, 1, 1], 5, 1) == 7

    # Odd length, must execute: [1,0,1] → 1*2*3 = 6
    assert minTime(3, [1, 0, 1], 100, 1) == 6

    print("All tests passed.")

"""
OS Scheduler — Minimum Total Execution Time
(HackerRank / company OA)

Problem
-------
You are given n processes with priorities `priorities[0..n-1]`, plus:
  high_priority, normal_time, priority_time

A process is high-priority iff priorities[i] >= high_priority.

The scheduler starts with the full contiguous array p. For any assigned
contiguous segment it may:

  1. EXECUTE it on one processor:
       - If it contains no high-priority processes → cost = normal_time
       - If it contains x high-priority processes and length l
         → cost = priority_time * x * l

  2. SPLIT (only when len(p) > 1 and even): divide p into two contiguous
     halves of equal length [p1 | p2], assign each half to a different
     processor, and recurse. Total cost = cost(p1) + cost(p2).

Total time is the sum of costs over all processors. Minimize that sum.

Approach
--------
Divide-and-conquer with memoization on index ranges [lo, hi).
Prefix sums give O(1) high-priority counts inside any range.
"""

from __future__ import annotations

from functools import lru_cache


def min_time(
    n: int,
    priorities: list[int],
    high_priority: int,
    normal_time: int,
    priority_time: int,
) -> int:
    if n == 0 or not priorities:
        return 0

    # prefix[i] = number of high-priority processes in priorities[0:i]
    prefix = [0] * (n + 1)
    for i, p in enumerate(priorities):
        prefix[i + 1] = prefix[i] + (1 if p >= high_priority else 0)

    def high_count(lo: int, hi: int) -> int:
        return prefix[hi] - prefix[lo]

    def execute_cost(lo: int, hi: int) -> int:
        length = hi - lo
        x = high_count(lo, hi)
        if x == 0:
            return normal_time
        return priority_time * x * length

    @lru_cache(maxsize=None)
    def dp(lo: int, hi: int) -> int:
        best = execute_cost(lo, hi)
        length = hi - lo
        if length > 1 and length % 2 == 0:
            mid = (lo + hi) // 2
            best = min(best, dp(lo, mid) + dp(mid, hi))
        return best

    return dp(0, n)


# HackerRank / OA style wrappers

def minTime(files, highPriority, normalTime, priorityTime):
    return min_time(len(files), files, highPriority, normalTime, priorityTime)


def getMinimumTime(n, files, high_priority, normal_time, priority_time):
    return min_time(n, files, high_priority, normal_time, priority_time)


if __name__ == "__main__":
    # No high-priority → always normal_time (splitting would only add cost)
    assert minTime([1, 1, 1, 1], 5, 3, 2) == 3

    # Single high-priority process
    # Execute all: priority_time * 1 * 1 = 2
    assert minTime([10], 5, 3, 2) == 2

    # Two processes, one high: [1, 10], high>=5, nt=3, pt=2
    # Execute both: 2 * 1 * 2 = 4
    # Split into [1] + [10]: normal_time + (2*1*1) = 3 + 2 = 5
    # Best = 4
    assert minTime([1, 10], 5, 3, 2) == 4

    # Four equal high: [9,9,9,9], nt=10, pt=1
    # Execute all: 1 * 4 * 4 = 16
    # Split to two pairs: each pair cost 1*2*2=4 → 8
    # Split pairs further to singles: each single 1*1*1=1 → 4
    # Best = 4
    assert minTime([9, 9, 9, 9], 5, 10, 1) == 4

    # Mix where keeping a clean normal block together is better
    # [1,1,10,10], high>=5, nt=5, pt=1
    # Execute all: 1*2*4 = 8
    # Split [1,1]|[10,10]:
    #   [1,1] → no high → 5
    #   [10,10] execute → 1*2*2=4, or split → 1+1=2 → best 2
    #   Total 5+2 = 7
    # Best = 7
    assert minTime([1, 1, 10, 10], 5, 5, 1) == 7

    # Odd length cannot split at top; must execute or... only top is odd
    # [10, 1, 10], high>=5, nt=100, pt=1
    # Execute: 1*2*3 = 6
    assert minTime([10, 1, 10], 5, 100, 1) == 6

    # Empty
    assert minTime([], 1, 1, 1) == 0

    print("All tests passed.")
    print("Example:", minTime([9, 9, 9, 9], 5, 10, 1))

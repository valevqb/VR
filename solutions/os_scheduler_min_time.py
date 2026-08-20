"""
OS Scheduler — Minimum Total Execution Time
(HackerRank / company OA)

Function signature (all integers):
    minTime(n, high_priority, normal_time, priority_time)

Processes
---------
There are n processes arranged as the contiguous array
    p = [1, 2, 3, ..., n]
Process i is high-priority iff i >= high_priority.

Scheduler rules
---------------
For any assigned contiguous segment of p the scheduler may:

1. EXECUTE it on one processor:
     - no high-priority processes in the segment → cost = normal_time
     - otherwise, with x high-priority processes and length l
       → cost = priority_time * x * l

2. SPLIT (only when length > 1 and even): cut into two equal contiguous
   halves, assign each half to a different processor, recurse.
   Cost = cost(left) + cost(right).

Minimize the sum of costs over all processors used.
"""

from __future__ import annotations

from functools import lru_cache


def minTime(n: int, high_priority: int, normal_time: int, priority_time: int) -> int:
    """
    Parameters
    ----------
    n : int
        Number of processes (array is implicitly [1..n]).
    high_priority : int
        Threshold: process i is high-priority iff i >= high_priority.
    normal_time : int
        Cost to execute a segment with zero high-priority processes.
    priority_time : int
        Used in cost priority_time * x * l when x > 0.
    """
    if n <= 0:
        return 0

    def high_count(lo: int, hi: int) -> int:
        """Count of high-priority process ids in (lo, hi] (1-based ids)."""
        # ids in the segment are lo+1, lo+2, ..., hi
        # high-priority ids are those >= high_priority
        first_high = max(lo + 1, high_priority)
        if first_high > hi:
            return 0
        return hi - first_high + 1

    def execute_cost(lo: int, hi: int) -> int:
        length = hi - lo
        x = high_count(lo, hi)
        if x == 0:
            return normal_time
        return priority_time * x * length

    @lru_cache(maxsize=None)
    def dp(lo: int, hi: int) -> int:
        # segment covers process ids (lo, hi]
        best = execute_cost(lo, hi)
        length = hi - lo
        if length > 1 and length % 2 == 0:
            mid = (lo + hi) // 2
            best = min(best, dp(lo, mid) + dp(mid, hi))
        return best

    return dp(0, n)


# Aliases matching common OA naming
def getMinimumTime(n, high_priority, normal_time, priority_time):
    return minTime(n, high_priority, normal_time, priority_time)


def min_time(n, high_priority, normal_time, priority_time):
    return minTime(n, high_priority, normal_time, priority_time)


if __name__ == "__main__":
    # n=1, process [1], high_priority=1 → high, cost = pt * 1 * 1
    assert minTime(1, 1, 5, 2) == 2

    # n=1, high_priority=2 → no high, cost = normal_time
    assert minTime(1, 2, 5, 2) == 5

    # n=2, processes [1,2], high_priority=2
    # Execute all: x=1, l=2 → pt*1*2 = 4
    # Split [1]|[2]: normal(1) + pt*1*1(2) = 5+2 = 7
    # Best = 4
    assert minTime(2, 2, 5, 2) == 4

    # n=4, high_priority=5 → no highs at all → normal_time
    assert minTime(4, 5, 3, 2) == 3

    # n=4, high_priority=1 → all high
    # Execute: pt*4*4 = 16
    # Split to 2+2: each pt*2*2=4 → 8
    # Split to 1+1+1+1: 4 * (pt*1*1) = 4
    # Best = 4  (with pt=1)
    assert minTime(4, 1, 10, 1) == 4

    # n=4, high_priority=3 → highs are {3,4}
    # Execute all: pt*2*4 = 8
    # Split [1,2]|[3,4]:
    #   [1,2] no high → 5
    #   [3,4] execute pt*2*2=4, or split 1+1=2 → best 2
    #   Total 7
    # Best = 7  (nt=5, pt=1)
    assert minTime(4, 3, 5, 1) == 7

    # Odd n cannot split at top level
    # n=3, high_priority=2 → highs {2,3}
    # Execute: pt*2*3 = 6
    assert minTime(3, 2, 100, 1) == 6

    print("All tests passed.")
    print("Example minTime(4, 1, 10, 1) =", minTime(4, 1, 10, 1))

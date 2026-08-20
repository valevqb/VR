"""
OS Scheduler — Minimum Time to Process All Processes/Files
(HackerRank / company OA style)

Problem
-------
There are n processes (or files). Each has a priority in `priorities[i]`.

- If priorities[i] >= big_priority  →  high-priority process, takes `priority_time`
- Otherwise                        →  normal process, takes `normal_time`

The scheduler can run **one high-priority process and one normal process
in parallel**. That pair finishes in `max(priority_time, normal_time)`.

Any leftover processes (that could not be paired) run one at a time.

Return the minimum total time to finish all processes.

Example
-------
priorities   = [1, 2, 3, 4, 5]
big_priority = 3
normal_time  = 4
priority_time = 2

High: [3, 4, 5]  (3)    Normal: [1, 2]  (2)
Pairs: 2 → 2 * max(4, 2) = 8
Leftover high: 1 → 2
Answer: 10
"""

from __future__ import annotations


def min_time(
    n: int,
    priorities: list[int],
    big_priority: int,
    normal_time: int,
    priority_time: int,
) -> int:
    """
    Compute minimum time to process all n processes.

    Parameters
    ----------
    n : int
        Number of processes (len(priorities)).
    priorities : list[int]
        Priority value of each process.
    big_priority : int
        Threshold: priority >= big_priority means high priority.
    normal_time : int
        Time to run one normal process alone.
    priority_time : int
        Time to run one high-priority process alone.

    Returns
    -------
    int
        Minimum total time.
    """
    if n == 0 or not priorities:
        return 0

    high = sum(1 for p in priorities if p >= big_priority)
    low = n - high

    pairs = min(high, low)
    paired_cost = pairs * max(normal_time, priority_time)
    leftover_high = (high - pairs) * priority_time
    leftover_low = (low - pairs) * normal_time

    return paired_cost + leftover_high + leftover_low


# ---------------------------------------------------------------------------
# HackerRank-style wrapper (common signature variants)
# ---------------------------------------------------------------------------

def minTime(files, bigPriority, normalTime, priorityTime):
    """Common HackerRank / OA function signature."""
    return min_time(
        len(files),
        files,
        bigPriority,
        normalTime,
        priorityTime,
    )


def getMinimumTime(n, files, bigPriority, normalTime, priorityTime):
    """Alternate signature that also takes n explicitly."""
    return min_time(n, files, bigPriority, normalTime, priorityTime)


if __name__ == "__main__":
    # Sample from docstring
    assert minTime([1, 2, 3, 4, 5], 3, 4, 2) == 10

    # All high priority
    assert minTime([5, 6, 7], 5, 3, 2) == 6  # 3 * 2

    # All normal
    assert minTime([1, 1, 1], 5, 3, 2) == 9  # 3 * 3

    # Equal high and low counts
    assert minTime([1, 10], 5, 4, 2) == 4  # 1 pair → max(4, 2)

    # More low than high
    assert minTime([1, 2, 3, 10], 5, 5, 1) == 15  # 1 pair (5) + 2 normal (10)

    # Empty
    assert minTime([], 1, 1, 1) == 0

    print("All tests passed.")
    print("Example answer:", minTime([1, 2, 3, 4, 5], 3, 4, 2))

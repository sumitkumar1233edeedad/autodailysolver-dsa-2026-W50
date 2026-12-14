# Maximum Total Length of Up to K Non-Overlapping Intervals

- **Day:** `Day 01`
- **Level:** `Level 08`
- **Question:** `Question 01`
- **Difficulty:** `Hard`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

Given a list of `intervals` where each interval is represented as `[start, end]` (inclusive), find the maximum total length you can obtain by selecting **at most** `k` intervals such that no two selected intervals overlap. The length of an interval `[start, end]` is defined as `end - start + 1`. Two intervals overlap if they share at least one point (i.e., `start2 <= end1` and `start1 <= end2`).

**Constraints**
- `1 <= len(intervals) <= 10^5`
- `0 <= start <= end <= 10^9`
- `1 <= k <= len(intervals)`

**Examples**

Example 1:
Input: intervals = [[1,3],[2,5],[4,6],[7,8]], k = 2
Output: 6
Explanation: The best choice is to take intervals [1,3] (length 3) and [4,6] (length 3). They do not overlap and the total length is 3 + 3 = 6.

Example 2:
Input: intervals = [[1,4],[2,3],[3,5]], k = 1
Output: 4
Explanation: With only one interval allowed, the longest interval is [1,4] with length 4.

Example 3:
Input: intervals = [[1,2],[2,3],[3,4]], k = 2
Output: 4
Explanation: Choose [1,2] and [3,4]; each has length 2, giving a total of 4. Note that [1,2] and [2,3] overlap at point 2, so they cannot both be taken.


---

## 💻 Starter Function

```python
from typing import List

def max_total_length(intervals: List[List[int]], k: int) -> int:
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previous questions focused on array transformations such as prefix/suffix sums, order statistics, in‑place sorting, matrix rotation, and zero‑setting. None of them dealt with interval scheduling or overlap detection. This problem introduces the core mechanics of interval merging and overlap scheduling by asking to pick up to K non‑overlapping intervals that maximize total length. It builds on the standard approach of sorting intervals by end point, using binary search (or DP with prefix maxima) to find the last compatible interval, and then applying a DP that tracks the best total length for using up to j intervals. This avoids duplicating any earlier problem’s mechanics while reinforcing the same algorithmic patterns of linear traversal after sorting and maintaining extremal values (here, the maximum total length).
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

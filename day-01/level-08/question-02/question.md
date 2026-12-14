# Remove Overlapping Intervals In-Place

- **Day:** `Day 01`
- **Level:** `Level 08`
- **Question:** `Question 02`
- **Difficulty:** `Hard`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Problem Statement**
Given an array `intervals` where `intervals[i] = [start_i, end_i]` represents a closed interval, you need to remove the minimum number of intervals so that the remaining intervals are **non‑overlapping** (i.e., for any two remaining intervals `[a,b]` and `[c,d]`, either `b < c` or `d < a`). Touching at endpoints (`b == c`) is allowed.

You must perform the removal **in‑place**: after the function returns, the first `k` elements of `intervals` should contain the intervals that remain (in any order), and the function should return `k`, the number of intervals kept.

You may not allocate another array of size proportional to `n`; only O(1) extra variables are allowed.

**Constraints**
- `1 <= intervals.length <= 10^5`
- `0 <= start_i <= end_i <= 10^9`
- The input list may be unsorted.

**Examples**

Example 1:
Input: `intervals = [[1,3],[2,4],[3,5],[6,8]]`
Output: `2`
Explanation: One optimal way is to keep `[[1,3],[6,8]]` (remove `[2,4]` and `[3,5]`). After the function runs, the first two elements of `intervals` could be `[[1,3],[6,8]]` (order does not matter) and the function returns `2`.

Example 2:
Input: `intervals = [[1,2],[2,3],[3,4],[4,5]]`
Output: `4`
Explanation: All intervals are already non‑overlapping (touching endpoints allowed). The array can stay unchanged and the function returns `4`.

Example 3:
Input: `intervals = [[1,10],[2,3],[3,4],[5,6]]`
Output: `3`
Explanation: Keep the three small intervals `[[2,3],[3,4],[5,6]]` and remove the large one. The function returns `3`.

---

## 💻 Starter Function

```python
from typing import List

def remove_overlapping_intervals(intervals: List[List[int]]) -> int:
    """
    Modifies `intervals` in-place so that the first k elements are
    non‑overlapping intervals (any order). Returns k.
    """
    # TODO: implement
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> The previous question (Maximum Total Length of Up to K Non-Overlapping Intervals) focused on selecting up to K intervals to maximize their total length, a classic DP/greedy problem that emphasized optimization under a cardinality constraint. For this follow‑up, we shift to a complementary twist: instead of limiting the number of intervals we may keep, we now aim to keep as many intervals as possible by removing the fewest needed to achieve a non‑overlapping set, while imposing an in‑place constraint. This requires sorting the intervals by end point in‑place (O(1) extra space) and then using a two‑pointer technique to overwrite the array with the chosen intervals, reinforcing greedy interval scheduling, in‑place array manipulation, and dual‑pointer patterns. The problem avoids duplicating any earlier title or mechanics, yet builds on the same core theme of intervals and extremes, now emphasizing edge‑boundary optimization and space efficiency.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

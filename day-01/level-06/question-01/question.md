# Kth Largest Element in an Array

- **Day:** `Day 01`
- **Level:** `Level 06`
- **Question:** `Question 01`
- **Difficulty:** `Medium`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Problem**
Given an integer array `nums` and an integer `k`, return the *kth* largest element in the array.

Note that it is the kth largest element in the sorted order, not the kth distinct element.

**Constraints**
- `1 <= k <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

**Examples**

Example 1:
Input: nums = [3,2,1,5,6,4], k = 2
Output: 5
Explanation: The sorted array is [1,2,3,4,5,6]; the 2nd largest is 5.

Example 2:
Input: nums = [3,2,3,1,2,4,5,5,6], k = 4
Output: 4
Explanation: The sorted array is [1,2,2,3,3,4,5,5,6]; the 4th largest is 4.

Example 3:
Input: nums = [1], k = 1
Output: 1


---

## 💻 Starter Function

```python
from typing import List

def findKthLargest(nums: List[int], k: int) -> int:
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previous days focused on linear traversals, sliding windows, prefix-suffix sums, and product‑except‑self problems—all emphasizing direct indexing and cumulative calculations. The next logical step is to introduce a core partitioning technique: quickselect. This problem requires selecting the kth largest element without fully sorting the array, reinforcing the partitioning logic that underlies quicksort and building intuition for custom sorting via comparison. It avoids duplication because none of the earlier problems involved selection or order statistics, and its title and slug are distinct from the prohibited list. The problem solidifies the Partitioning & Sorting – Part 1 theme by practicing the canonical quickselect partition step, preparing students for more advanced sorting and selection challenges.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

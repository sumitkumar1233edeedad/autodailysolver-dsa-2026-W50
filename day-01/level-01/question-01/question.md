# Linear Search in an Array

- **Day:** `Day 01`
- **Level:** `Level 01`
- **Question:** `Question 01`
- **Difficulty:** `Easy`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

Given an integer array `nums` and an integer `target`, return the index of the first occurrence of `target` in `nums`. If `target` is not present, return `-1`.

**Constraints**
- 1 <= nums.length <= 10^5
- -10^9 <= nums[i], target <= 10^9

**Examples**
Input: nums = [4, 2, 7, 1, 3], target = 7
Output: 2
Explanation: The value 7 is at index 2.

Input: nums = [5, 5, 5], target = 6
Output: -1
Explanation: 6 does not appear in the array.

Input: nums = [], target = 0
Output: -1
Explanation: Empty array yields -1.

---

## 💻 Starter Function

```python
from typing import List

def linear_search(nums: List[int], target: int) -> int:
    # TODO: implement linear search
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> This is the first question of the sprint, establishing the foundational skill of linear traversal and direct indexing. By asking for the index of a target via a simple scan, learners practice the core mechanics of element search without extra data structures. It avoids duplication as no prior problems exist, and it prepares learners for subsequent problems that will introduce hashing or more complex conditions while still relying on linear scans.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

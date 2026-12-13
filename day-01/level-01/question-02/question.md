# Remove Duplicates from Sorted Array

- **Day:** `Day 01`
- **Level:** `Level 01`
- **Question:** `Question 02`
- **Difficulty:** `Easy`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

Given a **sorted** integer array `nums`, remove the duplicates **in‑place** such that each element appears only once. The relative order of the elements should be kept the same.

Since it is impossible to change the length of the array in some languages, you must instead have the result be placed in the **first part** of the array `nums`. More formally, if there are `k` elements after removing the duplicates, then the first `k` elements of `nums` should hold the final result. It does not matter what you leave beyond the first `k` elements.

Return `k` after placing the final result in the first `k` slots of `nums`.

**Constraints**
- `0 <= nums.length <= 3 * 10^4`
- `-100 <= nums[i] <= 100`
- `nums` is sorted in non‑decreasing order.

**Examples**

Example 1:
Input: nums = [1,1,2]
Output: 2, nums = [1,2,_]
Explanation: Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively. It does not matter what you leave beyond the returned k (hence they are underscores).

Example 2:
Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,_ _ _ _ _]
Explanation: Your function should return k = 5, with the first five elements of nums being 0, 1, 2, 3, and 4 respectively.

Example 3:
Input: nums = []
Output: 0, nums = []


---

## 💻 Starter Function

```python
from typing import List

def removeDuplicates(nums: List[int]) -> int:
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> The previous question practiced a basic linear search: scanning an array once to find a target value. This builds directly on that foundation by still requiring a single linear pass, but adds the complementary twist of an in‑place modification constraint. Instead of merely reporting a found index, we must now identify duplicate values and shift unique elements forward using a two‑pointer (slow/fast) technique. This reinforces the core pattern of linear traversal while introducing edge‑boundary handling (the slow pointer marks the boundary of the processed unique segment) and dual‑pointer manipulation, all without extra space—an essential skill for array‑based problems.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

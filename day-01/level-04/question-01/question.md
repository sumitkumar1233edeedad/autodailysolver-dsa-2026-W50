# Minimum Size Subarray Sum

- **Day:** `Day 01`
- **Level:** `Level 04`
- **Question:** `Question 01`
- **Difficulty:** `Medium`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Problem Statement**
Given an array of positive integers `nums` and a positive integer `target`, return the minimal length of a contiguous subarray whose sum is greater than or equal to `target`. If there is no such subarray, return `0`.

**Constraints**
- `1 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^4`
- `1 <= target <= 10^9`

**Examples**

Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray `[4,3]` has the minimal length under the problem constraint.

Input: target = 4, nums = [1,4,4]
Output: 1

Input: target = 11, nums = [1,2,3,4,5]
Output: 3
Explanation: The subarray `[3,4,5]` sums to 12 and is the shortest with sum ≥ 11.

---

## 💻 Starter Function

```python
from typing import List

def minSubArrayLen(target: int, nums: List[int]) -> int:
    
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previous questions focused on array manipulation techniques such as removing duplicates, moving zeroes, merging sorted arrays, and detecting duplicates. These problems reinforced linear traversal and in-place modifications but did not yet introduce the sliding window pattern for optimizing subarray queries. The next logical step is to teach students how to maintain a dynamic window that expands and contracts while tracking a cumulative sum, enabling O(n) solutions for subarray sum problems. 'Minimum Size Subarray Sum' is a canonical sliding window problem that directly builds on the linear traversal skill set, requiring learners to adjust window bounds based on the sum condition. It avoids duplicating any earlier mechanics (no duplicate removal, zero moving, or merging) while solidifying the core concept of window bounds—both fixed (when considering size) and dynamic (when adjusting for sum)—which is essential for mastering sliding window techniques.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

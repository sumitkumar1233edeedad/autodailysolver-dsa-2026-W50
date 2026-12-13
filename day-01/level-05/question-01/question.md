# Product of Array Except Self

- **Day:** `Day 01`
- **Level:** `Level 05`
- **Question:** `Question 01`
- **Difficulty:** `Medium`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Problem Statement**
Given an integer array `nums`, return an array `answer` such that `answer[i]` is equal to the product of all the elements of `nums` except `nums[i]`.

The product of any prefix or suffix of `nums` is guaranteed to fit in a 32‑bit integer.

You must write an algorithm that runs in **O(n)** time and uses **O(1)** extra space (the output array does not count as extra space).

**Constraints**
- `2 <= nums.length <= 10^5`
- `-30 <= nums[i] <= 30`
- The product of any prefix or suffix of `nums` fits in a 32‑bit signed integer.

**Examples**

Example 1:
Input: nums = [1,2,3,4]
Output: [24,12,8,6]
Explanation: The product of all elements except each index is:
- index 0: 2*3*4 = 24
- index 1: 1*3*4 = 12
- index 2: 1*2*4 = 8
- index 3: 1*2*3 = 6

Example 2:
Input: nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]
Explanation: Any product that includes the zero at index 2 becomes zero, except for index 2 itself where the product is (-1)*1*(-3)*3 = 9.

---

## 💻 Starter Function

```python
from typing import List

def product_except_self(nums: List[int]) -> List[int]:
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previous questions covered duplicate detection, in-place zero moving, merging sorted arrays, sliding‑window subarray sums, and constrained consecutive‑ones problems—all emphasizing two‑pointer or counting techniques. The next logical step is to introduce prefix/suffix transforms as a core mechanic: precomputing cumulative values from the left and right to answer queries in O(1) per index. 'Product of Array Except Self' directly applies this idea by building prefix and suffix products (instead of sums) and combining them, reinforcing the pattern of linear traversals with auxiliary accumulators while avoiding division. This problem is distinct from all previously solved titles and slugs, ensuring zero duplication while solidifying the foundational prefix/suffix concept required for more advanced transforms.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

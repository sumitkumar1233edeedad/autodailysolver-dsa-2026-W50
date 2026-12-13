# Contains Duplicate

- **Day:** `Day 01`
- **Level:** `Level 02`
- **Question:** `Question 01`
- **Difficulty:** `Easy`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

Given an integer array `nums`, return `true` if any value appears **at least twice** in the array, and return `false` if every element is distinct.

**Constraints**
- 1 <= nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9

**Examples**

Input: nums = [1,2,3,1]
Output: true

Input: nums = [1,2,3,4]
Output: false

Input: nums = [1,1,1,3,3,4,3,2,4,2]
Output: true


---

## 💻 Starter Function

```python
from typing import List

def containsDuplicate(nums: List[int]) -> bool:
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> The previous two questions practiced linear search (scanning an array once) and removing duplicates from a sorted array (leveraging order to skip duplicates). Both reinforced basic traversal and in‑place modification concepts. The logical next step is to introduce hash‑based frequency tracking: detecting any duplicate without relying on sorted order. This problem requires building a hash set while iterating, which solidifies the core mechanics of frequency counters and hash sets—exactly the focus of Level 02’s Frequency & Hash Sets – Part 1. It avoids duplicating the exact premises of linear search or sorted‑array duplicate removal while still reinforcing the essential pattern of using a hash structure to achieve O(n) time.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

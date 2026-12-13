# Find All Duplicates in an Array

- **Day:** `Day 01`
- **Level:** `Level 02`
- **Question:** `Question 02`
- **Difficulty:** `Easy`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Problem**
Given an integer array `nums` of length `n` where all elements are in the range `[1, n]` inclusive, some elements appear exactly twice and others appear exactly once. Return a list of all the integers that appear twice.

You must solve the problem **without using extra space** (apart from the output list) and in **O(n)** time.

**Constraints**
- `1 <= n <= 10^5`
- `1 <= nums[i] <= n`
- Each integer appears either once or twice.

**Examples**

Example 1:
Input: `nums = [4,3,2,7,8,2,3,1]`
Output: `[2,3]`
Explanation: The numbers 2 and 3 each appear twice.

Example 2:
Input: `nums = [1,1,2]`
Output: `[1]`
Explanation: Only the number 1 appears twice.

Example 3:
Input: `nums = [1]`
Output: `[]`
Explanation: No duplicates present.

**Follow‑up**
Could you modify the array in‑place to achieve the solution?

---

## 💻 Starter Function

```python
from typing import List

def find_duplicates(nums: List[int]) -> List[int]:
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previously, students practiced basic frequency checking with 'Contains Duplicate' (just detecting any duplicate) and in‑place duplicate removal in a sorted array. They also saw a prefix‑sum hash‑set variation for subarray sums. The next logical step is to apply the frequency/hash‑set idea under stricter in‑place constraints: using the array itself as a hash map by marking visited indices (e.g., negating values). This reinforces the core concept of tracking frequencies while introducing an edge‑boundary optimization (values are bounded by 1..n) and avoids extra space, providing a complementary twist on Frequency & Hash Sets – Part 2.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

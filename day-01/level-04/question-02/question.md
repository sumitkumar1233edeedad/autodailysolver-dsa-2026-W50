# Max Consecutive Ones III

- **Day:** `Day 01`
- **Level:** `Level 04`
- **Question:** `Question 02`
- **Difficulty:** `Medium`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Problem**
Given a binary array `nums` (containing only 0's and 1's) and an integer `k`, return the maximum length of a contiguous subarray that contains at most `k` zeros.

**Constraints**
- 1 <= nums.length <= 10^5
- nums[i] is either 0 or 1
- 0 <= k <= nums.length

**Examples**

Example 1:
Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Explanation: We are allowed to flip at most two zeros to ones. The longest subarray of ones after flipping is of length 6 (e.g., indices 0‑5 after flipping the zeros at positions 3 and 4).

Example 2:
Input: nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
Output: 10
Explanation: By flipping at most three zeros we can obtain a subarray of ten consecutive ones.

**Note**
The subarray must be contiguous; you may choose which zeros to flip (up to `k`) to maximize the length of consecutive ones.

---

## 💻 Starter Function

```python
from typing import List

def longestOnes(nums: List[int], k: int) -> int:
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> The previous problem, Minimum Size Subarray Sum, practiced the sliding window technique to find the minimal length subarray whose sum meets or exceeds a target. This introduced the core idea of expanding a right pointer and contracting a left pointer while maintaining a sum‑based constraint. For Question 02 of Level 04 we need a complementary twist on sliding window bounds: instead of minimizing length under a sum constraint, we maximize length under a count‑of‑zeros constraint, and we focus on edge‑boundary optimization (when the zero count exceeds k we shift the left bound). This reinforces the same two‑pointer framework but flips the optimization goal, deepening understanding of how sliding windows adapt to different constraints. The problem avoids duplicating any previously solved titles or slugs while still belonging to the Arrays & Hashing theme and practicing in‑place pointer manipulation without extra data structures beyond a few counters.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

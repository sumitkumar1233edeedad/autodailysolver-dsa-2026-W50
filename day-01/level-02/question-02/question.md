# Maximum Length of Subarray with Equal Number of 0s and 1s

- **Day:** `Day 01`
- **Level:** `Level 02`
- **Question:** `Question 02`
- **Difficulty:** `Easy`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

Given a binary array `nums`, return the maximum length of a contiguous subarray that contains an equal number of 0s and 1s.

### Constraints
- `1 <= nums.length <= 10^5`
- `nums[i]` is either 0 or 1.

### Examples
**Example 1:**
- Input: `nums = [0, 1]`
- Output: `2`
- The whole array `[0, 1]` has one 0 and one 1.

**Example 2:**
- Input: `nums = [0, 1, 0]`
- Output: `2`
- The subarrays `[0, 1]` (indices 0-1) or `[1, 0]` (indices 1-2) both have length 2 and equal counts.

**Example 3:**
- Input: `nums = [0, 0, 1]`
- Output: `2`
- The subarray `[0, 1]` (indices 1-2) has one 0 and one 1.

---

## 💻 Starter Function

```python
def find_max_length(nums: List[int]) -> int:
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previous questions (Linear Search, Remove Duplicates from Sorted, Contains Duplicate) practiced direct array traversal, in-place removal on sorted arrays, and hash-set-based existence checking for duplicates. This problem shifts the focus from checking element existence to using a hash map for cumulative frequency/count tracking—a core pattern in Frequency & Hash Sets. By transforming each 0 to -1 and maintaining a running sum, the problem reduces to finding the longest distance between two indices with the same cumulative sum. The key complementary twist is the edge boundary optimization: initializing the hash map with `{0: -1}` handles the case where a valid subarray starts from index 0. This avoids the duplicate mechanics of raw-element duplicate checking and instead abstracts frequency into prefix sum differences, reinforcing the hash map as a frequency tracker rather than a simple set, and naturally extending the linear traversal pattern into prefix-sum-based subarray optimization.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*

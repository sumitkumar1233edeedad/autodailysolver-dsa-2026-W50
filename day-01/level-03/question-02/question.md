# Merge Sorted Array

- **Day:** `Day 01`
- **Level:** `Level 03`
- **Question:** `Question 02`
- **Difficulty:** `Easy`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

You are given two integer arrays `nums1` and `nums2`, both sorted in non-decreasing order, and two integers `m` and `n` representing the number of elements in `nums1` and `nums2` respectively.

The array `nums1` has a length of `m + n`, where the first `m` elements denote the actual values and the last `n` elements are set to `0` and should be ignored. `nums2` has a length of `n`.

Merge `nums2` into `nums1` **in-place** so that the resulting array is sorted in non-decreasing order.

**Note:** The final sorted array should not be returned; instead, it should be stored inside the array `nums1`.

**Constraints**
- `0 <= m, n <= 200`
- `1 <= m + n <= 200`
- `-10^9 <= nums1[i], nums2[i] <= 10^9`
- `nums1.length == m + n`
- `nums2.length == n`

**Examples**

Example 1:
Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
Output: [1,2,2,3,5,6]
Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
The result is [1,2,2,3,5,6].

Example 2:
Input: nums1 = [1], m = 1, nums2 = [], n = 0
Output: [1]
Explanation: We are merging an empty array with [1].

Example 3:
Input: nums1 = [0], m = 0, nums2 = [1], n = 1
Output: [1]
Explanation: The only valid element is from nums2.


---

## 💻 Starter Function

```python
def merge(nums1: list[int], m: int, nums2: list[int], n: int) -> None:
    """
    Do not return anything, modify nums1 in-place instead.
    """
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> Previously, the curriculum covered Move Zeroes, which used a two‑pointer technique from the front to shift non‑zero elements forward. To build on that, we introduce a complementary twist: merging two sorted arrays in‑place by starting pointers from the end of the arrays. This reinforces the core two‑pointer pattern while emphasizing edge‑boundary optimization (filling from the back to avoid overwriting) and demonstrates how the same idea can be adapted for a different in‑place constraint. The problem avoids duplicating any earlier problem titles or slugs and stays within the Easy difficulty for Arrays & Hashing.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*
